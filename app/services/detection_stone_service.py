import cv2
import numpy as np
from typing import List, Tuple


class DetectionStoneService:
    def __init__(self, warp_size: Tuple[int, int], board_size: int):
        self.warp_size = warp_size
        self.board_size = board_size

    def extract_intersections_hough(
        self, warped_img, debug=False
    ) -> List[Tuple[int, int]]:
        gray = cv2.cvtColor(warped_img, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (3, 3), 0)
        edges = cv2.Canny(blur, 50, 150, apertureSize=3)

        lines = cv2.HoughLinesP(
            edges, 1, np.pi / 180, threshold=100, minLineLength=100, maxLineGap=10
        )
        if lines is None:
            return []

        horizontals = []
        verticals = []

        for line in lines:
            x1, y1, x2, y2 = line[0]
            if abs(y2 - y1) < 10:  # แนวนอน
                horizontals.append((y1 + y2) // 2)
            elif abs(x2 - x1) < 10:  # แนวตั้ง
                verticals.append((x1 + x2) // 2)

        # ลบค่าเบี้ยวๆซ้ำด้วย np.unique
        horizontals = np.unique(horizontals).tolist()
        verticals = np.unique(verticals).tolist()

        # จัดกลุ่มคล้าย cluster_lines
        def cluster_lines(lines: List[int], expected_n: int) -> List[int]:
            lines.sort()
            if not lines:
                return []
            clusters, cur = [], [lines[0]]
            for p in lines[1:]:
                if p <= cur[-1] + 10:
                    cur.append(p)
                else:
                    clusters.append(cur)
                    cur = [p]
            clusters.append(cur)
            centers = [int(np.mean(c)) for c in clusters]
            if len(centers) > expected_n:
                idx = np.linspace(0, len(centers) - 1, expected_n).round().astype(int)
                centers = [centers[i] for i in idx]
            elif len(centers) < expected_n:
                centers = (
                    np.linspace(centers[0], centers[-1], expected_n)
                    .round()
                    .astype(int)
                    .tolist()
                )
            return centers

        x_centers = cluster_lines(verticals, self.board_size)
        y_centers = cluster_lines(horizontals, self.board_size)

        intersections = [(x, y) for y in y_centers for x in x_centers]

        if debug:
            img_debug = warped_img.copy()
            for pt in intersections:
                cv2.circle(img_debug, pt, 4, (0, 255, 0), -1)
            cv2.imshow("Hough Intersections", img_debug)
            cv2.waitKey(0)

        return intersections

    def classify_stones(
        self, warped_img, intersections: List[Tuple[int, int]], debug=False
    ) -> List[List[str]]:
        grid = [["." for _ in range(self.board_size)] for _ in range(self.board_size)]

        for j in range(self.board_size):
            for i in range(self.board_size):
                x, y = intersections[j * self.board_size + i]

                r = 10
                x1, y1 = max(0, x - r), max(0, y - r)
                x2, y2 = min(self.warp_size[0], x + r), min(self.warp_size[1], y + r)

                roi = warped_img[y1:y2, x1:x2]
                if roi.size == 0:
                    continue

                gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
                mean_val = np.mean(gray)

                # threshold เบื้องต้น (ปรับตามสภาพจริง)
                if mean_val < 80:
                    grid[j][i] = "B"
                elif mean_val > 180:
                    grid[j][i] = "W"
                else:
                    grid[j][i] = "."

                if debug:
                    color = (
                        (0, 255, 0)
                        if grid[j][i] == "."
                        else ((0, 0, 0) if grid[j][i] == "B" else (255, 255, 255))
                    )
                    cv2.circle(warped_img, (x, y), 6, color, -1)

        if debug:
            cv2.imshow("Detected Stones", warped_img)
            cv2.waitKey(0)

        return grid

    def print_board(self, grid: List[List[str]]):
        for row in grid:
            print(" ".join(row))
