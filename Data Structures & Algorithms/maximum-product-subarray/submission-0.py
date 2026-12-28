class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_prod=float("-inf")
        left=1
        right=1
        n=len(nums)
        for i in range(n):
            if left==0:
                left=1
            if right==0:
                right=1
            left*=nums[i]
            j=n-i-1
            right*=nums[j]
            max_prod=max(left,right,max_prod)
        return max_prod
        