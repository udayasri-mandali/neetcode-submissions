class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        freq=dict()
        n=len(s)
        left=0
        max_len=0
        for i in range(n):
            freq[s[i]]=freq.get(s[i],0)+1
            while freq[s[i]]>1:
                freq[s[left]]-=1
                left+=1
                if freq[s[left]]==0:
                    del freq[s[left]]
                
            max_len=max(max_len,i-left+1)
        return max_len