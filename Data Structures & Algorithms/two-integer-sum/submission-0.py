class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d=dict()
        for i,num in enumerate(nums):
            comp=target-num
            if comp in d:
                return [d[comp],i]
            d[num]=i
        return [-1,-1]