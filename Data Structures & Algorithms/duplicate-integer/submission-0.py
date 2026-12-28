class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        d=dict()
        for num in nums:
            if num in d:
                d[num]+=1
            else:
                d[num]=1
        for k,v in d.items():
            if v>1:
                return True
        return False
