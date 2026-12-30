class Solution:
    def numRookCaptures(self, board: list[list[str]]) -> int:
        rows, cols = len(board), len(board[0])
        rook_r = rook_c = 0

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "R":
                    rook_r, rook_c = r, c
                    break

        captures = 0
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for dr, dc in directions:
            r, c = rook_r + dr, rook_c + dc
            while 0 <= r < rows and 0 <= c < cols:
                cell = board[r][c]
                if cell == "p":
                    captures += 1
                    break
                if cell != ".":
                    break
                r += dr
                c += dc

        return captures
