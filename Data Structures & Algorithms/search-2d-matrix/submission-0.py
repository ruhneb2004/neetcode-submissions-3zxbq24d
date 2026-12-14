class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        t, d = 0, len(matrix) - 1
        cL = len(matrix[0]) - 1
        r = 0
        while t <= d:
            m = (t + d) // 2
            if target >= matrix[m][0] and target <= matrix[m][cL]:
                r = m
                break
            elif target < matrix[m][0]:
                d = m - 1
            else:
                t = m + 1
        
        s, e = 0, cL

        while s <= e:
            m = (s + e) // 2    
            if matrix[r][m] > target:
                e = m - 1
            elif matrix[r][m] < target:
                s = m + 1
            else:
                return True
        return False


                
            