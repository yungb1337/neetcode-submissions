class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        

        #1st row max
        #last row min

        row = len(matrix)
        col = len(matrix[0])


        top = 0
        bot = row-1

        while top <= bot:

            mid = (top+bot)//2

            
            if target > matrix[mid][col-1]:
                top = mid+1
            
            elif target < matrix[mid][0]:
                bot = mid-1
            
            else:
                left = 0
                r = col-1
                while left<=r:
                    m = (left+r)//2

                    elem = matrix[mid][m]
                    if elem == target:
                        return True
                    if target > elem:
                        left = m + 1
                    else:
                        r = m -1
                return False
        return False
                    
