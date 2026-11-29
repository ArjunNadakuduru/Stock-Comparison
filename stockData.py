import csv
import math
from datetime import date
from pathlib import Path

stockNames = {
    "AAPL": "Apple",
    "MSFT": "Microsoft",
    "GOOGL": "Alphabet Class A"
}

dataFolder = Path(__file__).resolve().parent / "data"


def loadStock(stock):
    if stock not in stockNames:
        raise ValueError("Choose a stock from the available list.")

    prices = {}
    stockPath = dataFolder / (stock + ".csv")

    try:
        with open(stockPath, newline="", encoding="utf-8-sig") as stockFile:
            reader = csv.DictReader(stockFile)
            if reader.fieldnames != ["Date", "Close"]:
                raise ValueError(f"{stock} must have Date and Close columns.")

            for rowNumber, temp in enumerate(reader, start=2):
                if None in temp:
                    raise ValueError(f"{stock} has extra values on row {rowNumber}.")

                try:
                    tempDate = temp["Date"]
                    parsedDate = date.fromisoformat(tempDate)
                    if parsedDate.isoformat() != tempDate:
                        raise ValueError("Invalid date format.")
                    tempPrice = float(temp["Close"])
                except (ValueError, TypeError):
                    raise ValueError(f"{stock} has an invalid date or price on row {rowNumber}.")

                if not math.isfinite(tempPrice) or tempPrice <= 0:
                    raise ValueError(f"{stock} needs a positive finite price on row {rowNumber}.")
                if tempDate in prices:
                    raise ValueError(f"{stock} has a duplicate date: {tempDate}.")

                prices[tempDate] = tempPrice
    except FileNotFoundError:
        raise ValueError(f"The data file for {stock} is missing.")
    except (OSError, UnicodeError, csv.Error):
        raise ValueError(f"Could not read the data file for {stock}.")

    if not prices:
        raise ValueError(f"No prices were found for {stock}.")

    return prices


def matchStocks(firstStock, secondStock):
    if firstStock == secondStock:
        raise ValueError("Choose two different stocks.")

    firstData = loadStock(firstStock)
    secondData = loadStock(secondStock)
    matchingDates = sorted(set(firstData) & set(secondData))

    if len(matchingDates) < 3:
        raise ValueError("The selected stocks need at least three matching dates.")

    firstPrices = [firstData[temp] for temp in matchingDates]
    secondPrices = [secondData[temp] for temp in matchingDates]
    return matchingDates, firstPrices, secondPrices
