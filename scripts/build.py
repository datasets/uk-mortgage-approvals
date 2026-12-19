"""Build UK mortgage approvals per month since 1993, from the Bank of England Database (Money and Credit statistics).

Series (number of approvals per month, sterling lending to individuals):
  LPMVTVX  approvals for house purchase, seasonally adjusted (from April 1993)
  LPMVTVU  approvals for house purchase, not seasonally adjusted (from April 1993)
  LPMB4B3  approvals for remortgaging, seasonally adjusted (from October 1997)
  LPMB3C8  approvals for all secured lending, seasonally adjusted (from October 1997)
Writes data/uk-mortgage-approvals.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import datetime
import io
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SERIES = [("house_purchase", "LPMVTVX"), ("house_purchase_nsa", "LPMVTVU"), ("remortgaging", "LPMB4B3"), ("all_secured", "LPMB3C8")]
URL = ("https://www.bankofengland.co.uk/boeapps/database/_iadb-FromShowColumns.asp?csv.x=yes&Datefrom=01/Jan/1993"
       "&Dateto=now&SeriesCodes=" + ",".join(c for _, c in SERIES) + "&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N")
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    text = urllib.request.urlopen(req, timeout=120).read().decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(text))
    assert reader.fieldnames == ["DATE", *(c for _, c in SERIES)], reader.fieldnames
    rows = []
    for r in reader:
        month = datetime.datetime.strptime(r["DATE"], "%d %b %Y").strftime("%Y-%m")
        rows.append([month, *(r[c].strip() for _, c in SERIES)])
    months = [r[0] for r in rows]
    assert months[0] == "1993-04" and months == sorted(set(months)), months[:3]
    with open(ROOT / "data" / "uk-mortgage-approvals.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", *(col for col, _ in SERIES)])
        w.writerows(rows)
    print(f"{months[0]}..{months[-1]} ({len(months)} months)")


if __name__ == "__main__":
    main()
