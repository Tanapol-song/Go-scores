import cv2
import numpy as np
import math


class GoBoardClassifier:
    def __init__(self, intersections, radius_ratio=0.35):
        """
        intersections: list[list[(x, y)]] จุดตัดของตาราง 9x9 (หรือ 19x19)
        radius_ratio: สัดส่วนรัศมี sampling รอบจุดตัด เทียบกับระยะห่างเฉลี่ยระหว่างจุด
        """
        self.intersections = intersections
        self.radius_ratio = radius_ratio
        self.size = len(intersections)

        # คำนวณระยะเฉลี่ยระหว่างจุด (ใช้เป็นขนาดหมาก)
        dists = []
        for row in intersections:
            for (x1, y1), (x2, y2) in zip(row[:-1], row[1:]):
                dists.append(math.dist((x1, y1), (x2, y2)))
        self.mean_spacing = np.mean(dists)
        self.radius = int(self.mean_spacing * self.radius_ratio)

    def classify_from_frame(self, frame):
        """
        อ่านภาพและ classify จุดตัดทั้งหมด -> คืน board = [['B', '.', 'W'], ...]
        """
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)

        board = []
        for row in self.intersections:
            line = []
            for x, y in row:
                cell = self._classify_point(blurred, x, y)
                line.append(cell)
            board.append(line)
        return board

    def _classify_point(self, gray, x, y):
        """
        ตรวจสีของหมาก ณ จุด (x,y)
        """
        r = self.radius
        x1, y1 = int(max(0, x - r)), int(max(0, y - r))
        x2, y2 = int(min(gray.shape[1] - 1, x + r)), int(min(gray.shape[0] - 1, y + r))
        roi = gray[y1:y2, x1:x2]

        mean_val = np.mean(roi)
        # ค่าความสว่าง (0=ดำ, 255=ขาว)
        if mean_val < 70:
            return "B"  # หมากดำ
        elif mean_val > 180:
            return "W"  # หมากขาว
        else:
            return "."  # ช่องว่าง
