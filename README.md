# NSE price history

Daily NSE cash-market bhavcopies from 2010, one compact parquet per year in `data/`, for a 10-bagger study. Downloaded by `.github/workflows/fetch_prices.yml`.

`refresh.yml` brings the current year (and last year, if it was saved before it ended), corporate actions, symbol changes and the CSV copies up to date. It is started by hand or by the quarterly misses study.
