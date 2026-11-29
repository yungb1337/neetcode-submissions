class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        

        #1)make 9 hashmaps for squares
        #2)and do checks of each row and column 9 times and store in dict to see if it exist for the current element and store it

        #dict = {(0,1,2) : [(0,1,2), (3,4,5), (6,7,8)] }
        #i = 0
         #for x in d:
            #while first 3 sq are done
            #then
            #i = i+1
            #d[x[i]] = d.pop(x)
        # Check rows
        for x in range(9):
            s = set()
            for y in board[x]:
                if y == '.':
                    continue

                if y in s:
                    return False

                s.add(y)

        # Check columns
        for x in range(9):
            s = set()
            for y in range(9):
                val = board[y][x]

                if val == '.':
                    continue

                if val in s:
                    return False

                s.add(val)

        # Check 3x3 squares
        for br in range(3):
            for bc in range(3):
                s = set()

                for x in range(br*3,br*3+3):
                    for y in range(bc*3,bc*3+3):
                        if board[x][y] == '.':
                            continue
                        if board[x][y] not in s:
                            s.add(board[x][y])
                        else:
                            return False

        return True