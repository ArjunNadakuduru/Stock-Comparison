from flask import Flask, render_template, request
from stockData import stockNames, matchStocks
from metrics import calculateMetrics

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    firstStock = "AAPL"
    secondStock = "MSFT"
    comparison = None
    error = None

    if request.method == "POST":
        firstStock = request.form.get("firstStock", "")
        secondStock = request.form.get("secondStock", "")
        try:
            dates, firstPrices, secondPrices = matchStocks(firstStock, secondStock)
            comparison = {
                "firstMetrics": calculateMetrics(firstPrices),
                "secondMetrics": calculateMetrics(secondPrices),
                "startDate": dates[0],
                "endDate": dates[-1],
                "count": len(dates)
            }
        except ValueError as temp:
            error = str(temp)

    return render_template(
        "index.html",
        stockNames=stockNames,
        firstStock=firstStock,
        secondStock=secondStock,
        comparison=comparison,
        error=error
    )


if __name__ == "__main__":
    app.run(port=8080)
