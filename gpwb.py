"""Rebuild the GPWB-B1Y3Y (Polish Treasury 1-3Y) total-return index from daily BondSpot fixings.

The official index has no free downloadable history, so it is rebuilt the way the Polish_FixedIncome
project works: BondSpot fixing prices per bond, coupons back-solved from the price/yield pairs.

Rules used (a simplification of the GPW Benchmark rules):
  * universe: zero-coupon and fixed-coupon bonds (OK, PS, DS, WS) quoted at the fixing;
  * membership is set at each month-end for the next month: residual maturity from 1 to 3 years;
  * weights: the official units where the Polish_FixedIncome project has the GPW Benchmark portfolio
    (2021 and 2026, data/gpwb_units.json), otherwise an equal number of units of every member;
  * total return: clean price + accrued interest, coupons reinvested in the basket; settlement T+2;
  * level scaled to the official close of 30 Nov 2022 (1,055.06).
Check: month-by-month against the official index from December 2022 (printed by this script).
The alpha scripts use the official returns from December 2022 and the rebuilt index before that.

Writes data/gpwb_1_3y.csv (date, level, n_bonds, avg_yield).
"""
import calendar
import datetime as dt
import json
import pathlib
import statistics as st

import pandas as pd

ROOT = pathlib.Path(__file__).parent
FIX = ROOT / "data" / "bondspot_fixings.json"
UNITS = ROOT / "data" / "gpwb_units.json"
OFFICIAL_CSV = ROOT / "data" / "gpwb_1_3y_official.csv"   # official closes (month-ends), from 28 Nov 2022
START = "2019-12-27"                                    # first fixing day used
SPLICE = "2022-11-30"                                   # official monthly returns are used after this date
OUT = ROOT / "data" / "gpwb_1_3y.csv"
MAT_DAY = {"WS0922": 23}  # every other line matures on the 25th


# NBP reference rate (effective dates) = PLN cash. WIBOR 3M usually sits 0.1-0.2 points above it.
NBP = [("2015-03-05", 1.50), ("2020-03-18", 1.00), ("2020-04-09", 0.50), ("2020-05-29", 0.10), ("2021-10-07", 0.50),
       ("2021-11-04", 1.25), ("2021-12-09", 1.75), ("2022-01-05", 2.25), ("2022-02-09", 2.75), ("2022-03-09", 3.50),
       ("2022-04-07", 4.50), ("2022-05-06", 5.25), ("2022-06-09", 6.00), ("2022-07-08", 6.50), ("2022-09-08", 6.75),
       ("2023-09-07", 6.00), ("2023-10-05", 5.75), ("2025-05-08", 5.25), ("2025-07-03", 5.00), ("2025-09-04", 4.75),
       ("2025-10-09", 4.50), ("2025-11-06", 4.25), ("2025-12-04", 4.00), ("2026-03-05", 3.75)]


def monthly(start="2020-01-01", end=None):
    """Monthly benchmark return, PLN cash return and the difference.

    Official index closes from December 2022 (the index was first published on 28 Nov 2022);
    the index rebuilt from BondSpot fixings before that.
    """
    lv = pd.read_csv(OUT, index_col=0, parse_dates=True)["level"]
    off = pd.read_csv(OFFICIAL_CSV, index_col=0, parse_dates=True)["close"]
    if end is not None:
        lv, off = lv.loc[:end], off.loc[:end]
    cal = pd.date_range(lv.index[0], max(lv.index[-1], off.index[-1]), freq="D")
    rate = pd.Series({pd.Timestamp(d): r for d, r in NBP})
    rate = rate.reindex(cal.union(rate.index)).ffill().reindex(cal)
    cash = (1 + rate / 100 / 365).cumprod()
    if end is not None:
        cash = cash.loc[:end]
    rb = lv.resample("ME").last().pct_change()
    of = off.resample("ME").last().pct_change()
    of = of.loc[of.index > SPLICE]
    m = pd.DataFrame({"rebuilt": rb, "official": of, "cash": cash.resample("ME").last().pct_change()})
    m["bench"] = m["official"].fillna(m["rebuilt"])
    m["excess"] = m["bench"] - m["cash"]
    return m.loc[start:]


def maturity(t):
    return dt.date(2000 + int(t[4:6]), int(t[2:4]), MAT_DAY.get(t, 25))


def add_bdays(d, n):
    while n:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            n -= 1
    return d


def shift_year(d, k):
    y = d.year + k
    return dt.date(y, d.month, min(d.day, calendar.monthrange(y, d.month)[1]))


def coupon_dates(mat, s):
    """(previous coupon date, next coupon date, number of coupons left) at settlement s."""
    k = 0
    while shift_year(mat, -(k + 1)) > s:
        k += 1
    nxt = shift_year(mat, -k)
    return shift_year(mat, -(k + 1)), nxt, k + 1


def accrued_frac(mat, s):
    prev, nxt, n = coupon_dates(mat, s)
    return (s - prev).days / (nxt - prev).days, n


