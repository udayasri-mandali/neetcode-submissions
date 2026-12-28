class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_len=len(s1)
        s2_len=len(s2)
        arr_s1=[0]*26
        arr_s2=[0]*26
        if s2_len<s1_len:
            return False
        for ch in range(s1_len):
            arr_s1[ord(s1[ch])-ord('a')]+=1
            arr_s2[ord(s2[ch])-ord('a')]+=1
        if arr_s1==arr_s2:
            return True
        for ch in range(s1_len,s2_len):
            arr_s2[ord(s2[ch])-ord('a')]+=1
            arr_s2[ord(s2[ch-s1_len])-ord('a')]-=1
            if arr_s2==arr_s1:
                return True
        return False
            

        