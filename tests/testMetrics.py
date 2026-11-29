import math
import unittest
from metrics import calculateMetrics


class MetricsTests(unittest.TestCase):
    def testKnownPrices(self):
        result = calculateMetrics([100, 110, 99])
        self.assertAlmostEqual(result["return"], -1)
        self.assertAlmostEqual(result["volatility"], math.sqrt(200))
        self.assertAlmostEqual(result["maxDrawdown"], 10)

    def testConstantPrices(self):
        result = calculateMetrics([100, 100, 100])
        self.assertEqual(result["return"], 0)
        self.assertEqual(result["volatility"], 0)
        self.assertEqual(result["maxDrawdown"], 0)

    def testIncreasingPrices(self):
        result = calculateMetrics([100, 110, 121])
        self.assertAlmostEqual(result["return"], 21)
        self.assertAlmostEqual(result["volatility"], 0)
        self.assertEqual(result["maxDrawdown"], 0)

    def testDecreasingPrices(self):
        result = calculateMetrics([100, 90, 81])
        self.assertAlmostEqual(result["return"], -19)
        self.assertAlmostEqual(result["volatility"], 0)
        self.assertAlmostEqual(result["maxDrawdown"], 19)

    def testDrawdownBeforeHighestPrice(self):
        result = calculateMetrics([100, 80, 60, 120, 114])
        self.assertAlmostEqual(result["maxDrawdown"], 40)

    def testDrawdownAfterNewPeak(self):
        result = calculateMetrics([100, 80, 120, 84])
        self.assertAlmostEqual(result["maxDrawdown"], 30)

    def testTooFewPrices(self):
        for prices in [[], [100], [100, 110]]:
            with self.assertRaises(ValueError):
                calculateMetrics(prices)

    def testInvalidPrices(self):
        for temp in [0, -10, float("nan"), float("inf"), float("-inf")]:
            with self.assertRaises(ValueError):
                calculateMetrics([100, temp, 120])


if __name__ == "__main__":
    unittest.main()
