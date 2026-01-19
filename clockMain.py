import sys
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import Qt
from clockTheClock import clockWindow
# from dateTheDate import dateWindow

class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Clock the Legend")
        self.setGeometry(200, 200, 728, 420)
        self.setMaximumSize(728, 16777215)
        self.setStyleSheet("background:rgb(100, 100, 100); font-size:20px;")
        self.setWindowIcon(QIcon("kesif.png"))

        fontID=QFontDatabase.addApplicationFont("DS-DIGIT.TTF")  
        myFamily=QFontDatabase.applicationFontFamilies(fontID)[0]
        digitalFont=QFont(myFamily,56)
        
        fontID2=QFontDatabase.addApplicationFont("ARCADE_I.TTF")  
        myFamily2=QFontDatabase.applicationFontFamilies(fontID2)[0]
        arcadeFont=QFont(myFamily2,56)

        fontID3=QFontDatabase.addApplicationFont("bigmacca.ttf")  
        myFamily3=QFontDatabase.applicationFontFamilies(fontID3)[0]
        bigmaccaFont=QFont(myFamily3,56)

        fontID4=QFontDatabase.addApplicationFont("good timing bd.otf")  
        myFamily4=QFontDatabase.applicationFontFamilies(fontID4)[0]
        good_timingFont=QFont(myFamily4,56)
        

        # Central widget
        self.centralwidget = QWidget(self)
        self.setCentralWidget(self.centralwidget)

        # Push buttons
        self.timePush = QPushButton("TIME", self.centralwidget)
        self.timePush.move(70, 300)
        self.timePush.resize(111, 41)
        self.timePush.setStyleSheet("color:white;")
        self.timePush.clicked.connect(self.clockChanger)        #ksdlhasjf

        self.datePush = QPushButton("DATE", self.centralwidget)
        self.datePush.move(225, 300)
        self.datePush.resize(111, 41)
        self.datePush.setStyleSheet("color:white;")
        # self.datePush.clicked.connect(self.dateChanger)          #slkjfbl

        # Clock frame
        self.clockFrame = QFrame(self.centralwidget)
        self.clockFrame.move(40, 120)
        self.clockFrame.resize(211, 81)
        self.clockFrame.setStyleSheet("background-color:black; border-radius:8px;")

        # Clock label
        self.clockLabel = QLabel("00:00:00", self.clockFrame)
        self.clockLabel.move(0, 20)
        self.clockLabel.resize(211, 61)
        self.clockLabel.setStyleSheet("font-size:56px; color:darkgreen;")
        self.clockLabel.setAlignment(Qt.AlignCenter)

        # Close button
        self.closeButton = QPushButton("X", self.clockFrame)
        self.closeButton.move(0, 0)
        self.closeButton.resize(211, 21)
        self.closeButton.setStyleSheet("background-color:rgb(0,57,0); border-radius:8px; color:black;")

        # Date label
        self.dateLabel = QLabel("99.99.99", self.centralwidget)
        self.dateLabel.move(250, 140)
        self.dateLabel.resize(105, 31)
        self.dateLabel.setStyleSheet("font-size:28px; color:darkgreen; border-radius:0px 8px 8px 0px; background-color:black;")
        self.dateLabel.setAlignment(Qt.AlignCenter)

        # Title label
        self.clockTheLegendLabel = QLabel("Clock the Legend", self.centralwidget)
        self.clockTheLegendLabel.move(70, 10)
        self.clockTheLegendLabel.resize(301, 51)
        self.clockTheLegendLabel.setStyleSheet("font-size:35px; color:lightgreen;")

        effect = QGraphicsDropShadowEffect()
        effect.setBlurRadius(20)              # bulanıklık yok
        effect.setColor(QColor("black"))     # kenar rengi
        effect.setOffset(0,0)               # gölgeyi tam üstüne koy
        self.clockTheLegendLabel.setGraphicsEffect(effect)
        

        # --- Kahverengi Arka Plan Frame ---
        self.radioFrame = QFrame(self.centralwidget)
        self.radioFrame.move(380, 90)
        self.radioFrame.resize(342, 250)
        self.radioFrame.setStyleSheet("background-color:rgb(101, 67, 33); border-radius:8px;")  # koyu kahverengi

        self.elPsyCongroo = QLabel("El Psy Congroo",self.centralwidget)
        self.elPsyCongroo.move(580,970)
        self.elPsyCongroo.resize(150,25)
        self.elPsyCongroo.setStyleSheet("color:rgb(0,50,0)")

        # --- COLOR Radio Buttons ---
        self.colorLabel = QLabel("COLOR", self.radioFrame)
        self.colorLabel.move(60, 8)
        self.colorLabel.setStyleSheet("font-size:20px; color:rgb(210,210,210);")

        self.radioGreen = QRadioButton("Green", self.radioFrame)
        self.radioGreen.move(20, 40)
        self.radioGreen.setStyleSheet("font-size:20px; color:green;")

        self.radioLight = QRadioButton("Light Green", self.radioFrame)
        self.radioLight.move(20, 90)
        self.radioLight.setStyleSheet("font-size:20px; color:lightgreen;")

        self.radioDark = QRadioButton("Dark Green", self.radioFrame)
        self.radioDark.move(20, 140)
        self.radioDark.setStyleSheet("font-size:20px; color:darkgreen;")

        self.radioForest = QRadioButton("Forest Green", self.radioFrame)
        self.radioForest.move(20, 190)
        self.radioForest.setStyleSheet("font-size:20px; color:forestgreen;")

        # COLOR grubu
        self.colorGroup = QButtonGroup(self)
        self.colorGroup.addButton(self.radioGreen)
        self.colorGroup.addButton(self.radioLight)
        self.colorGroup.addButton(self.radioDark)
        self.colorGroup.addButton(self.radioForest)

        # --- STYLE Radio Buttons ---
        self.styleLabel = QLabel("STYLE", self.radioFrame)
        self.styleLabel.move(210, 8)
        self.styleLabel.setStyleSheet("font-size:20px; color:rgb(210,210,210);")

        self.radioTiming = QRadioButton("Good Timing", self.radioFrame)
        self.radioTiming.move(160, 40)
        self.radioTiming.setStyleSheet("font-size:24px; color:black;letter-spacing:-1px;")
        self.radioTiming.setFont(good_timingFont)

        self.radioDigital = QRadioButton("Digital", self.radioFrame)
        self.radioDigital.move(160, 88)
        self.radioDigital.setStyleSheet("font-size:33px; color:black;")
        self.radioDigital.setFont(digitalFont)

        self.radioArcade = QRadioButton("Arcade", self.radioFrame)
        self.radioArcade.move(160, 143)
        self.radioArcade.setStyleSheet("font-size:24px; color:black;")
        self.radioArcade.setFont(arcadeFont)

        self.radioBigmacca = QRadioButton("Bigmacca", self.radioFrame)
        self.radioBigmacca.move(160, 195)
        self.radioBigmacca.setStyleSheet("font-size:24px; color:black;")
        self.radioBigmacca.setFont(bigmaccaFont)

        # STYLE grubu
        self.styleGroup = QButtonGroup(self)
        self.styleGroup.addButton(self.radioTiming)
        self.styleGroup.addButton(self.radioDigital)
        self.styleGroup.addButton(self.radioArcade)
        self.styleGroup.addButton(self.radioBigmacca)

        self.clockWin = clockWindow()
        # self.dateWin = dateWindow()

    def clockChanger(self):
        if not self.clockWin.isVisible():
            self.clockWin.show()
        else:
            self.clockWin.hide()

    # def dateChanger(self):
    #     if not self.dateWin.isVisible():
    #         self.dateWin.show()
    #     else:
    #         self.dateWin.hide()
    
def main():
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()


