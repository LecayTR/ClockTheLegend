import sys
import os
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import Qt, QTimer,QDate

class dateWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Clock the Legend")
        self.setGeometry(1400,-5 ,120 ,31)
        self.setWindowIcon(QIcon("kesif.ico"))
        self.setMaximumSize(120 ,31)
        self.setMinimumSize(120, 31)

        # Varsayılan font ve renk ve size
        self.fontStyle = "fonts/DS-DIGIT.TTF"
        self.clockColor = "darkgreen"

        self.initUI()


    def resource_path(self, relative_path):
        try:
            base_path = sys._MEIPASS  # PyInstaller exe içi
        except Exception:
            base_path = os.path.abspath(".")  # normal python

        return os.path.join(base_path, relative_path)
    

    def initUI(self):
        fontID = QFontDatabase.addApplicationFont(self.resource_path(self.fontStyle))
        myFamily = QFontDatabase.applicationFontFamilies(fontID)[0]
        myFont = QFont(myFamily, 28)

        self.label1 = QLabel(self)
        self.label1.setGeometry(0, 0, 1980, 1080)
        self.label1.setStyleSheet("background:black")

        self.label = QLabel(self)
        self.label.setGeometry(0, 0, 130, 31)
        self.label.setFont(myFont)
        self.label.setStyleSheet(f"font-size:28px; color:{self.clockColor}; background:black")
        self.label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.showDate)
        self.timer.start(1000)

    def showDate(self):
        current_date = QDate.currentDate()
        date_text = current_date.toString("dd:MM:yy")
        self.label.setText(date_text)

    # Eklenen metodlar
    def setDateStyle(self, fontPath, size):
        """Radio button ile font değiştirme"""
        self.fontStyle = fontPath
        fontID = QFontDatabase.addApplicationFont(self.resource_path(self.fontStyle))
        myFamily = QFontDatabase.applicationFontFamilies(fontID)[0]
        myFont = QFont(myFamily, size)
        self.label.setFont(myFont)

    def setDateColor(self, colorName, size, letterSpacin):
        """Radio button ile renk değiştirme"""
        self.label.setStyleSheet(f"font-size:{size}px;color:{colorName};background:black; letter-spacing:{letterSpacin}px")
    