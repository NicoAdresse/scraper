# Python Net Scraper <->

Created by: Nico Erdmann (NicoAdresse) on 29.07.2026 (Wednesday)

**Current Version:** `v1.0.0`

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
│   └── data.csv <- (Will appear after you run RUN.sh)
```

# About <->

This is a small hobby net scraper that takes data from http://books.toscrape.com/ and then runs them through a LinearRegression model that predicts out a prediction, MAE (Mean Absolute Error), MAPE (Mean Absolute Percentage Error) and MSE (Mean Squared Error).

It predicts the rating of a book by putting it into a Linear Regression model.

# Contributing <->

I do not expect contributions or outside help, as this was just to be a learning project to get data from a specific website.

# License <->

`MIT License`
