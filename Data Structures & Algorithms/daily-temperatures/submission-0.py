class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # [(38,1), (36,3)] => monotonic Stack
        # [1, ] => res

        st = []
        res = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            while st and st[-1][0] < t:
                res[st[-1][1]] = i - st[-1][1]
                st.pop()
            st.append([t, i])
        return res

