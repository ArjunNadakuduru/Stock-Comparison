# Stock Comparison Tool

Compare two stocks using historical prices.

## The Problem

I wanted an easier way to compare how two stocks performed over the same period. Looking at their current prices alone does not show how much they fluctuated along the way.

## How It Works

The form sends the selected stocks and dates to Flask. stockData.py reads the CSV files and checks their contents. It keeps dates that appear in both files and applies the selected date range. metrics.py calculates the results, which appear beside each other on the page.

![System diagram](System-Diagram.svg)

## Tech Stack

Python handles the data processing and calculations. Flask connects that code to a webpage built with HTML and CSS. The csv and statistics modules come with Python. Stock prices are stored in local CSV files. Git tracks changes to the project, and the repository is hosted on GitHub.

## How to Run

You need Python 3.9 or newer and Git installed. These commands are for macOS or Linux. Open Terminal and run `git clone https://github.com/ArjunNadakuduru/Stock-Comparison.git`, then `cd Stock-Comparison`.

Create a virtual environment with `python3 -m venv .venv` and activate it with `source .venv/bin/activate`. Run `python -m pip install -r requirements.txt` to install Flask and its dependencies.

Run `python app.py`, then open http://127.0.0.1:8080 in your browser. Choose two different stocks and click Compare. Press Control+C in Terminal when you want to stop the app.

You can leave the dates blank to compare the full dataset. You can also enter just a start date or an end date. The app uses matching trading dates within those limits and shows the actual period above the results. The included data is from 2017.

## Trying It Out

Choose AAPL as the first stock and MSFT as the second. Leave the dates blank and click Compare. The results should cover 251 trading dates, from January 3 to December 29, 2017. AAPL's return over that period should be 45.70%.

You can then try January 1 through January 31, 2017. The comparison should use 20 trading dates, with an AAPL return of 4.48%.

## Calculations

Return measures the percentage change from the first price to the last.

Volatility measures how much the percentage changes between matched prices vary. The app calculates their sample standard deviation without annualizing it.

Maximum drawdown is the largest percentage drop from an earlier peak. It is displayed as a positive percentage.

For example, the price sequence `100 -> 110 -> 99` gives an overall return of -1%. The drop from 110 to 99 gives a maximum drawdown of 10%. Volatility for that example is about 14.14%.

## Stock Data

The bundled data comes from Plotly's historical stock dataset. Each stock has 251 recorded trading dates from 2017. The files have Date and Close columns, with prices in US dollars. Dates use YYYY-MM-DD format.

The source link and details about how the files were prepared are in [data/README.md](data/README.md).

## Tests

With the virtual environment active, run `python -m unittest discover -s tests -p "test*.py" -v` from the project folder.

There are 24 tests. Some check calculations against known answers. Others test date filtering or submit forms to Flask. Temporary files are used to check what happens when stock data is missing or invalid.

## Roadmap

- [x] Build the basic stock comparison app.
- [x] Add optional date ranges on a feature branch (Schedule feature).
- [x] Test the app and its error handling.
- [ ] Finish the README and diagram and check setup from a fresh clone.
- [ ] Record the walkthrough and add its link.
- [ ] Add historical price charts.
- [ ] Add automatic updates through a stock API.

## Planning Documents

- [Eisenhower Matrix](Eisenhower-Matrix.pdf)
- [Original editable diagram](System-Diagram.drawio)

## Demo

Not recorded yet.
