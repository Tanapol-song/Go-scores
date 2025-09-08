from services.generate_aruco_service import GenerateArucoService


def main():
    svc = GenerateArucoService(
        dict_name="DICT_4X4_50",
        marker_ids=[0, 1, 2, 3],
        make_board_flag=True,
    )
    svc.run()


if __name__ == "__main__":
    main()
