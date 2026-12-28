class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st=set()
        maxi=0
        for i in range(len(nums)):
            st.add(nums[i])
        for it in st:
            if it-1 not in st:
                cnt=1
                x=it
                while x+1 in st:
                    x=x+1
                    cnt+=1
                maxi=max(cnt,maxi)
        return maxi