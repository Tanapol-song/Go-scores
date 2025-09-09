import os
import cv2
import numpy as np

from typing import Dict, List
from utils.aruco_config import ARUCO_VALID, DIR_PATH


class GenerateArucoService:
    def __init__(
        self,
        dict_name: str,
        marker_ids: list,
        size: int = 400,
        aruco_valid: Dict = ARUCO_VALID,
        dir_path: str = DIR_PATH,
        make_board_flag: bool = False,
    ):
        # ---Pubilc State---
        self.dict_name = dict_name
        self.marker_ids = marker_ids
        self.make_board_flag = make_board_flag

        # ---Private State---
        self.__size = size
        self.__dir_path = dir_path
        self.__aruco_valid = aruco_valid

        print(dir_path)

    def get_dictionary(self):
        aruco_valid = self.__aruco_valid

        if self.dict_name not in aruco_valid:
            raise ValueError(f"Unknown dictionary: {self.dict_name}")
        return cv2.aruco.getPredefinedDictionary(aruco_valid[self.dict_name])

    def get_role_ids(self) -> Dict[str, int]:
        roles = ["TL", "TR", "BL", "BR"]
        if len(self.marker_ids) != 4:
            raise ValueError(
                "marker_ids must contain exactly 4 elements for TL/TR/BL/BR."
            )
        return dict(zip(roles, self.marker_ids))

    def generate_marker_image(self, aruco_dict, marker_id: int):
        if hasattr(cv2.aruco, "generateImageMarker"):
            return cv2.aruco.generateImageMarker(aruco_dict, marker_id, self.__size)

        raise RuntimeError(
            "Your OpenCV build lacks ArUco marker generators. "
            "Please install opencv-contrib-python (e.g., 4.9.0.80)."
        )

    def save_marker(self, marker_id: int, gray_img: np.ndarray) -> str:
        out_path = os.path.join(self.__dir_path, f"aruco_id_{marker_id}.png")
        cv2.imwrite(out_path, gray_img)
        return out_path

    def generate_all_markers(self):
        aruco_dict = self.get_dictionary()

        bgr_list: List = []
        for m_id in self.marker_ids:
            gray = self.generate_marker_image(aruco_dict, m_id)
            out_path = self.save_marker(m_id, gray)

            print(f"Saved: {out_path}")
            gray = cv2.imread(out_path, cv2.IMREAD_GRAYSCALE)
            bgr = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
            bgr_list.append(bgr)
        return bgr_list

    def make_aruco_board(self, markers_bgr: Dict, labels: List, margin: int = 120):
        assert len(markers_bgr) == 4
        size = markers_bgr[0].shape[0]
        cell = size + 2 * margin
        board_h = 2 * cell
        board_w = 2 * cell
        board = np.ones((board_h, board_w, 3), dtype=np.uint8) * 255

        positions = [
            (0, 0, 0),  # TL
            (0, cell, 1),  # TR
            (cell, 0, 2),  # BL
            (cell, cell, 3),  # BR
        ]

        for (ry, rx, idx), label in zip(positions, labels):
            y0, x0 = ry + margin, rx + margin
            board[y0 : y0 + size, x0 : x0 + size] = markers_bgr[idx]
            cv2.putText(
                board,
                label,
                (x0, y0 - 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.0,
                (0, 0, 0),
                2,
                cv2.LINE_AA,
            )
        return board

    def save_board(self, markers_bgr: List):
        tl_id, tr_id, bl_id, br_id = self.marker_ids
        labels = [
            f"TL (id={tl_id})",
            f"TR (id={tr_id})",
            f"BL (id={bl_id})",
            f"BR (id={br_id})",
        ]

        board = self.make_aruco_board(markers_bgr, labels)
        out_board = os.path.join(self.__dir_path, f"aruco_board_2x2.png")
        cv2.imwrite(out_board, board)
        return out_board

    def run(self):
        os.makedirs(self.__dir_path, exist_ok=True)
        markers_bgr = self.generate_all_markers()
        if self.make_board_flag:
            board_path = self.save_board(markers_bgr)
            print(f"Saved board: {board_path}")
        print("Done.")
