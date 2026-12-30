class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        row = len(matrix) - 1
        col = len(matrix[0])-1

        l = 0

        while l <= row:

            mid = (l+row)//2

            last_element = matrix[mid][-1] 
            if target > last_element:
                l = mid + 1

            elif target < matrix[mid][0]:
                row = mid - 1
            
            else:
                right = col
                left = 0 
                while left <= right:

                    m = (left+right)//2

                    if target == matrix[mid][m]:
                        return True
                    if target < matrix[mid][m]:
                        right = m-1
                    else:
                        left = m + 1
                return False
        return False