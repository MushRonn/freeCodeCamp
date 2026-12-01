# Implement the N-Queens Algorithm

def dfs_n_queens(n):
    if n < 1:
        return []

    solutions = []
    board = []

    def search(row):
        if row == n:
            solutions.append(board.copy())
            return

        for column in range(n):
            is_safe = True

            for previous_row in range(row):
                previous_column = board[previous_row]

                if (
                    column == previous_column
                    or abs(column - previous_column) == row - previous_row
                ):
                    is_safe = False
                    break

            if is_safe:
                board.append(column)
                search(row + 1)
                board.pop()

    search(0)
    return solutions