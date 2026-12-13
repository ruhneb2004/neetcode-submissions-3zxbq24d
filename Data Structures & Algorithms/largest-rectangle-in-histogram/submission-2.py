class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        st = []
        mA = 0

        for i, h in enumerate(heights):
            tI = i
            while st and st[-1][0] >= h:
                mA = max(mA, st[-1][0] * (i - st[-1][1]))
                tI = st.pop()[1]
            st.append((h, tI))
        h = len(heights)
        for i in range(len(st)):
            mA = max(mA, st[-1][0] * (h - st.pop()[1]))
        return mA