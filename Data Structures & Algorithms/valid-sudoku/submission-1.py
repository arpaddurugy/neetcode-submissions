class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row=[set() for _ in range(9)]
        colums=[set() for _ in range(9)]
        subbox=[set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                val=board[r][c]
                if val == ".":
                    continue
                if val in row[r]:
                    return False
                row[r].add(val)
                if val in colums[c]:
                    return False
                colums[c].add(val)
                subrow=(r//3)*3
                subcol=c//3
                finalsub= subrow+subcol
                if val in subbox[finalsub]:
                    return False
                subbox[finalsub].add(val)
        return True
