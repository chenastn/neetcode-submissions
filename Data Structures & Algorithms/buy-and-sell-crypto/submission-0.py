class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        """
        notes:
        we want to maximize profit which is sell - buy. if the current index is the sell value,
        we want to choose the maximum buy value to the left of index

        we can use a single for loop to iterate over the prices.
        we can then keep track of the minimum sell value and maximum profit value

        then we can simply return the maximum profit
        """
        max_profit = 0
        min_buy = prices[0]

        for price in prices:
            max_profit = max(max_profit, price - min_buy)
            min_buy = min(min_buy, price)

        return max_profit