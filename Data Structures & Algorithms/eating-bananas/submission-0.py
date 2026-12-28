class Solution:
    def isfind(self,piles,mid,h):
            total=0
            for pile in piles:
                total+=(pile+mid-1)//mid
            return total<=h
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left=1
        right=max(piles)
        ans=0
        while left<=right:
            mid=(right+left)//2
            if self.isfind(piles,mid,h):
                ans=mid
                right=mid-1
            else:
                left=mid+1
        return ans

        