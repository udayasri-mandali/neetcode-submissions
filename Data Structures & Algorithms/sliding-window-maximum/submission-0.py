class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n=len(nums)
        result=[]
        from collections import deque
        dq=deque()
        for i in range(n):
            while dq and nums[dq[-1]]<=nums[i]:
                dq.pop()
            while dq and dq[0]<i-k+1:
                dq.popleft()
            dq.append(i)
            if i>=k-1:
                result.append(nums[dq[0]])
        return result