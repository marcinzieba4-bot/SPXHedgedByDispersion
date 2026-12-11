"""Download the daily Treasury BondSpot Poland fixing (price + yield per bond) for a date range.

Same source and page as the Polish_FixedIncome project (bondspot.pl/fixing_obligacji).
Usage: python fetch_fixings.py 2016-12-29 2026-12-11
Writes data/bondspot_fixings.json: {date: {ticker: [fix_price, fix_yield]}}
"""
import datetime as dt
import json
import pathlib
import sys
import time
from concurrent.futures import ThreadPoolExecutor

import requests
from bs4 import BeautifulSoup

OUT = pathlib.Path(__file__).parent / "data" / "bondspot_fixings.json"
UA = {"User-Agent": "python-requests (bond index research script)"}


def num(s):
    s = (s or "").replace("\xa0", "").replace(" ", "").replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def fetch(d):
    url = f"https://www.bondspot.pl/fixing_obligacji?date={d:%Y%m%d}&month={d.month}&year={d.year}"
    r = requests.get(url, headers=UA, timeout=30)
    r.raise_for_status()
    tabs = BeautifulSoup(r.text, "lxml").find_all("table")
    rows = lambda t: [[c.get_text(" ", strip=True) for c in tr.find_all(["td", "th"])] for tr in t.find_all("tr")]
    fx = {r[1]: [num(r[7]), num(r[8])] for r in rows(tabs[2])[1:] if len(r) >= 9} if len(tabs) > 2 else {}
    return fx


def fetch_retry(d):
    for attempt in range(3):
        try:
            return d, fetch(d)
        except Exception as e:
            err = e
            time.sleep(2)
    print(d, "failed", err, flush=True)
    return d, None


def main():
    d0, d1 = (dt.date.fromisoformat(x) for x in sys.argv[1:3])
    hist = json.loads(OUT.read_text()) if OUT.exists() else {}
    todo = [d0 + dt.timedelta(days=i) for i in range((d1 - d0).days + 1)]
    todo = [d for d in todo if d.weekday() < 5 and d.isoformat() not in hist]
    with ThreadPoolExecutor(1) as ex:  # one request at a time
        for n, (d, x) in enumerate(ex.map(fetch_retry, todo), 1):
            if x is not None:
                hist[d.isoformat()] = x
            if n % 25 == 0:
                OUT.write_text(json.dumps(dict(sorted(hist.items()))))
                print(d, len(hist), flush=True)
    OUT.write_text(json.dumps(dict(sorted(hist.items()))))
    print("days with fixing:", sum(1 for v in hist.values() if v))


if __name__ == "__main__":
    main()
