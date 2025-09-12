import cv2
import numpy as np
from typing import Dict, List

from utils.aruco_config import ARUCO_VALID, INNER_IDS


class ReadArucoService:
    def __init__(
        self,
        camera_index: int,
        dict_name: str,
        role_ids: Dict,
        warp_size: List[int],
        aruco_valid: Dict = ARUCO_VALID,
        inner_ids: Dict = INNER_IDS,
    ):
        # Pubilc State
        self.camera_index = camera_index
        self.dict_name = dict_name
        self.role_ids = role_ids
        self.warp_size = warp_size
        self.cap = None

        # Private State
        self.__aruco_valid = aruco_valid
        self.__inner_ids = inner_ids

    def __get_dictionary(self):
        aruco_valid = self.__aruco_valid

        if self.dict_name not in aruco_valid:
            raise ValueError(f"Unknown dictionary: {self.dict_name}")
        return cv2.aruco.getPredefinedDictionary(aruco_valid[self.dict_name])

    def __detect(self, gray, aruco_dict, params):
        if hasattr(cv2.aruco, "ArucoDetector"):
            detection = cv2.aruco.ArucoDetector(aruco_dict, params)
            return detection.detectMarkers(gray)
        return cv2.aruco.detectMarkers(gray, aruco_dict, params)

    def start_aruco_detection(self):
        aruco_dict = self.__get_dictionary()
        params = cv2.aruco.DetectorParameters()

        cap = cv2.VideoCapture(self.camera_index, cv2.CAP_DSHOW)
        if not cap.isOpened():
            raise RuntimeError("Failed to turn on camera...")
        print("[INFO] Enter 'q' to exit.")

        while True:
            ok, frame = cap.read()
            if not ok:
                break
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            corners, ids, _ = self.__detect(gray, aruco_dict, params)

            inner_pts = {}
            if ids is not None and len(ids) > 0:
                for i, mid in enumerate(ids.flatten()):
                    pts = corners[i].reshape(4, 2)
                    role = next(
                        (r for r, rid in self.role_ids.items() if rid == int(mid)), None
                    )
                    cv2.polylines(frame, [pts.astype(int)], True, (80, 255, 80), 2)

                    if role:
                        p = pts[self.__inner_ids[role]]
                        inner_pts[role] = tuple(np.int32(p))
                        cv2.circle(frame, inner_pts[role], 6, (0, 0, 255), -1)
                        cv2.putText(
                            frame,
                            role,
                            (inner_pts[role][0] + 6, inner_pts[role][1] - 6),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6,
                            (0, 0, 255),
                            2,
                            cv2.LINE_AA,
                        )

            if all(r in inner_pts for r in ("TL", "TR", "BR", "BL")):
                quad = np.array(
                    [
                        inner_pts["TL"],
                        inner_pts["TR"],
                        inner_pts["BR"],
                        inner_pts["BL"],
                    ],
                    dtype=np.int32,
                )
                cv2.polylines(frame, [quad], True, (0, 140, 255), 3)

                dst_w, dst_h = self.warp_size
                src_pts = np.array(
                    [
                        inner_pts["TL"],
                        inner_pts["TR"],
                        inner_pts["BR"],
                        inner_pts["BL"],
                    ],
                    dtype=np.float32,
                )
                dst_pts = np.array(
                    [[0, 0], [dst_w - 1, 0], [dst_w - 1, dst_h - 1], [0, dst_h - 1]],
                    dtype=np.float32,
                )
                matrix = cv2.getPerspectiveTransform(src_pts, dst_pts)
                warped = cv2.warpPerspective(frame, matrix, (dst_w, dst_h))

                yield warped
            cv2.imshow("Board inner-quad (TL/TR/BR/BL)", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

        cap.release()
        cv2.destroyAllWindows()

    def open(self):
        self.cap = cv2.VideoCapture(self.camera_index, cv2.CAP_DSHOW)
        if not self.cap.isOpened():
            raise RuntimeError(f"Failed to open camera index {self.camera_index}")

    def read_frame(self):
        if not hasattr(self, "cap") or self.cap is None:
            self.open()
        return self.cap.read()

    def procees_marker(self, frame):
        aruco_dict = self.__get_dictionary()
        params = cv2.aruco.DetectorParameters()

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        corners, ids, _ = self.__detect(gray, aruco_dict, params)

        inner_pts = {}
        print("frame type:", type(frame))
        if ids is not None and len(ids) > 0:
            for i, mid in enumerate(ids.flatten()):
                pts = corners[i].reshape(4, 2)
                role = next(
                    (r for r, rid in self.role_ids.items() if rid == int(mid)), None
                )
                cv2.polylines(frame, [pts.astype(int)], True, (80, 255, 80), 2)

                if role:
                    p = pts[self.__inner_ids[role]]
                    inner_pts[role] = tuple(np.int32(p))
                    cv2.circle(frame, inner_pts[role], 6, (0, 0, 255), -1)
                    cv2.putText(
                        frame,
                        role,
                        (inner_pts[role][0] + 6, inner_pts[role][1] - 6),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (0, 0, 255),
                        2,
                        cv2.LINE_AA,
                    )
        warped = None
        if all(r in inner_pts for r in ("TL", "TR", "BR", "BL")):
            quad = np.array(
                [
                    inner_pts["TL"],
                    inner_pts["TR"],
                    inner_pts["BR"],
                    inner_pts["BL"],
                ],
                dtype=np.int32,
            )
            cv2.polylines(frame, [quad], True, (0, 140, 255), 3)

            dst_w, dst_h = self.warp_size
            src_pts = np.array(
                [
                    inner_pts["TL"],
                    inner_pts["TR"],
                    inner_pts["BR"],
                    inner_pts["BL"],
                ],
                dtype=np.float32,
            )
            dst_pts = np.array(
                [[0, 0], [dst_w - 1, 0], [dst_w - 1, dst_h - 1], [0, dst_h - 1]],
                dtype=np.float32,
            )
            matrix = cv2.getPerspectiveTransform(src_pts, dst_pts)
            warped = cv2.warpPerspective(frame, matrix, (dst_w, dst_h))

        return warped

    def release(self):
        """ปิดกล้อง"""
        if hasattr(self, "cap") and self.cap and self.cap.isOpened():
            self.cap.release()
            self.cap = None

    def set_camera_index(self, index: int):
        """เปลี่ยนกล้องขณะรัน"""
        self.camera_index = index
        self.release()
        self.open()
