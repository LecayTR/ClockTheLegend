from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import Qt, QTimer,QDate

class dateWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Clock the Legend")
        self.setGeometry(1400,-5 ,90 ,31)
        self.setWindowIcon(QIcon("kesif.png"))

        # Varsayılan font ve renk ve size
        self.fontStyle = "DS-DIGIT.TTF"
        self.clockColor = "darkgreen"

        self.initUI()

    def initUI(self):
        fontID = QFontDatabase.addApplicationFont(self.fontStyle)
        myFamily = QFontDatabase.applicationFontFamilies(fontID)[0]
        myFont = QFont(myFamily, 28)

        self.label1 = QLabel(self)
        self.label1.setGeometry(0, 0, 1980, 1080)
        self.label1.setStyleSheet("background:black")

        self.label = QLabel(self)
        self.label.setGeometry(0, 0, 130, 31)
        self.label.setFont(myFont)
        self.label.setStyleSheet(f"font-size:28px; color:{self.clockColor}; font-weight:bold; background:black")
        self.label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.showDate)
        self.timer.start(1000)

    def showDate(self):
        current_date = QDate.currentDate()
        date_text = current_date.toString("dd:MM:yy")
        self.label.setText(date_text)

    # 🔑 Eklenen metodlar
    def setDateStyle(self, fontPath, size):
        """Radio button ile font değiştirme"""
        self.fontStyle = fontPath
        fontID = QFontDatabase.addApplicationFont(self.fontStyle)
        myFamily = QFontDatabase.applicationFontFamilies(fontID)[0]
        myFont = QFont(myFamily, size)
        self.label.setFont(myFont)

    def setDateColor(self, colorName, size, letterSpacing):
        """Radio button ile renk değiştirme"""
        self.clockColor = colorName
        self.label.setStyleSheet(f"font-size:{size}px;color:{self.clockColor}; font-weight:bold; background:black; letter-spacing:{letterSpacing}px")