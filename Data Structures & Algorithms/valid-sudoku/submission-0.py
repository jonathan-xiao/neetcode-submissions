class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            arr = [0] * 9
            for j in range(9):
                if board[i][j] == ".":
                    continue
                else:
                    digit = int(board[i][j]) - 1
                    if arr[digit] == 1:
                        return False
                    else:
                        arr[digit] = 1

        for j in range(9):
            arr = [0] * 9
            for i in range(9):
                if board[i][j] == ".":
                    continue
                else:
                    digit = int(board[i][j]) - 1
                    if arr[digit] == 1:
                        return False
                    else:
                        arr[digit] = 1
        
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                arr = [0] * 9
                for i in range(box_row, box_row + 3):
                    for j in range(box_col, box_col + 3):
                        if board[i][j] == ".":
                            continue
                        digit = int(board[i][j]) - 1
                        if arr[digit] == 1:
                            return False
                        arr[digit] = 1

        return True

