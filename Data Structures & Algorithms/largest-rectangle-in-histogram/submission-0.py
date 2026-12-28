class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxi=0
        stack=list()
        n=len(heights)
        for i in range(n):
            while stack and heights[stack[-1]]>heights[i]:
                ele=heights[stack[-1]]
                stack.pop()
                nse=i
                if stack:
                    pse=stack[-1]
                else:
                    pse=-1
                maxi=max(maxi,ele*(nse-pse-1))
            stack.append(i)
        while stack:
            ele=heights[stack[-1]]
            stack.pop()
            nse=n
            if stack:
                pse=stack[-1]
            else:
                pse=-1
            maxi=max(maxi,ele*(nse-pse-1))
        return maxi

                
