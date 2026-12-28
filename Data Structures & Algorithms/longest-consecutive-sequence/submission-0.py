class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        lastsmaller=-math.inf
        cnt=0
        maxi=0
        for i in range(len(nums)):
            if nums[i]-1==lastsmaller:
                cnt+=1
                lastsmaller=nums[i]
            elif nums[i]!=lastsmaller:
                cnt=1
                lastsmaller=nums[i]
            maxi=max(maxi,cnt)
        return maxi