class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit=0
        miniprice=math.inf
        for num in prices:
            if num<miniprice:
                miniprice=num
            max_profit=max(max_profit,num-miniprice)
        return max_profit