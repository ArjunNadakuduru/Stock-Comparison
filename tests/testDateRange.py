import unittest
from stockData import matchStocks


class DateRangeTests(unittest.TestCase):
    def testFullPeriod(self):
        dates, firstPrices, secondPrices = matchStocks("AAPL", "MSFT")
        self.assertEqual(len(dates), 251)
        self.assertEqual(dates[0], "2017-01-03")
        self.assertEqual(dates[-1], "2017-12-29")
        self.assertEqual(firstPrices[0], 116.15)
        self.assertEqual(secondPrices[0], 62.58)

    def testJanuary(self):
        dates, firstPrices, secondPrices = matchStocks(
            "AAPL", "MSFT", "2017-01-01", "2017-01-31"
        )
        self.assertEqual(len(dates), 20)
        self.assertEqual(dates[0], "2017-01-03")
        self.assertEqual(dates[-1], "2017-01-31")
        self.assertEqual(firstPrices[-1], 121.35)
        self.assertEqual(secondPrices[-1], 64.65)

    def testStartOnly(self):
        dates, firstPrices, secondPrices = matchStocks(
            "AAPL", "MSFT", "2017-12-27", ""
        )
        self.assertEqual(dates, ["2017-12-27", "2017-12-28", "2017-12-29"])

    def testEndOnly(self):
        dates, firstPrices, secondPrices = matchStocks(
            "AAPL", "MSFT", "", "2017-01-05"
        )
        self.assertEqual(dates, ["2017-01-03", "2017-01-04", "2017-01-05"])

    def testNonTradingDates(self):
        dates, firstPrices, secondPrices = matchStocks(
            "AAPL", "MSFT", "2017-01-07", "2017-01-16"
        )
        self.assertEqual(len(dates), 5)
        self.assertEqual(dates[0], "2017-01-09")
        self.assertEqual(dates[-1], "2017-01-13")

    def testReversedRange(self):
        with self.assertRaises(ValueError):
            matchStocks("AAPL", "MSFT", "2017-06-01", "2017-01-01")

    def testInvalidDates(self):
        for temp in ["2017-02-30", "not-a-date", "20170103"]:
            with self.assertRaises(ValueError):
                matchStocks("AAPL", "MSFT", temp, "")
            with self.assertRaises(ValueError):
                matchStocks("AAPL", "MSFT", "", temp)

    def testInsufficientData(self):
        for startDate, endDate in [
            ("2017-01-03", "2017-01-04"),
            ("2017-01-07", "2017-01-08"),
            ("2018-01-01", "2018-12-31")
        ]:
            with self.assertRaises(ValueError):
                matchStocks("AAPL", "MSFT", startDate, endDate)


if __name__ == "__main__":
    unittest.main()
