UK lenders approved 54,400 mortgages for house purchase in October 2026, about half the 104,000 a month they approved in 2007, before the 2008 crash. Approvals peaked at 132,800 in December 2003 and fell to 9,400 in May 2020, when the first lockdown shut the housing market. This dataset gives the number of mortgage approvals each month since 1993, for house purchase, remortgaging and all secured lending, from the Bank of England.

## What stands out

- **The 2008 crash cut approvals by three-quarters**: from 104,000 a month in 2007 to 26,400 in November 2008. Since then they have passed 100,000 only in the rush after the first lockdown, from October to December 2020.
- **Approvals in September 2026, at 53,700, were the lowest since December 2023.**
- **Approvals to remortgage with a new lender now run at about two-thirds of the number for house purchase**: 36,800 against 54,400 in October 2026. In 38 months, mostly from 2003 to 2008, they outnumbered house purchase approvals. Borrowers who take a new deal with the lender they already have are not counted.

## Data

- `data/uk-mortgage-approvals.csv`: one row per month from April 1993: the number of approvals for house purchase (seasonally adjusted and not), for remortgaging with a different lender and for all secured lending to individuals (both seasonally adjusted, from October 1997).

An approval is a lender's commitment to lend, so approvals lead completed purchases by a few months. Figures cover sterling lending to individuals secured on homes by UK lenders, and the Bank revises recent months.

## Source and licence

Bank of England, [Bank of England Database](https://www.bankofengland.co.uk/boeapps/database/), Money and Credit statistics: series LPMVTVX, LPMVTVU, LPMB4B3 and LPMB3C8. The Bank's [legal page](https://www.bankofengland.co.uk/legal) says reproduction of data in the Database is subject to the terms of the UK Open Government Licence. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

## Upkeep

Updated monthly. The Bank publishes Money and Credit near the start of each month; a GitHub Actions job runs on the 8th of each month, rebuilds the file with `python3 scripts/build.py` (standard library only), runs a data check (no empty, shrunken or reshaped file, no lost months) and commits to the main branch if it passes. The figures quoted above are for October 2026.
