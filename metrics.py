import math
import statistics


def calculateMetrics(prices):
    if len(prices) < 3:
        raise ValueError("At least three prices are needed.")
    for temp in prices:
        if not math.isfinite(temp) or temp <= 0:
            raise ValueError("Prices must be positive finite numbers.")

    totalReturn = (prices[-1] / prices[0] - 1) * 100
    priceReturns = []
    for index in range(1, len(prices)):
        tempReturn = (prices[index] / prices[index - 1] - 1) * 100
        priceReturns.append(tempReturn)
    volatility = statistics.stdev(priceReturns)

    peak = prices[0]
    maxDrawdown = 0
    for temp in prices:
        if temp > peak:
            peak = temp
        tempDrop = (peak - temp) / peak * 100
        if tempDrop > maxDrawdown:
            maxDrawdown = tempDrop

    return {
        "return": totalReturn,
        "volatility": volatility,
        "maxDrawdown": maxDrawdown
    }
