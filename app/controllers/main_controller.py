from services.generate_aruco_service import GenerateArucoService
from services.read_aruco_service import ReadArucoService

DICT_NAME = "DICT_4X4_50"


def main():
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

    start_aruco_detection.start_aruco_detection()
