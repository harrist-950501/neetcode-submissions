class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        largestRec = 0

        for i, h in enumerate(heights):
            iS = i
            while stack and stack[-1][1] > h:
                jS, jH = stack.pop()
                iS = jS
                largestRec = max(largestRec, (i - jS) * jH)
            stack.append((iS, h))

        for jS, jH in stack:
            largestRec = max(largestRec, (len(heights) - jS) * jH)
        
        return largestRec
            