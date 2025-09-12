# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_windows.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QMainWindow,
    QMenu, QMenuBar, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.actionExit = QAction(MainWindow)
        self.actionExit.setObjectName(u"actionExit")
        self.actionStart = QAction(MainWindow)
        self.actionStart.setObjectName(u"actionStart")
        self.actionCamera_0 = QAction(MainWindow)
        self.actionCamera_0.setObjectName(u"actionCamera_0")
        self.actionCamera_4 = QAction(MainWindow)
        self.actionCamera_4.setObjectName(u"actionCamera_4")
        self.actionCamera_2 = QAction(MainWindow)
        self.actionCamera_2.setObjectName(u"actionCamera_2")
        self.actionCamera_3 = QAction(MainWindow)
        self.actionCamera_3.setObjectName(u"actionCamera_3")
        self.actionCamera_5 = QAction(MainWindow)
        self.actionCamera_5.setObjectName(u"actionCamera_5")
        self.actionsize_9x9 = QAction(MainWindow)
        self.actionsize_9x9.setObjectName(u"actionsize_9x9")
        self.actionsize_11x11 = QAction(MainWindow)
        self.actionsize_11x11.setObjectName(u"actionsize_11x11")
        self.actionsize_13x13 = QAction(MainWindow)
        self.actionsize_13x13.setObjectName(u"actionsize_13x13")
        self.actionsize_19x19 = QAction(MainWindow)
        self.actionsize_19x19.setObjectName(u"actionsize_19x19")
        self.actionBlack_Stone = QAction(MainWindow)
        self.actionBlack_Stone.setObjectName(u"actionBlack_Stone")
        self.actionWhite_Stone = QAction(MainWindow)
        self.actionWhite_Stone.setObjectName(u"actionWhite_Stone")
        self.actionReset = QAction(MainWindow)
        self.actionReset.setObjectName(u"actionReset")
        self.actionStart_2 = QAction(MainWindow)
        self.actionStart_2.setObjectName(u"actionStart_2")
        self.actionStart_timer = QAction(MainWindow)
        self.actionStart_timer.setObjectName(u"actionStart_timer")
        self.actionReset_Timer = QAction(MainWindow)
        self.actionReset_Timer.setObjectName(u"actionReset_Timer")
        self.actionCreate_Marker = QAction(MainWindow)
        self.actionCreate_Marker.setObjectName(u"actionCreate_Marker")
        self.actionStop = QAction(MainWindow)
        self.actionStop.setObjectName(u"actionStop")
        self.actionDownload_Marker_PDF = QAction(MainWindow)
        self.actionDownload_Marker_PDF.setObjectName(u"actionDownload_Marker_PDF")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.headerLayout = QHBoxLayout()
        self.headerLayout.setObjectName(u"headerLayout")
        self.blackLayout = QVBoxLayout()
        self.blackLayout.setObjectName(u"blackLayout")
        self.blackLabelTitle = QLabel(self.centralwidget)
        self.blackLabelTitle.setObjectName(u"blackLabelTitle")
        self.blackLabelTitle.setStyleSheet(u"font-weight: bold; font-size: 16pt;")
        self.blackLabelTitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.blackLayout.addWidget(self.blackLabelTitle)

        self.blackScore = QLabel(self.centralwidget)
        self.blackScore.setObjectName(u"blackScore")
        self.blackScore.setStyleSheet(u"font-size: 28pt; color: white; border: 2px solid gray; padding: 5px;")
        self.blackScore.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.blackLayout.addWidget(self.blackScore)


        self.headerLayout.addLayout(self.blackLayout)

        self.vsLayout = QVBoxLayout()
        self.vsLayout.setObjectName(u"vsLayout")
        self.vsLabel = QLabel(self.centralwidget)
        self.vsLabel.setObjectName(u"vsLabel")
        self.vsLabel.setStyleSheet(u"font-size: 20pt; font-weight: bold; color: darkred;")
        self.vsLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vsLayout.addWidget(self.vsLabel)

        self.timeDisplay = QLabel(self.centralwidget)
        self.timeDisplay.setObjectName(u"timeDisplay")
        self.timeDisplay.setStyleSheet(u"font-size: 18pt; color: white; border: 1px solid gray; padding: 3px;")
        self.timeDisplay.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vsLayout.addWidget(self.timeDisplay)


        self.headerLayout.addLayout(self.vsLayout)

        self.whiteLayout = QVBoxLayout()
        self.whiteLayout.setObjectName(u"whiteLayout")
        self.whiteLabelTitle = QLabel(self.centralwidget)
        self.whiteLabelTitle.setObjectName(u"whiteLabelTitle")
        self.whiteLabelTitle.setStyleSheet(u"font-weight: bold; font-size: 16pt;")
        self.whiteLabelTitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.whiteLayout.addWidget(self.whiteLabelTitle)

        self.whiteScore = QLabel(self.centralwidget)
        self.whiteScore.setObjectName(u"whiteScore")
        self.whiteScore.setStyleSheet(u"font-size: 28pt; color: white; border: 2px solid gray; padding: 5px;")
        self.whiteScore.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.whiteLayout.addWidget(self.whiteScore)


        self.headerLayout.addLayout(self.whiteLayout)


        self.verticalLayout.addLayout(self.headerLayout)

        self.cameraView = QLabel(self.centralwidget)
        self.cameraView.setObjectName(u"cameraView")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.cameraView.sizePolicy().hasHeightForWidth())
        self.cameraView.setSizePolicy(sizePolicy)
        self.cameraView.setStyleSheet(u"background-color: black; color: white;")
        self.cameraView.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.cameraView)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 33))
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        self.menuNew = QMenu(self.menuFile)
        self.menuNew.setObjectName(u"menuNew")
        self.menuSetting = QMenu(self.menubar)
        self.menuSetting.setObjectName(u"menuSetting")
        self.menuCamera = QMenu(self.menuSetting)
        self.menuCamera.setObjectName(u"menuCamera")
        self.menuBoard_Size = QMenu(self.menuSetting)
        self.menuBoard_Size.setObjectName(u"menuBoard_Size")
        self.menuScores = QMenu(self.menuSetting)
        self.menuScores.setObjectName(u"menuScores")
        self.menuTimer_2 = QMenu(self.menuSetting)
        self.menuTimer_2.setObjectName(u"menuTimer_2")
        MainWindow.setMenuBar(self.menubar)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menubar.addAction(self.menuSetting.menuAction())
        self.menuFile.addAction(self.menuNew.menuAction())
        self.menuFile.addAction(self.actionStart)
        self.menuFile.addAction(self.actionStop)
        self.menuFile.addAction(self.actionExit)
        self.menuNew.addAction(self.actionCreate_Marker)
        self.menuNew.addAction(self.actionDownload_Marker_PDF)
        self.menuSetting.addAction(self.menuCamera.menuAction())
        self.menuSetting.addAction(self.menuBoard_Size.menuAction())
        self.menuSetting.addAction(self.menuScores.menuAction())
        self.menuSetting.addAction(self.menuTimer_2.menuAction())
        self.menuCamera.addAction(self.actionCamera_0)
        self.menuCamera.addAction(self.actionCamera_4)
        self.menuCamera.addAction(self.actionCamera_2)
        self.menuCamera.addAction(self.actionCamera_3)
        self.menuCamera.addAction(self.actionCamera_5)
        self.menuBoard_Size.addAction(self.actionsize_9x9)
        self.menuBoard_Size.addAction(self.actionsize_11x11)
        self.menuBoard_Size.addAction(self.actionsize_13x13)
        self.menuBoard_Size.addAction(self.actionsize_19x19)
        self.menuScores.addAction(self.actionBlack_Stone)
        self.menuScores.addAction(self.actionWhite_Stone)
        self.menuTimer_2.addAction(self.actionStart_timer)
        self.menuTimer_2.addAction(self.actionReset_Timer)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Go Score App", None))
        self.actionExit.setText(QCoreApplication.translate("MainWindow", u"Exit", None))
        self.actionStart.setText(QCoreApplication.translate("MainWindow", u"Start Game", None))
        self.actionCamera_0.setText(QCoreApplication.translate("MainWindow", u"Camera 0", None))
        self.actionCamera_4.setText(QCoreApplication.translate("MainWindow", u"Camera 1", None))
        self.actionCamera_2.setText(QCoreApplication.translate("MainWindow", u"Camera 2", None))
        self.actionCamera_3.setText(QCoreApplication.translate("MainWindow", u"Camera 3", None))
        self.actionCamera_5.setText(QCoreApplication.translate("MainWindow", u"Camera 4", None))
        self.actionsize_9x9.setText(QCoreApplication.translate("MainWindow", u"size 9x9", None))
        self.actionsize_11x11.setText(QCoreApplication.translate("MainWindow", u"size 11x11", None))
        self.actionsize_13x13.setText(QCoreApplication.translate("MainWindow", u"size 13x13", None))
        self.actionsize_19x19.setText(QCoreApplication.translate("MainWindow", u"size 19x19", None))
        self.actionBlack_Stone.setText(QCoreApplication.translate("MainWindow", u"Black Stone", None))
        self.actionWhite_Stone.setText(QCoreApplication.translate("MainWindow", u"White Stone", None))
        self.actionReset.setText(QCoreApplication.translate("MainWindow", u"Reset", None))
        self.actionStart_2.setText(QCoreApplication.translate("MainWindow", u"Start", None))
        self.actionStart_timer.setText(QCoreApplication.translate("MainWindow", u"Start Timer", None))
        self.actionReset_Timer.setText(QCoreApplication.translate("MainWindow", u"Reset Timer", None))
        self.actionCreate_Marker.setText(QCoreApplication.translate("MainWindow", u"Create Marker", None))
        self.actionStop.setText(QCoreApplication.translate("MainWindow", u"Stop Game", None))
        self.actionDownload_Marker_PDF.setText(QCoreApplication.translate("MainWindow", u"Download Marker(PDF)", None))
        self.blackLabelTitle.setText(QCoreApplication.translate("MainWindow", u"Black Stone", None))
        self.blackScore.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.vsLabel.setText(QCoreApplication.translate("MainWindow", u"\u2694 VS \u2694", None))
        self.timeDisplay.setText(QCoreApplication.translate("MainWindow", u"00:00", None))
        self.whiteLabelTitle.setText(QCoreApplication.translate("MainWindow", u"White Stone", None))
        self.whiteScore.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.cameraView.setText(QCoreApplication.translate("MainWindow", u"Camera Stream", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
        self.menuNew.setTitle(QCoreApplication.translate("MainWindow", u"New", None))
        self.menuSetting.setTitle(QCoreApplication.translate("MainWindow", u"Setting", None))
        self.menuCamera.setTitle(QCoreApplication.translate("MainWindow", u"Camera", None))
        self.menuBoard_Size.setTitle(QCoreApplication.translate("MainWindow", u"Board Size", None))
        self.menuScores.setTitle(QCoreApplication.translate("MainWindow", u"Scores", None))
        self.menuTimer_2.setTitle(QCoreApplication.translate("MainWindow", u"Timer", None))
    # retranslateUi

