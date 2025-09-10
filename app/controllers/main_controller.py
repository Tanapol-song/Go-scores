import cv2

from services.generate_aruco_service import GenerateArucoService
from services.read_aruco_service import ReadArucoService
from services.detection_stone_service import DetectionStoneService

DICT_NAME = "DICT_4X4_50"


def main():
    detection = DetectionStoneService(warp_size=[800, 800], board_size=15)
    svc = GenerateArucoService(
        dict_name=DICT_NAME,
        marker_ids=[0, 1, 2, 3],
        make_board_flag=True,
    )
    svc.run()
    role_ids = svc.get_role_ids()

    start_aruco_detection = ReadArucoService(
        dict_name=DICT_NAME,
        camera_index=0,
        warp_size=[800, 800],
        role_ids=role_ids,
    )

    for warped in start_aruco_detection.start_aruco_detection():
        intersections = detection.extract_intersections_hough(warped)

        for x, y in intersections:
            cv2.circle(warped, (x, y), radius=4, color=(0, 255, 0), thickness=-1)

        cv2.imshow("Live Warped Board", warped)

        size = int(len(intersections) ** 0.5)
        print("size :", size)
        for i in range(size):
            row = intersections[i * size : (i + 1) * size]
            print(f"Row {i}: {row}")

    cv2.destroyAllWindows()
