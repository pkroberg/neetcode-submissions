class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        L = 0
        R = 1
        maxP = 0

        while R < len(prices):
            if prices[L] > prices[R]:
                L = R
            price = prices[R] - prices[L]
            maxP = max(maxP, price)

            R += 1

        return maxP