class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        largestRec = 0

        for i, h in enumerate(heights):
            while stack and heights[stack[-1]] > h:
                popH = heights[stack.pop()]
                r = i
                l = -1
                if stack:
                    l = stack[-1]
                largestRec = max(largestRec, (r - l - 1) * popH)
            stack.append(i)

        while stack:
            popH = heights[stack.pop()]
            l = -1
            if stack:
                l = stack[-1]
            
            largestRec = max(largestRec, (len(heights) -l - 1)  * popH)
        
        return largestRec