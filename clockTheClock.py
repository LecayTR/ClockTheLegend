import sys
import os
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import QTimer, QTime

class clockWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Clock the Legend")
        self.setGeometry(1200, -60, 200, 114)
        self.setWindowIcon(QIcon("kesif.ico"))
        self.setMaximumSize(200, 114)
        self.setMinimumSize(200, 114)

        # Varsayılan font ve renk ve size
        self.fontStyle = "fonts/DS-DIGIT.TTF"
        self.clockColor = "darkgreen"

        self.initUI()

    def initUI(self):
        fontID = QFontDatabase.addApplicationFont(self.resource_path(self.fontStyle))
        myFamily = QFontDatabase.applicationFontFamilies(fontID)[0]
        myFont = QFont(myFamily, 34)

        self.label1 = QLabel(self)
        self.label1.setGeometry(0, 0, 1980, 1080)
        self.label1.setStyleSheet("background:black")
        # self.label1.setAlignment(Qt.AlignHCenter)

        self.label = QLabel(self)
        self.label.setGeometry(11, 73, 205, 40) #205 114
        self.label.setFont(myFont)
        self.label.setStyleSheet(f"font-size:54px; color:{self.clockColor}; background:black")

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.showTime)
        self.timer.start(1000)

        self.exit = QPushButton(self)
        self.exit.resize(200, 17)
        self.exit.move(0, 60)
        self.exit.setStyleSheet("background:darkgreen")
        self.exit.setText("X")

        self.reset = QPushButton(self)
        self.reset.setGeometry(45 ,10 , 110, 40)
        self.reset.setStyleSheet("background:darkblue")
        self.reset.setText("Reset")

    def showTime(self):
        current_time = QTime.currentTime()
        time_text = current_time.toString("hh:mm:ss")
        self.label.setText(time_text)

    # Eklenen metodlar
    def setFontStyle(self, fontPath, size):
        """Radio button ile font değiştirme"""
        self.fontStyle = fontPath
        fontID = QFontDatabase.addApplicationFont(self.resource_path(self.fontStyle))
        myFamily = QFontDatabase.applicationFontFamilies(fontID)[0]
        myFont = QFont(myFamily, size)
        self.label.setFont(myFont)

    def setClockColor(self, colorName, size, letterSpacin):
        """Radio button ile renk değiştirme"""
        self.clockColor = colorName
        self.label.setStyleSheet(f"font-size:{size}px;color:{self.clockColor};background:black; letter-spacing:{letterSpacin}px")
    
    def resource_path(self, relative_path):
        try:
            base_path = sys._MEIPASS  # PyInstaller exe içi
        except Exception:
            base_path = os.path.abspath(".")  # normal python

        return os.path.join(base_path, relative_path)