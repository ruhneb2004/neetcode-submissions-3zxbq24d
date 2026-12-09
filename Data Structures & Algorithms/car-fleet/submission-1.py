class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        ps = []
        st = []
        fc = 0
        for i in range(len(position)):
            ps.append((position[i], speed[i]))
        ps.sort(reverse=True)

        for p, s in ps:
            t = (target - p) / s
            if not st or st[-1] < t:
                fc += 1
                st.append(t)
        
        return fc