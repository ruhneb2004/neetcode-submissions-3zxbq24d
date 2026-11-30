class Solution:
    def trap(self, height: List[int]) -> int:
        mL, mR = [0] * len(height), [0] * len(height)

        for i in range(len(height)):
            if(i == 0):
                mL[i] = 0
                continue
            else:
                mL[i] = max(mL[i - 1], height[i - 1])
         
        for i in range(len(height)-1,-1,-1):
            if(i == len(height) - 1):
                mR[i] = 0
                continue
            else:
                mR[i] = max(mR[i + 1], height[i + 1])  
        res = 0
        for i in range(len(height)):
            temp = min(mL[i],mR[i]) - height[i]
            if temp < 0:
                continue
            res += temp
        return res