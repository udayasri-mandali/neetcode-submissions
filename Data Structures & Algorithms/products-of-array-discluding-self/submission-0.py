class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod=1
        index=-1
        zero=0
        for i in range(len(nums)):
            if nums[i]==0:
                index=i
                zero+=1
            else:
                prod*=nums[i]
        result=[0]*len(nums)
        if zero==0:
            for i in range(len(nums)):
                result[i]=prod//nums[i]
        elif zero==1:
            result[index]=prod
        return result
