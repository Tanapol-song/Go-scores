# app/services/go_score_service.py
from collections import deque


class GoScoreCalculator:
    def __init__(self, board):
        """
        board: 2D list เช่น [['B', '.', 'W'], ['.', '.', 'W'], ['B', '.', '.']]
        'B' = หมากดำ, 'W' = หมากขาว, '.' = ช่องว่าง
        """
        self.board = board
        self.size = len(board)
        self.visited = [[False] * self.size for _ in range(self.size)]
        self.directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def inside_board(self, x, y):
        return 0 <= x < self.size and 0 <= y < self.size

    def flood_fill_area(self, x, y):
        """
        ใช้ flood fill หาเขตว่างและตรวจว่าล้อมด้วยสีอะไร
        """
        queue = deque([(x, y)])
        area = [(x, y)]
        borders = set()
        self.visited[x][y] = True

        while queue:
            cx, cy = queue.popleft()
            for dx, dy in self.directions:
                nx, ny = cx + dx, cy + dy
                if not self.inside_board(nx, ny):
                    continue

                cell = self.board[nx][ny]
                if cell == ".":
                    if not self.visited[nx][ny]:
                        self.visited[nx][ny] = True
                        area.append((nx, ny))
                        queue.append((nx, ny))
                else:
                    borders.add(cell)

        # ถ้าบอร์เดอร์มีสีเดียว ถือว่าเป็นของสีนั้น
        owner = borders.pop() if len(borders) == 1 else None
        return owner, area

    def calculate_score(self):
        black_score = 0
        white_score = 0

        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] == "." and not self.visited[i][j]:
                    owner, area = self.flood_fill_area(i, j)
                    if owner == "B":
                        black_score += len(area)
                    elif owner == "W":
                        white_score += len(area)

        # รวมกับจำนวนหมากบนกระดาน
        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] == "B":
                    black_score += 1
                elif self.board[i][j] == "W":
                    white_score += 1

        return {"B": black_score, "W": white_score}
