# Python Net Scraper <->

Created by: Nico Erdmann (NicoAdresse) on 29.07.2026 (Wednesday)

**Current Version:** `v0.0.3`

This scraper only scrapes the 1000 books in http://books.toscrape.com/.

# Structure <->

```text
scraper/
├── RUN.sh
├── TODO.md
├── README.md
├── LICENSE
├── main.py
├── src/
│   ├── model.py
│   └── scraper.py
├── data/
│   └── data.csv
```

# About <->

This is a small hobby net scraper that takes data from http://books.toscrape.com/ and then runs them through a LinearRegression model that predicts out a prediction, MAE (Mean Absolute Error), MAPE (Mean Absolute Percentage Error) and MSE (Mean Squared Error).

It predicts the rating of a book.

# Contributing <->

I do not expect contributions.

# License <->

`MIT License`