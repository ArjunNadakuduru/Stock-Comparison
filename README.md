# Stock Comparison Tool

A tool for comparing historical stock performance.

## The Problem

I want to make it easier to compare stocks rather than just looking at current prices. This project uses historical price data to show how two stocks performed over the same period and how much their prices fluctuated.

## MVP

Users can select two stocks and compare their percentage returns, volatility, and largest percentage drops from a previous peak. Results appear side by side in a table with short explanations of each metric.

The app reads local CSV files, checks for invalid data, and uses matching dates for both stocks. If there isn't enough data to use, it displays an error message.

## How It Works

The form sends the selected stocks and dates to Flask. stockData.py reads the CSV files and checks their contents. It keeps dates that appear in both files and applies the selected date range. metrics.py calculates the results, which appear beside each other on the page.

![System diagram](System-Diagram.png)

## Tech Stack

- Python for processing stock data and calculating metrics.
- Flask for handling user selection and displaying comparison results.
- HTML and CSS for the stock selection page and comparison table.
- Python's built-in csv module and statistics module for reading data and performing calculations.
- Git and GitHub for version control and documentation.
- Local CSV files for data storage.

## Build Plan

1. Set up the GitHub repository, project folders, Python environment, and README.
2. Create a basic Flask application and confirm the homepage opens locally.
3. Find and verify historical stock data and add CSV files for a small sample selection of stocks. Document the source and file format.
4. Read stock data from CSV files and check for invalid or missing values. Use matching dates to compare two stocks over the same period.
5. Implement calculations like percentage return and volatility, and check small sample results against hand calculations.
6. Build an HTML form with two stock selectors and use the selections for the comparison calculations.
7. Display results in a comparison table with brief explanations of each metric.
8. Test the complete workflow and update the README with setup and usage instructions.

## Current Status

The MVP runs locally. Users can compare two stocks over the full dataset or an optional date range. The results include the actual comparison dates. The date-range feature was developed on its own branch and merged into main.

## How to Run

You need Python 3.9 or newer and Git installed. These commands are for macOS or Linux. Open Terminal and run `git clone https://github.com/ArjunNadakuduru/Stock-Comparison.git`, then `cd Stock-Comparison`.

Create a virtual environment with `python3 -m venv .venv` and activate it with `source .venv/bin/activate`. Run `python -m pip install -r requirements.txt` to install Flask and its dependencies.

Run `python app.py`, then open http://127.0.0.1:8080 in your browser. Choose two different stocks and click Compare. Press Control+C in Terminal when you want to stop the app.

You can leave the dates blank to compare the full dataset. You can also enter just a start date or an end date. The app uses matching trading dates within those limits and shows the actual period above the results. The included data is from 2017.

## Trying It Out

Choose AAPL as the first stock and MSFT as the second. Leave the dates blank and click Compare. The results should cover 251 trading dates, from January 3 to December 29, 2017. AAPL's return over that period should be 45.70%.

You can then try January 1 through January 31, 2017. The comparison should use 20 trading dates, with an AAPL return of 4.48%.

## Stock Data

The project uses local CSV files for Apple (AAPL), Microsoft (MSFT), and Alphabet Class A (GOOGL) from 2017. Each file contains 251 trading dates with Date and Close columns. Dates use YYYY-MM-DD format, and prices are in US dollars.

The source link and details about how the files were prepared are in [data/README.md](data/README.md).

## Data Processing

stockData.py reads each CSV file into a dictionary of dates and prices. It checks the column names and rejects invalid rows. It also checks for duplicate dates. Comparisons use at least three dates shared by both stocks, sorted from oldest to newest.

## Calculations

Return measures the percentage change from the first price to the last.

Volatility measures how much the percentage changes between matched prices vary. The app calculates their sample standard deviation without annualizing it.

Maximum drawdown is the largest percentage drop from an earlier peak. It is displayed as a positive percentage.

For example, the price sequence `100 -> 110 -> 99` gives an overall return of -1%. The drop from 110 to 99 gives a maximum drawdown of 10%. Volatility for that example is about 14.14%.

## Date Range

The start and end dates are optional. Both boundaries are included when a matching trading date exists. Leaving either field blank uses the available data on that side of the range. A comparison needs at least three matching trading dates.

## Tests

With the virtual environment active, run `python -m unittest discover -s tests -p "test*.py" -v` from the project folder.

There are 24 tests. Some check calculations against known answers. Others test date filtering or submit forms to Flask. Temporary files are used to check what happens when stock data is missing or invalid.

## Roadmap

- [x] Build the basic stock comparison app.
- [x] Add optional date ranges on a feature branch (Schedule feature).
- [x] Test the app and its error handling.
- [x] Finish the README and diagram and check setup from a fresh clone.
- [x] Record the walkthrough and add its link.
- [ ] Add historical price charts.
- [ ] Add automatic updates through a stock API.

## Planning Documents

- [Eisenhower Matrix](Eisenhower-Matrix.pdf)
- [System Diagram](System-Diagram.png)
- [Editable System Diagram](System-Diagram.drawio)

## Demo

[Watch the walkthrough](https://youtu.be/Q1YAiQ4Qc9A)