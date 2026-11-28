# Stock Data
The CSV files contain daily closing prices for Apple (AAPL), Microsoft (MSFT), and Alphabet Class A (GOOGL). Each file has 251 trading dates, from January 3 to December 29, 2017.
The data comes from all_stocks_5yr.csv in Plotly's datasets repository:
https://github.com/plotly/datasets/blob/53cd4f5c9e682f59a9b86b6229aa304e570e09dc/all_stocks_5yr.csv
Only the 2017 rows for the three stocks were kept. The original date and close columns were renamed to Date and Close. Each stock was saved in a separate file sorted by date with the original price values.
Date uses YYYY-MM-DD format while Close is the closing stock price in US dollars. Dates that did not have a recorded trading price are not filled in.
