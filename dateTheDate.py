import sys
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import Qt,QTimer,QTime

class dateWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle
        self.setWindowTitle("Clock the Legend")
        self.setGeometry(1200,-45,200,114)
        self.setWindowIcon(QIcon("kesif.png"))
        self.initUI()

    def initUI(self):

        # fontID=QFontDatabase.addApplicationFont(f"{needValue}")
        # myFamily=QFontDatabase.applicationFontFamilies(fontID)[0]
        # myFont=QFont(myFamily,56)

        self.label1=QLabel(self)
        self.label1.setGeometry(0,0,1980,1080)
        self.label1.setStyleSheet("background:black")

        self.label=QLabel(self)
        self.label.setGeometry(0,0,200,114)
        # self.label.setFont(myFont)
        self.label.setStyleSheet("font-size:56px;color:darkgreen;font-weight:bold;background:black")
        self.label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom)

        self.timer=QTimer(self)
        self.timer.timeout.connect(self.showTime)    #belli bir sürede tekrar tarih alır
        self.timer.start(1000)

        
    def showTime(self):
        current_time=QTime.currentTime()
        time_text=current_time.toString("hh:mm:ss")
        self.label.setText(time_text)


def main():
    app=QApplication(sys.argv)
    sys.exit(app.exec_())