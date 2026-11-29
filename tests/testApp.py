import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from app import app


class AppTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def testHome(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'name="firstStock"', response.data)
        self.assertIn(b'name="startDate"', response.data)
        self.assertNotIn(b"<h2>Results</h2>", response.data)
        with self.client.get("/static/style.css") as temp:
            self.assertEqual(temp.status_code, 200)

    def testFullComparison(self):
        response = self.client.post("/", data={"firstStock": "AAPL", "secondStock": "MSFT"})
        self.assertEqual(response.status_code, 200)
        text = response.get_data(as_text=True)
        self.assertIn("251 matching trading dates", text)
        for temp in ["45.70%", "36.69%", "1.15%", "0.93%", "8.86%", "6.00%"]:
            self.assertIn(temp, text)

    def testFilteredComparison(self):
        response = self.client.post("/", data={
            "firstStock": "AAPL", "secondStock": "MSFT",
            "startDate": "2017-01-01", "endDate": "2017-01-31"
        })
        self.assertEqual(response.status_code, 200)
        text = response.get_data(as_text=True)
        self.assertIn("20 matching trading dates", text)
        self.assertIn("4.48%", text)
        self.assertIn("3.31%", text)
        self.assertIn('name="startDate" value="2017-01-01"', text)
        self.assertIn('name="endDate" value="2017-01-31"', text)

    def testOtherStockPairs(self):
        for firstStock, secondStock in [
            ("AAPL", "GOOGL"), ("MSFT", "GOOGL"), ("MSFT", "AAPL"),
            ("GOOGL", "AAPL"), ("GOOGL", "MSFT")
        ]:
            response = self.client.post("/", data={
                "firstStock": firstStock, "secondStock": secondStock
            })
            self.assertEqual(response.status_code, 200)
            self.assertIn(b"<h2>Results</h2>", response.data)
            self.assertIn(b"251 matching trading dates", response.data)

    def testInvalidSelections(self):
        for fields, message in [
            ({}, "Choose two different stocks."),
            ({"firstStock": "AAPL", "secondStock": "AAPL"}, "Choose two different stocks."),
            ({"firstStock": "INVALID", "secondStock": "MSFT"}, "Choose a stock from the available list.")
        ]:
            response = self.client.post("/", data=fields)
            self.assertEqual(response.status_code, 200)
            self.assertIn(message, response.get_data(as_text=True))
            self.assertNotIn(b"<h2>Results</h2>", response.data)

    def testInvalidRanges(self):
        for startDate, endDate, message in [
            ("2017-06-01", "2017-01-01", "start date must be on or before"),
            ("2017-01-03", "2017-01-04", "at least three matching trading dates"),
            ("2018-01-01", "2018-12-31", "at least three matching trading dates"),
            ("not-a-date", "", "YYYY-MM-DD")
        ]:
            response = self.client.post("/", data={
                "firstStock": "AAPL", "secondStock": "MSFT",
                "startDate": startDate, "endDate": endDate
            })
            self.assertEqual(response.status_code, 200)
            self.assertIn(message, response.get_data(as_text=True))
            self.assertNotIn(b"<h2>Results</h2>", response.data)

    def testMissingFile(self):
        with tempfile.TemporaryDirectory() as temp:
            with patch("stockData.dataFolder", Path(temp)):
                response = self.client.post("/", data={"firstStock": "AAPL", "secondStock": "MSFT"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"The data file for AAPL is missing.", response.data)
        self.assertNotIn(b"<h2>Results</h2>", response.data)

    def testInvalidFile(self):
        with tempfile.TemporaryDirectory() as temp:
            tempPath = Path(temp)
            with patch("stockData.dataFolder", tempPath):
                for contents, message in [
                    ("Date,Close\n", "No prices were found"),
                    ("Date,Close\n2017-01-03,bad\n", "invalid date or price"),
                    ("Date,Close\n2017-01-03,100\n2017-01-03,110\n", "duplicate date")
                ]:
                    (tempPath / "AAPL.csv").write_text(contents)
                    response = self.client.post("/", data={"firstStock": "AAPL", "secondStock": "MSFT"})
                    self.assertEqual(response.status_code, 200)
                    self.assertIn(message, response.get_data(as_text=True))
                    self.assertNotIn(b"<h2>Results</h2>", response.data)


if __name__ == "__main__":
    unittest.main()
