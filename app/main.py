import sys
from PySide6.QtWidgets import QApplication
from controllers.main_controller import MainController

# from controllers.main_old_controller import main


def main():
    app = QApplication(sys.argv)
    window = MainController()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
