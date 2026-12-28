class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s:
            return ""

        # 1. Count what characters we need from t
        countT = {}
        for c in t:
            countT[c] = countT.get(c, 0) + 1

        window = {}
        have, need = 0, len(countT)
        res, resLen = [-1, -1], float("inf")
        left = 0

        # 2. Expand the window with the right pointer
        for right in range(len(s)):
            c = s[right]
            window[c] = window.get(c, 0) + 1

            # If the current character's count matches what we need, increment 'have'
            if c in countT and window[c] == countT[c]:
                have += 1

            # 3. Shrink the window from the left as long as it's valid
            while have == need:
                # Update our result if this window is smaller than the last one
                if (right - left + 1) < resLen:
                    res = [left, right]
                    resLen = (right - left + 1)

                # Pop from the left pointer
                window[s[left]] -= 1
                if s[left] in countT and window[s[left]] < countT[s[left]]:
                    have -= 1
                left += 1

        l, r = res
        return s[l:r+1] if resLen != float("inf") else ""