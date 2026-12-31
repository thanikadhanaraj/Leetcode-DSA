class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        m, n = len(board), len(board[0])
        dirs = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1),
        ]

        for r in range(m):
            for c in range(n):
                live = 0
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and board[nr][nc] % 2 == 1:
                        live += 1

                if board[r][c] == 1 and (live < 2 or live > 3):
                    board[r][c] = 3  # live -> dead
                elif board[r][c] == 0 and live == 3:
                    board[r][c] = 2  # dead -> live

        for r in range(m):
            for c in range(n):
                if board[r][c] == 2:
                    board[r][c] = 1
                elif board[r][c] == 3:
                    board[r][c] = 0
