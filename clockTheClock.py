from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import Qt, QTimer, QTime

class clockWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Clock the Legend")
        self.setGeometry(1200, -45, 200, 114)
        self.setWindowIcon(QIcon("kesif.png"))

        # Varsayılan font ve renk ve size
        self.fontStyle = "DS-DIGIT.TTF"
        self.clockColor = "darkgreen"

        self.initUI()

    def initUI(self):
        fontID = QFontDatabase.addApplicationFont(self.fontStyle)
        myFamily = QFontDatabase.applicationFontFamilies(fontID)[0]
        myFont = QFont(myFamily, 54)

        self.label1 = QLabel(self)
        self.label1.setGeometry(0, 0, 1980, 1080)
        self.label1.setStyleSheet("background:black")

        self.label = QLabel(self)
        self.label.setGeometry(0, 0, 205, 114)
        self.label.setFont(myFont)
        self.label.setStyleSheet(f"font-size:56px; color:{self.clockColor}; font-weight:bold; background:black")
        self.label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.showTime)
        self.timer.start(1000)

        self.exit = QPushButton(self)
        self.exit.resize(200, 17)
        self.exit.move(0, 45)
        self.exit.setStyleSheet("background:rgb(0,57,0)")
        self.exit.setText("X")

    def showTime(self):
        current_time = QTime.currentTime()
        time_text = current_time.toString("hh:mm:ss")
        self.label.setText(time_text)

    # 🔑 Eklenen metodlar
    def setFontStyle(self, fontPath, size):
        """Radio button ile font değiştirme"""
        self.fontStyle = fontPath
        fontID = QFontDatabase.addApplicationFont(self.fontStyle)
        myFamily = QFontDatabase.applicationFontFamilies(fontID)[0]
        myFont = QFont(myFamily, size)
        self.label.setFont(myFont)
        self.label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom)

    def setClockColor(self, colorName, size, letterSpacing):
        """Radio button ile renk değiştirme"""
        self.clockColor = colorName
        self.label.setStyleSheet(f"font-size:{size}px;color:{self.clockColor}; font-weight:bold; background:black; letter-spacing:{letterSpacing}px")
        self.label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom)
    
    # def setFontLetterSpacing(self, fontSpacing):
    #     """Genişlik ayarı"""
    #     self.label.setStyleSheet(f"letter-spacing:{fontSpacing}px;")
    
    # def setFont_StyleSizeSpacing
