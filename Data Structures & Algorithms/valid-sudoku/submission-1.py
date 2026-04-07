class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_sets = [set() for _ in range(9)]
        column_sets = [set() for _ in range(9)]
        subgrid_sets = [[set() for _ in range(3)] for _ in range(3)]

        for r in range(9): 
            for c in range(9): 
                cell = board[r][c]
                
                if cell == '.':
                    continue
            

                if cell in row_sets[r]:
                    return False
                if cell in column_sets[c]:
                    return False
                if cell in subgrid_sets[r // 3][c // 3]:
                    return False

                row_sets[r].add(cell)
                column_sets[c].add(cell)
                subgrid_sets[r // 3][c // 3].add(cell)
        
        return True