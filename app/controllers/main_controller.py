import cv2
from PySide6.QtWidgets import QMainWindow
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtCore import QTimer, QTime

from ui.generated.ui_main_windows import Ui_MainWindow
from services.generate_aruco_service import GenerateArucoService
from services.read_aruco_service import ReadArucoService
from services.detection_stone_service import DetectionStoneService

from services.go_board_classifier import GoBoardClassifier
from services.go_score_service import GoScoreCalculator


DICT_NAME = "DICT_4X4_50"


class MainController(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # --- Start State ---
        self.board_size = 9
        self.warp_size = [800, 800]
        self.camera_index = 0
        self.running = False

        # --- Init Services ---
        self.init_services()

        # --- Setup timer to Poll frame ---
        self.cam_timer = QTimer(self)
        self.cam_timer.timeout.connect(self.update_frame)

        # --- Setup timer to Display ---
        self.elapsed_time = QTime(0, 0, 0)
        self.game_timer = QTimer(self)
        self.game_timer.timeout.connect(self.update_time_display)

        # ==== connect File actions ====
        self.actionStart.triggered.connect(self.start_game)
        self.actionStop.triggered.connect(self.stop_game)
        self.actionExit.triggered.connect(self.close)
        self.actionCreate_Marker.triggered.connect(self.create_marker)

        # ==== connect Setting actions ====
        # camera index
        self.actionCamera_0.triggered.connect(lambda: self.set_camera(0))
        self.actionCamera_4.triggered.connect(lambda: self.set_camera(1))
        self.actionCamera_2.triggered.connect(lambda: self.set_camera(2))
        self.actionCamera_3.triggered.connect(lambda: self.set_camera(3))
        self.actionCamera_5.triggered.connect(lambda: self.set_camera(4))

        # board size
        self.actionsize_9x9.triggered.connect(lambda: self.set_board_size(9))
        self.actionsize_11x11.triggered.connect(lambda: self.set_board_size(11))
        self.actionsize_13x13.triggered.connect(lambda: self.set_board_size(13))
        self.actionsize_19x19.triggered.connect(lambda: self.set_board_size(19))

        # timer
        self.actionReset_Timer.triggered.connect(self.reset_timer)

    # ===== init or re-init services =====
    def init_services(self):
        self.detection = DetectionStoneService(
            warp_size=self.warp_size, board_size=self.board_size
        )
        self.aruco_service = GenerateArucoService(
            dict_name=DICT_NAME, marker_ids=[0, 1, 2, 3], make_board_flag=True
        )
        self.role_ids = self.aruco_service.get_role_ids()
        self.reader = ReadArucoService(
            dict_name=DICT_NAME,
            camera_index=self.camera_index,
            warp_size=self.warp_size,
            role_ids=self.role_ids,
        )

    # ===== game control =====
    def start_game(self):
        if not self.running:
            print("start_game clicked")
            self.running = True
            self.cam_timer.start(30)
            self.game_timer.start(1000)
            self.statusBar().showMessage("Game started")

    def stop_game(self):
        if self.running:
            self.running = False
            self.cam_timer.stop()
            self.game_timer.stop()
            self.statusBar().showMessage("Game stopped")

    def create_marker(self):
        if not self.running:
            self.aruco_service.run()
            self.statusBar().showMessage("Create Marker Success!")

    # ===== setters from menubar =====
    def set_camera(self, index: int):
        self.camera_index = index
        self.reader.set_camera_index(index)
        self.statusBar().showMessage(f"Camera switched to {index}")

    def set_board_size(self, size: int):
        self.board_size = size
        self.statusBar().showMessage(f"Board size set to {size}x{size}")

    def set_warp_size(self, w: int, h: int):
        self.warp_size = [w, h]
        self.init_services()
        self.statusBar().showMessage(f"Warp size set to {w}x{h}")

    def reset_timer(self):
        self.elapsed_time = QTime(0, 0, 0)
        self.timeDisplay.setText(self.elapsed_time.toString("mm:ss"))

    # # ===== update frame =====
    # def update_frame(self):
    #     ok, frame = self.reader.read_frame()
    #     if not ok:
    #         return

    #     # Display to QPixmap
    #     frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    #     h, w, ch = frame_rgb.shape
    #     qimg = QImage(frame_rgb.data, w, h, ch * w, QImage.Format.Format_RGB888)
    #     self.cameraView.setPixmap(QPixmap.fromImage(qimg))

    #     warped = self.reader.procees_marker(frame)
    #     if warped is None:
    #         return

    #     intersections = self.detection.extract_intersections_hough(warped)

    #     # grid = self.detection.classify_stones(warped, intersections, debug=True)
    #     # self.detection.print_board(grid)

    #     for x, y in intersections:
    #         cv2.circle(warped, (x, y), radius=4, color=(0, 255, 0), thickness=-1)
    #     cv2.imshow("Live Warped Board", warped)

    #     size = int(len(intersections) ** 0.5)
    #     print("size :", size)
    #     for i in range(size):
    #         row = intersections[i * size : (i + 1) * size]
    #         print(f"Row {i}: {row}")

    # ===== update frame =====
    def update_frame(self):
        ok, frame = self.reader.read_frame()
        if not ok:
            return

        # Display to QPixmap
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, ch = frame_rgb.shape
        qimg = QImage(frame_rgb.data, w, h, ch * w, QImage.Format.Format_RGB888)
        self.cameraView.setPixmap(QPixmap.fromImage(qimg))

        # === detect และ warp กระดาน ===
        warped = self.reader.procees_marker(frame)
        if warped is None:
            return

        # === หา intersections ด้วย Hough ===
        intersections = self.detection.extract_intersections_hough(warped)
        if not intersections or len(intersections) < 9:
            return

        # === จัด intersections เป็น row/column ===
        size = int(len(intersections) ** 0.5)
        intersections_2d = [
            intersections[i * size : (i + 1) * size] for i in range(size)
        ]

        # === Classify สีหมาก ===
        classifier = GoBoardClassifier(intersections_2d)
        board = classifier.classify_from_frame(warped)

        print("---- BOARD STATE ----")
        for row in board:
            print(row)

        # === (Optional) แสดงคะแนน ===
        calc = GoScoreCalculator(board)
        result = calc.calculate_score()
        print("SCORE:", result)

        # === วาดจุดตัดบนภาพ ===
        for x, y in intersections:
            cv2.circle(warped, (x, y), radius=3, color=(0, 255, 0), thickness=-1)
        cv2.imshow("Live Warped Board", warped)

        # === Debug แสดงขนาดกระดาน ===
        print("Board size:", size)

    def update_time_display(self):
        self.elapsed_time = self.elapsed_time.addSecs(1)
        self.timeDisplay.setText(self.elapsed_time.toString("mm:ss"))

    def closeEvent(self, event):
        self.cam_timer.stop()
        self.reader.release()
        super().closeEvent(event)
