import sys
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import Qt
from clockTheClock import clockWindow   # Saat penceresi sınıfı
from dateTheDate import dateWindow

class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Clock the Legend")
        self.setGeometry(200, 200, 728, 420)
        self.setMaximumSize(728, 16777215)
        self.setStyleSheet("background:rgb(50, 50, 50); font-size:20px;")
        self.setWindowIcon(QIcon("kesif.png"))
        self.UI()

        #variables
        #-clock-
        self.currentSize = 54
        self.letterSpacing = "0"
        #-date-
        self.dateSize = 28
        self.dateLetterSpacing = "0"
        #-common-
        self.currentFontStyle = "DS-DIGIT.TTF"
        self.currentColor = "darkgreen"

    def UI(self): 
        # --- Fontlar ---
        fontID=QFontDatabase.addApplicationFont("DS-DIGIT.TTF")  
        myFamily=QFontDatabase.applicationFontFamilies(fontID)[0]
        digitalFont=QFont(myFamily,54)
        
        fontID2=QFontDatabase.addApplicationFont("OldNewspaperTypes.ttf")  
        myFamily2=QFontDatabase.applicationFontFamilies(fontID2)[0]
        arcadeFont=QFont(myFamily2,48)

        fontID3=QFontDatabase.addApplicationFont("bigmacca.ttf")  
        myFamily3=QFontDatabase.applicationFontFamilies(fontID3)[0]
        bigmaccaFont=QFont(myFamily3,31)

        fontID4=QFontDatabase.addApplicationFont("good timing bd.otf")  
        myFamily4=QFontDatabase.applicationFontFamilies(fontID4)[0]
        good_timingFont=QFont(myFamily4,20)
        
        # --- Central widget ---
        self.centralwidget = QWidget(self)
        self.setCentralWidget(self.centralwidget)

        # --- Push buttons ---
        self.timePush = QPushButton("TIME", self.centralwidget)
        self.timePush.move(70, 300)
        self.timePush.resize(111, 41)
        self.timePush.setStyleSheet("color:white;")
        self.timePush.clicked.connect(self.clockChanger)

        self.datePush = QPushButton("DATE", self.centralwidget)
        self.datePush.move(225, 300)
        self.datePush.resize(111, 41)
        self.datePush.setStyleSheet("color:white;")
        self.datePush.clicked.connect(self.dateChanger)

        # --- Clock frame ---
        self.clockFrame = QFrame(self.centralwidget)
        self.clockFrame.move(40, 120)
        self.clockFrame.resize(211, 81)
        self.clockFrame.setStyleSheet("background-color:black; border-radius:8px;")

        # --- Clock label ---
        self.clockLabel = QLabel("12:34:56", self.clockFrame)
        self.clockLabel.move(0, 20)
        self.clockLabel.resize(211, 61)
        self.clockLabel.setStyleSheet("font-size:53px; color:darkgreen;")
        self.clockLabel.setAlignment(Qt.AlignCenter)

        # --- Close button ---
        self.closeButton = QPushButton("X", self.clockFrame)
        self.closeButton.move(0, 0)
        self.closeButton.resize(211, 21)
        self.closeButton.setStyleSheet("background-color:rgb(0,57,0); border-radius:8px; color:black;")

        # --- Date label ---
        self.dateLabel = QLabel("31.12.26", self.centralwidget)
        self.dateLabel.move(250, 140)
        self.dateLabel.resize(100, 26)
        self.dateLabel.setStyleSheet("font-size:26px; color:darkgreen; border-radius:0px 8px 8px 0px; background-color:black;")
        self.dateLabel.setAlignment(Qt.AlignCenter)

        # --- Title label ---
        self.clockTheLegendLabel = QLabel("Clock the Legend", self.centralwidget)
        self.clockTheLegendLabel.move(55,28)
        self.clockTheLegendLabel.resize(295, 51)
        self.clockTheLegendLabel.setStyleSheet("font-size:35px; color:lightgreen;")
        self.clockTheLegendLabel.setAlignment(Qt.AlignCenter)

        effect = QGraphicsDropShadowEffect()
        effect.setBlurRadius(20)
        effect.setColor(QColor("black"))
        effect.setOffset(0,0)
        self.clockTheLegendLabel.setGraphicsEffect(effect)
        
        # --- Kahverengi Arka Plan Frame ---
        self.radioFrame = QFrame(self.centralwidget)
        self.radioFrame.move(380, 90)
        self.radioFrame.resize(342, 250)
        self.radioFrame.setStyleSheet("background-color:rgb(101, 67, 33); border-radius:8px;")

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
        self.radioGreen.toggled.connect(self.colorChangerGreen)

        self.radioLight = QRadioButton("Light Green", self.radioFrame)
        self.radioLight.move(20, 90)
        self.radioLight.setStyleSheet("font-size:20px; color:lightgreen;")
        self.radioLight.toggled.connect(self.colorChangerLightGreen)

        self.radioDark = QRadioButton("Dark Green", self.radioFrame)
        self.radioDark.move(20, 140)
        self.radioDark.setStyleSheet("font-size:20px; color:darkgreen;")
        self.radioDark.toggled.connect(self.colorChangerDarkGreen)
        # self.radioDark.setChecked(True)

        self.radioForest = QRadioButton("Forest Green", self.radioFrame)
        self.radioForest.move(20, 190)
        self.radioForest.setStyleSheet("font-size:20px; color:forestgreen;")
        self.radioForest.toggled.connect(self.colorChangerForestGreen)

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
        self.radioTiming.toggled.connect(self.styleChangerGoodTiming)

        self.radioDigital = QRadioButton("Digital", self.radioFrame)
        self.radioDigital.move(160, 88)
        self.radioDigital.setStyleSheet("font-size:33px; color:black;")
        self.radioDigital.setFont(digitalFont)
        self.radioDigital.toggled.connect(self.styleChangerDigital)
        # self.radioDigital.setChecked(True)

        self.radioArcade = QRadioButton("Old Newspaper", self.radioFrame)
        self.radioArcade.move(160, 143)
        self.radioArcade.setStyleSheet("font-size:24px; color:black; letter-spacing:-2px")
        self.radioArcade.setFont(arcadeFont)
        self.radioArcade.toggled.connect(self.styleChangerOldNewspaper)

        self.radioBigmacca = QRadioButton("Bigmacca", self.radioFrame)
        self.radioBigmacca.move(160, 195)
        self.radioBigmacca.setStyleSheet("font-size:24px; color:black;")
        self.radioBigmacca.setFont(bigmaccaFont)
        self.radioBigmacca.toggled.connect(self.styleChangerBigmacca)

                # STYLE grubu
        self.styleGroup = QButtonGroup(self)
        self.styleGroup.addButton(self.radioTiming)
        self.styleGroup.addButton(self.radioDigital)
        self.styleGroup.addButton(self.radioArcade)
        self.styleGroup.addButton(self.radioBigmacca)

        # Clock penceresi
        self.clockWin = clockWindow()
        self.dateWin = dateWindow()



    #--Style Changers
    def styleChangerGoodTiming(self):
        self.currentFontStyle = "good timing bd.otf"
        #clock
        self.clockWin.setFontStyle(self.currentFontStyle ,38)
        self.currentSize = 42
        self.letterSpacing = "-0.5"
        self.clockWin.label.setStyleSheet(f"font-size:{self.currentSize}px;color:{self.currentColor}; font-weight:bold; background:black; letter-spacing:{self.letterSpacing}px")
        self.clockWin.setGeometry(1200, -45, 200, 114)
        self.clockWin.exit.move(0, 45)

        #date
        size = 24
        self.dateWin.setDateStyle(self.currentFontStyle, size)
        self.dateSize = size
        self.dateLetterSpacing = "0"
        self.dateWin.label.setStyleSheet(f"font-size:{self.dateSize}px;color:{self.currentColor}; font-weight:bold; background:black; letter-spacing:{self.dateLetterSpacing}px")


    def styleChangerDigital(self):
        self.currentFontStyle = "DS-DIGIT.TTF"
        #clock
        self.clockWin.setFontStyle(self.currentFontStyle ,54)
        self.currentSize = 54
        self.letterSpacing = "0"
        self.clockWin.label.setStyleSheet(f"font-size:{self.currentSize}px;color:{self.currentColor}; font-weight:bold; background:black; letter-spacing:{self.letterSpacing}px")
        self.clockWin.setGeometry(1200, -45, 200, 114)
        self.clockWin.exit.move(0, 45)

        #date
        size = 28
        self.dateWin.setDateStyle(self.currentFontStyle, size)
        self.dateSize = size
        self.dateLetterSpacing = "1"
        self.dateWin.label.setStyleSheet(f"font-size:{self.dateSize}px;color:{self.currentColor}; font-weight:bold; background:black; letter-spacing:{self.dateLetterSpacing}px")

    def styleChangerOldNewspaper(self):
        self.currentFontStyle = "OldNewspaperTypes.ttf"
        #clock
        self.clockWin.setFontStyle(self.currentFontStyle,48)
        self.currentSize = 48
        self.letterSpacing = "-1"
        self.clockWin.label.setStyleSheet(f"font-size:{self.currentSize}px;color:{self.currentColor}; font-weight:bold; background:black; letter-spacing:{self.letterSpacing}px")
        self.clockWin.setGeometry(1200, -48, 200, 114)
        self.clockWin.exit.move(0, 48)

        #date
        size = 24
        self.dateWin.setDateStyle(self.currentFontStyle, size)
        self.dateSize = size
        self.dateLetterSpacing = "-1"
        self.dateWin.label.setStyleSheet(f"font-size:{self.dateSize}px;color:{self.currentColor}; font-weight:bold; background:black; letter-spacing:{self.dateLetterSpacing}px")

    def styleChangerBigmacca(self):
        self.currentFontStyle = "bigmacca.ttf"
        #clock
        self.clockWin.setFontStyle(self.currentFontStyle, 38)
        self.currentSize = 38
        self.letterSpacing = "-1"
        self.clockWin.label.setStyleSheet(f"font-size:{self.currentSize}px;color:{self.currentColor}; font-weight:bold; background:black; letter-spacing:{self.letterSpacing}px")
        self.clockWin.setGeometry(1200, -55, 200, 114)
        self.clockWin.exit.move(0, 55)

        #date
        size = 24
        self.dateWin.setDateStyle(self.currentFontStyle, size)
        self.dateWin.label.setGeometry(-5, 0, 130, 31)
        self.dateSize = size
        self.dateLetterSpacing = "-3"
        self.dateWin.label.setStyleSheet(f"font-size:{self.dateSize}px;color:{self.currentColor}; font-weight:bold; background:black; letter-spacing:{self.dateLetterSpacing}px")




    #--COLOR CHANGERS--
    def colorChangerGreen(self):
        self.currentColor = "green"

        self.clockWin.setClockColor(self.currentColor,self.currentSize,self.letterSpacing)
        self.dateWin.setDateColor(self.currentColor,self.dateSize,self.dateLetterSpacing)

    def colorChangerLightGreen(self):
        self.currentColor = "lightgreen"

        self.clockWin.setClockColor(self.currentColor,self.currentSize,self.letterSpacing)
        self.dateWin.setDateColor(self.currentColor,self.dateSize,self.dateLetterSpacing)

    def colorChangerDarkGreen(self):
        self.currentColor = "darkgreen"

        self.clockWin.setClockColor(self.currentColor,self.currentSize,self.letterSpacing)
        self.dateWin.setDateColor(self.currentColor,self.dateSize,self.dateLetterSpacing)
       
    def colorChangerForestGreen(self):
        self.currentColor = "forestgreen"
        
        self.clockWin.setClockColor(self.currentColor,self.currentSize,self.letterSpacing)
        self.dateWin.setDateColor(self.currentColor,self.dateSize,self.dateLetterSpacing)


    def clockChanger(self):
        if self.currentColor == "bigmacca.ttf":
            self.clockWin.setGeometry(1200, -55, 200, 114)
        elif self.currentColor == "good timing bd.otf":
            self.clockWin.setGeometry(1200, -45, 200, 114)
        elif self.currentColor =="OldNewspaperTypes.ttf":
            self.clockWin.setGeometry(1200, -45, 200, 114)
        elif self.currentColor =="DS-DIGIT.TTF":
            self.clockWin.setGeometry(1200, -45, 200, 114)

        if not self.clockWin.isVisible():
            self.clockWin.show()
        else:
            self.clockWin.hide()

    def dateChanger(self):
        self.dateWin.setGeometry(1400,-5 ,120 ,31)
        if not self.dateWin.isVisible():
            self.dateWin.show()
        else:
            self.dateWin.hide()
    

def main():
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
