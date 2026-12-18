class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        col = [0] * (n + 1)
        solutions = []

        def promising(k):
            for i in range(1, k):
                same_column = col[i] == col[k]
                same_diagonal = abs(col[i] - col[k]) == k - i

                if same_column or same_diagonal:
                    return False

            return True

        def queens(i):
            if not promising(i):
                return

            if i == n:
                board = []

                for column in col[1:]:
                    row = ["."] * n
                    row[column - 1] = "Q"
                    board.append("".join(row))

                solutions.append(board)
                return

            for j in range(1, n + 1):
                col[i + 1] = j
                queens(i + 1)

        queens(0)
        return solutions