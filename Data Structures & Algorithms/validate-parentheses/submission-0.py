class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        d={')':'(','}':'{',']':'['}
        for ch in s:
            if ch in d:
                top_element=stack.pop() if stack else "#"
                if  d[ch]!=top_element:
                    return False
            else:
                stack.append(ch)
        return not stack