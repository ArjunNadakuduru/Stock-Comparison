# Stock Comparison Tool

## Project Goal
I want to make it easier to compare stocks rather than just looking at current prices. This project will use historical price data to show how two stocks performed over the same period and how much their prices fluctuated.

## MVP
The first version will let users select two stocks and compare their percentage returns, volatility, and largest percentage drops from a previous peak. Results will appear side by side in a table with short explanations of each metric.

The app will read local CSV files, check for invalid data, and use matching dates for both stocks. If there isn't enough data to use, it will display an error message.

## Future Plans
After the basic comparison app work, I would like to add:
-Charts showing historical prices.
-Automatic price updates through a stock API

## Tech Stack
-Python for processing stock data and for calculating metrics.
-Flask for handling user selection and displaying results of comparisons.
-HTML and CSS for selecting stocks, pages, and comparison tables.
-Python's built-in csv module and statistics module for reading data and performing calculations.
-Git and GitHub will be used for version control and documentation.
-Local CSV files will be used for the data rather than a live API for the MVP.

## Build Plan
1. Set up the GitHub repository, folders for project, python envioronment, and README.
2. Create basic Flask application and confirm homepage opens locally.
3. Find and verify historical stock data and add CSV files for a small sample selection of stocks. Document the source and file format.
4. Read stock data from CSV files and check for invalid or missing values. Use matching dates to compare two stocks over the same period.
5. Implement calculations like percentage return, volatility, etc., and check small sample results against hand calculations.
6. Build HTML form with two stock selectors and use the selections of stocks for the comparison calculations.
7. Display results in a use friendly comparison table with brief explanations of what each metric is.
8. Test the complete platform workflow and update the README with instructions on setup and usage.

## Current Status
The MVP runs locally. Users can compare two stocks over the full dataset or an optional date range. The results show return, volatility, maximum drawdown, and the actual comparison dates.

## Planning Documents
- [Eisenhower Matrix](Eisenhower-Matrix.pdf)
- [System Diagram](System-Diagram.png)
- [Editable System Diagram](System-Diagram.drawio)

## How to Run
You need Python 3.9 or newer and Git installed. On macOS or Linux, open Terminal and run `git clone https://github.com/ArjunNadakuduru/Stock-Comparison.git`, then run `cd Stock-Comparison` to open the project folder. Run `python3 -m venv .venv` to create a virtual environment, then `source .venv/bin/activate` to activate it. Install Flask by running `python -m pip install -r requirements.txt`. Start the app with `python app.py` and open http://127.0.0.1:8080 in your browser. Choose two different stocks and click Compare to view the results. To stop the app from running press Control+C in the terminal.

## Stock Data
The project uses local CSV files for Apple, Microsoft, and Alphabet Class A (GOOGL) from 2017. Each file contains 251 trading dates with Date and Close columns. The details for source and file are in [data/README.md](data/README.md).

## Data Processing
stockData.py reads each CSV file into a dictionary of dates and prices. It checks for missing files, incorrect columns, invalid dates, invalid prices, and duplicate dates. Comparisons use at least three dates shared by both stocks which are sorted from oldest to newest.

## Calculations
metrics.py calculates percentage return, volatility, and maximum drawdown. Return is the percentage change from the first price to the last. Volatility is the sample standard deviation of percentage changes between consecutive matched dates. Maximum drawdown is the largest percentage drop from a previous peak and is shown as a positive percentage.

For the prices 100, 110, and 99, the return is -1%, volatility is about 14.14%, and maximum drawdown is 10%.

## Tests
Run `python3 -m unittest discover -s tests -p "test*.py"` from the project folder. The tests check known results, constant prices, rising and falling prices, drawdowns before and after a new peak, and invalid input.

## Date Range
The start and end dates are optional and include matching trading dates on both boundaries. Leaving either field blank uses the available data on that side of the range. The included data covers 2017. A comparison needs at least three matching trading dates.

## Roadmap
- [x] Build the MVP with stock selection and comparison results.
- [x] Add custom date ranges on a feature branch (Schedule feature).
- [ ] Test the complete app and fix issues.
- [ ] Finish the README and system diagram and check a fresh clone.
- [ ] Record the walkthrough and add the video link.