def solve_coupon(price, yld, mat, s):
    """Coupon implied by a clean price / annual-compounding yield pair."""
    f, n = accrued_frac(mat, s)
    v = 1 / (1 + yld / 100)
    disc = [v ** (k + 1 - f) for k in range(n)]
    den = sum(disc) - f
    return (price - 100 * disc[-1]) / den if abs(den) > 1e-9 else None


def load():
    raw = json.loads(FIX.read_text())
    days = {dt.date.fromisoformat(d): {k: v for k, v in x.items() if k[:2] in ("OK", "PS", "DS", "WS")
                                      and v[0] is not None}
            for d, x in raw.items() if x and d >= START}
    return dict(sorted(days.items()))


def coupons(days):
    est = {}
    for d, x in days.items():
        s = add_bdays(d, 2)
        for t, (p, y) in x.items():
            if t.startswith("OK") or y is None or (maturity(t) - s).days < 60:
                continue
            c = solve_coupon(p, y, maturity(t), s)
            if c is not None:
                est.setdefault(t, []).append(c)
    cp = {t: round(st.median(v) * 4) / 4 for t, v in est.items()}
    return cp


def dirty(t, p, s, cp):
    c = cp.get(t, 0.0)
    return p + c * accrued_frac(maturity(t), s)[0] if c else p


def build(use_units=True):
    days = load()
    units = {dt.date.fromisoformat(k): v["units"] for k, v in json.loads(UNITS.read_text()).items()} if use_units else {}
    cp = coupons(days)
    dates = list(days)
    members, level, rows, prev = None, 1000.0, [], None
    for i, d in enumerate(dates):
        s = add_bdays(d, 2)
        if prev is not None:
            ps = add_bdays(prev, 2)
            v0 = v1 = 0.0
            for t, u in members.items():
                if t not in days[d] or t not in days[prev]:
                    continue
                c = cp.get(t, 0.0)
                paid = c if c and coupon_dates(maturity(t), ps)[1] <= s and coupon_dates(maturity(t), ps)[1] > ps else 0.0
                v0 += u * dirty(t, days[prev][t][0], ps, cp)
                v1 += u * (dirty(t, days[d][t][0], s, cp) + paid)
            if v0:
                level *= v1 / v0
        new_month = i + 1 == len(dates) or dates[i + 1].month != d.month
        if members is None or new_month:
            members = {t: 1.0 for t in days[d] if 365 <= (maturity(t) - d).days < 3 * 365.25 and (t.startswith("OK") or t in cp)}
            off = [k for k in units if 0 <= (d - k).days <= 6]      # official portfolio effective at this month-end
            if off:
                members = {t: float(u) for t, u in units[off[0]].items() if t in days[d]}
        ys = [days[d][t][1] for t in members if t in days[d] and days[d][t][1] is not None]
        rows.append(dict(date=d, level=level, n_bonds=len(members), avg_yield=st.mean(ys) if ys else None))
        prev = d
    df = pd.DataFrame(rows).set_index("date")
    df["level"] *= 1055.06 / df.loc[df.index <= dt.date(2022, 11, 30), "level"].iloc[-1]
    return df, cp


def main():
    df, cp = build()
    df.index = pd.to_datetime(df.index)
    df.round(4).to_csv(OUT)
    print(df.iloc[[0, -1]])
    off = pd.read_csv(OFFICIAL_CSV, index_col=0, parse_dates=True)["close"]
    c = pd.DataFrame({"official": off, "rebuilt": df["level"].reindex(off.index, method="ffill")}).dropna().loc[:df.index[-1]]
    r = c.resample("ME").last().pct_change().dropna()
    d = r["rebuilt"] - r["official"]
    n = len(c.resample("ME").last()) - 1
    print(f"overlap {c.index[0]:%Y-%m-%d}..{c.index[-1]:%Y-%m-%d}: official {c.official.iloc[-1] / c.official.iloc[0] - 1:+.2%}, "
          f"rebuilt {c.rebuilt.iloc[-1] / c.rebuilt.iloc[0] - 1:+.2%}; monthly difference mean {d.mean():+.3%}, "
          f"std {d.std():.3%}, max abs {d.abs().max():.3%}, correlation {r.corr().iloc[0, 1]:.3f}")
    yr = pd.DataFrame({k: (1 + r[k]).groupby(r.index.year).prod() - 1 for k in r})
    print((yr * 100).round(2).to_string())
    eq = build(use_units=False)[0]["level"]
    eq.index = pd.to_datetime(eq.index)
    for y in ("2021",):
        a, b = (x.loc[y].iloc[-1] / x.loc[:str(int(y) - 1)].iloc[-1] - 1 for x in (df["level"], eq))
        print(f"{y}: official units {a:+.2%}, equal units {b:+.2%}")
    print((monthly().groupby(lambda x: x.year)[["bench", "cash"]].apply(lambda g: (1 + g).prod() - 1) * 100).round(2).to_string())
    print("coupons:", dict(sorted(cp.items(), key=lambda kv: maturity(kv[0]))))


if __name__ == "__main__":
    main()
