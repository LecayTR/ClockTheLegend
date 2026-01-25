import sys
import os
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import Qt
from clockTheClock import clockWindow   # Saat penceresi sınıfı
from dateTheDate import dateWindow

class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Clock the Legend")
        self.setGeometry(200, 200, 728, 390)
        self.setMaximumSize(728, 16777215)
        self.setMinimumSize(365,390)
        self.setStyleSheet("background:rgb(50, 50, 50); font-size:20px;")
        self.setWindowIcon(QIcon(self.resource_path("kesif.ico")))

        #variables
        #-clock-
        self.currentSize = 54
        self.letterSpacing = 0
        #-date-
        self.dateSize = 28
        self.dateLetterSpacing = 0
        #-labels-
        self.clockLabelSize = 56
        self.dateLabelSize = 28
        self.clockLabelLetterSpacing = 0
        self.dateLabelLetterSpacing = 0
        self.paddingTop = 0
        self.paddingBottom = 0
        #-common-
        self.currentFontStyle = "fonts/DS-DIGIT.TTF"
        self.currentColor = "darkgreen"

        self.UI()

        self.radioDigital.setChecked(True)
        self.radioDark.setChecked(True)

    def resource_path(self, relative_path):
        try:
            base_path = sys._MEIPASS  # PyInstaller exe içi
        except Exception:
            base_path = os.path.abspath(".")  # normal python

        return os.path.join(base_path, relative_path)

    def UI(self): 
        # --- Fontlar ---
        fontID=QFontDatabase.addApplicationFont(self.resource_path("fonts/DS-DIGIT.TTF"))
        myFamily=QFontDatabase.applicationFontFamilies(fontID)[0]
        digitalFont=QFont(myFamily,54)
        
        fontID2=QFontDatabase.addApplicationFont(self.resource_path("fonts/OldNewspaperTypes.ttf"))
        myFamily2=QFontDatabase.applicationFontFamilies(fontID2)[0]
        arcadeFont=QFont(myFamily2,48)

        fontID3=QFontDatabase.addApplicationFont(self.resource_path("fonts/bigmacca.ttf"))
        myFamily3=QFontDatabase.applicationFontFamilies(fontID3)[0]
        bigmaccaFont=QFont(myFamily3,31)

        fontID4=QFontDatabase.addApplicationFont(self.resource_path("fonts/good_timing_bd.otf"))
        myFamily4=QFontDatabase.applicationFontFamilies(fontID4)[0]
        good_timingFont=QFont(myFamily4,20)
        
        # --- Central widget ---
        self.centralwidget = QWidget(self)
        self.setCentralWidget(self.centralwidget)

        # --- Push buttons ---
        self.timePush = QPushButton("TIME", self.centralwidget)
        self.timePush.move(70, 300)
        self.timePush.resize(111, 42)
        self.timePush.setStyleSheet("color:white;")
        self.timePush.clicked.connect(self.clockChanger)

        self.datePush = QPushButton("DATE", self.centralwidget)
        self.datePush.move(225, 300)
        self.datePush.resize(111, 42)
        self.datePush.setStyleSheet("color:white;")
        self.datePush.clicked.connect(self.dateChanger)

        self.maxPush = QPushButton("->", self.centralwidget)
        self.maxPush.move(183, 300)
        self.maxPush.resize(39,21)
        self.maxPush.setStyleSheet("color:white;")
        self.maxPush.clicked.connect(self.maxChanger)

        self.minPush = QPushButton("<-", self.centralwidget)
        self.minPush.move(183, 321)
        self.minPush.resize(39,21)
        self.minPush.setStyleSheet("color:white;")
        self.minPush.clicked.connect(self.minChanger)

        # --- Clock frame ---
        self.clockFrame = QFrame(self.centralwidget)
        self.clockFrame.move(40, 120)
        self.clockFrame.resize(211, 81)
        self.clockFrame.setStyleSheet("background-color:black; border-radius:8px;")

        # --- Clock label ---
        self.clockLabel = QLabel("12:34:56", self.clockFrame)
        self.clockLabel.move(0, 20)
        self.clockLabel.resize(211, 61)
        self.clockLabel.setAlignment(Qt.AlignCenter)
        self.clockLabel.setStyleSheet(f"font-size:56px;color:darkgreen; background:black; letter-spacing:0px")
        self.setFontStyle_clockLabel("fonts/DS-DIGIT.TTF" ,54)

        # --- Close button ---
        self.closeButton = QPushButton("X", self.clockFrame)
        self.closeButton.move(0, 0)
        self.closeButton.resize(211, 21)
        self.closeButton.setStyleSheet(
                f"""
                    border-radius: 4px;
                    color: black;
                    background-color: {self.currentColor};
            """)

        # --- Date label ---
        self.dateLabel = QLabel("31.12.26", self.centralwidget)
        self.dateLabel.move(250, 140)
        self.dateLabel.resize(110, 30)
        self.dateLabel.setAlignment(Qt.AlignCenter)
        self.dateLabel.setStyleSheet(f"font-size:28px;color:darkgreen; border-radius:6px; background:black; letter-spacing:0px")
        self.setFontStyle_dateLabel("fonts/DS-DIGIT.TTF" ,28)

        # --- Title label ---
        self.clockTheLegendLabel = QLabel("Clock the Legend", self.centralwidget)
        self.clockTheLegendLabel.move(45,28)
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
        self.radioFrame.setStyleSheet("background-color:rgb(65, 44, 24); border-radius:8px;")   #101 67 33 açık kahverengi  65 49 22 koyu kahverengi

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

        self.clockWin.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint)
        self.dateWin.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint)

        self.clockWin.exit.clicked.connect(self.hider)

        self.clockWin.exit.setStyleSheet(
            f"""
            QPushButton {{
                background-color: black;
                color: black;
            }}
            QPushButton:hover {{
                background-color: {self.currentColor};
            }}
            """)
        
        self.clockWin.reset.clicked.connect(self.resetter)


    def resetter(self):
        self.clockWin.setGeometry(1200, -60, 200, 114)
        if self.dateWin.isVisible():
            self.dateWin.setGeometry(1400,-5 ,120 ,31)


    def exitStyle(self):
        self.clockWin.exit.setStyleSheet(
            f"""
            QPushButton {{
                background-color: black;
                color: black;
            }}
            QPushButton:hover {{
                background-color: {self.currentColor};
            }}
            """
        )

    def closeStyle(self):
        self.closeButton.setStyleSheet(
                f"""
                    border-radius: 4px;
                    color: black;
                    background-color: {self.currentColor};
            """)


    def setFontStyle_clockLabel(self, fontPath, size):
        """Radio button ile font değiştirme"""
        fontID = QFontDatabase.addApplicationFont(self.resource_path(fontPath))
        myFamily = QFontDatabase.applicationFontFamilies(fontID)[0]
        myFont = QFont(myFamily, size)
        self.clockLabel.setFont(myFont)

    def setFontStyle_dateLabel(self, fontPath, size):
        """Radio button ile font değiştirme"""
        fontID = QFontDatabase.addApplicationFont(self.resource_path(fontPath))
        myFamily = QFontDatabase.applicationFontFamilies(fontID)[0]
        myFont = QFont(myFamily, size)
        self.dateLabel.setFont(myFont)


    #--Style Changers--
    def styleChangerGoodTiming(self):
        self.currentFontStyle = "fonts/good_timing_bd.otf"
        #clock
        self.clockWin.setFontStyle(self.currentFontStyle ,38)
        self.currentSize = 38
        self.letterSpacing = -0.5
        self.clockWin.label.setStyleSheet(f"font-size:{self.currentSize}px;color:{self.currentColor}; background:black; letter-spacing:{self.letterSpacing}px")
        self.clockWin.setGeometry(1200, -63, 200, 114)
        self.clockWin.exit.move(0, 63)
        self.clockWin.label.setGeometry(4, 77, 205, 40)

        #date
        size = 24
        self.dateWin.setDateStyle(self.currentFontStyle, size)
        self.dateSize = size
        self.dateLetterSpacing = 0
        self.dateWin.label.setStyleSheet(f"font-size:{self.dateSize}px;color:{self.currentColor}; background:black; letter-spacing:{self.dateLetterSpacing}px")

        #Labels
        self.clockLabelSize = 42
        self.dateLabelSize = 24
        self.clockLabelLetterSpacing = 0
        self.dateLabelLetterSpacing = 0
        self.paddingTop = 3
        self.paddingBottom = -19
        self.clockLabel.setStyleSheet(f"font-size:{self.clockLabelSize}px;color:{self.currentColor}; background:black; letter-spacing:{self.clockLabelLetterSpacing}px")
        self.dateLabel.setStyleSheet(f"font-size:{self.dateLabelSize}px;color:{self.currentColor};border-radius:8px; background:black; letter-spacing:{self.dateLabelLetterSpacing}px; padding-top:{self.paddingTop}px; padding-bottom: {self.paddingBottom}px;")
        self.setFontStyle_clockLabel(self.currentFontStyle ,self.clockLabelSize)
        self.setFontStyle_dateLabel(self.currentFontStyle ,self.dateLabelSize)

   
    def styleChangerDigital(self):
        self.currentFontStyle = "fonts/DS-DIGIT.TTF"
        #clock
        self.clockWin.setFontStyle(self.currentFontStyle ,54)
        self.currentSize = 54
        self.letterSpacing = 0
        self.clockWin.label.setStyleSheet(f"font-size:{self.currentSize}px;color:{self.currentColor}; background:black; letter-spacing:{self.letterSpacing}px")
        self.clockWin.setGeometry(1200, -60, 200, 114)
        self.clockWin.exit.move(0, 60)
        self.clockWin.label.setGeometry(11, 73, 205, 40)

        #date
        size = 28
        self.dateWin.setDateStyle(self.currentFontStyle, size)
        self.dateSize = size
        self.dateLetterSpacing = 0
        self.dateWin.label.setStyleSheet(f"font-size:{self.dateSize}px;color:{self.currentColor};  background:black; letter-spacing:{self.dateLetterSpacing}px")

        #Labels
        self.clockLabelSize = 56
        self.dateLabelSize = 28
        self.clockLabelLetterSpacing = 0
        self.dateLabelLetterSpacing = 0
        self.paddingTop = 3
        self.paddingBottom = -19
        self.clockLabel.setStyleSheet(f"font-size:{self.clockLabelSize}px;color:{self.currentColor};background:black; letter-spacing:{self.clockLabelLetterSpacing}px")
        self.dateLabel.setStyleSheet(f"font-size:{self.dateLabelSize}px;color:{self.currentColor};border-radius:8px; background:black; letter-spacing:{self.dateLabelLetterSpacing}px; padding-top:{self.paddingTop}px; padding-bottom: {self.paddingBottom}px;")
        self.setFontStyle_clockLabel(self.currentFontStyle ,self.clockLabelSize)
        self.setFontStyle_dateLabel(self.currentFontStyle ,self.dateLabelSize)


    def styleChangerOldNewspaper(self):
        self.currentFontStyle = "fonts/OldNewspaperTypes.ttf"
        #clock
        self.clockWin.setFontStyle(self.currentFontStyle,46)
        self.currentSize = 46
        self.letterSpacing = -1
        self.clockWin.label.setStyleSheet(f"font-size:{self.currentSize}px;color:{self.currentColor}; background:black; letter-spacing:{self.letterSpacing}px")
        self.clockWin.setGeometry(1200, -55, 200, 114)
        self.clockWin.exit.move(0,55)
        self.clockWin.label.setGeometry(10, 72, 205, 40)

        #date
        size = 24
        self.dateWin.setDateStyle(self.currentFontStyle, size)
        self.dateSize = size
        self.dateLetterSpacing = -1
        self.dateWin.label.setStyleSheet(f"font-size:{self.dateSize}px;color:{self.currentColor}; background:black; letter-spacing:{self.dateLetterSpacing}px")

        #Labels
        self.clockLabelSize = 46
        self.dateLabelSize = 24
        self.clockLabelLetterSpacing = 0
        self.dateLabelLetterSpacing = 0
        self.paddingTop = 3
        self.paddingBottom = -19
        self.clockLabel.setStyleSheet(f"font-size:{self.clockLabelSize}px;color:{self.currentColor}; background:black; letter-spacing:{self.clockLabelLetterSpacing}px")
        self.dateLabel.setStyleSheet(f"font-size:{self.dateLabelSize}px;color:{self.currentColor};border-radius:8px; background:black; letter-spacing:{self.dateLabelLetterSpacing}px; padding-top:{self.paddingTop}px; padding-bottom: {self.paddingBottom}px;")
        self.setFontStyle_clockLabel(self.currentFontStyle ,self.clockLabelSize)
        self.setFontStyle_dateLabel(self.currentFontStyle ,self.dateLabelSize)

    def styleChangerBigmacca(self):
        self.currentFontStyle = "fonts/bigmacca.ttf"
        #clock
        self.clockWin.setFontStyle(self.currentFontStyle, 37)
        self.currentSize = 37
        self.letterSpacing = -1
        self.clockWin.label.setStyleSheet(f"font-size:{self.currentSize}px;color:{self.currentColor}; background:black; letter-spacing:{self.letterSpacing}px")
        self.clockWin.setGeometry(1200, -62, 200, 114)
        self.clockWin.exit.move(0, 62)
        self.clockWin.label.setGeometry(1, 74, 205, 40)

        #date
        size = 24
        self.dateWin.setDateStyle(self.currentFontStyle, size)
        self.dateWin.label.setGeometry(-5, 2, 130, 31)
        self.dateSize = size
        self.dateLetterSpacing = -3
        self.dateWin.label.setStyleSheet(f"font-size:{self.dateSize}px;color:{self.currentColor}; background:black; letter-spacing:{self.dateLetterSpacing}px; ")

        #Labels
        self.clockLabelSize = 37
        self.dateLabelSize = 24
        self.clockLabelLetterSpacing = 0
        self.dateLabelLetterSpacing = -1
        self.paddingTop = 3
        self.paddingBottom = -19
        self.clockLabel.setStyleSheet(f"font-size:{self.clockLabelSize}px;color:{self.currentColor}; background:black; letter-spacing:{self.clockLabelLetterSpacing}px")
        self.dateLabel.setStyleSheet(f"font-size:{self.dateLabelSize}px;color:{self.currentColor};border-radius:8px; background:black; letter-spacing:{self.dateLabelLetterSpacing}px; padding-top:{self.paddingTop}px; padding-bottom: {self.paddingBottom}px;")
        self.setFontStyle_clockLabel(self.currentFontStyle ,self.clockLabelSize)
        self.setFontStyle_dateLabel(self.currentFontStyle ,self.dateLabelSize)



    def colorFunc(self):
        self.clockWin.setClockColor(self.currentColor,self.currentSize,self.letterSpacing)
        self.dateWin.setDateColor(self.currentColor,self.dateSize,self.dateLetterSpacing)
        self.clockLabel.setStyleSheet(f"font-size:{self.clockLabelSize}px;color:{self.currentColor};background:black; letter-spacing:{self.clockLabelLetterSpacing}px")
        self.dateLabel.setStyleSheet(f"font-size:{self.dateLabelSize}px;color:{self.currentColor};border-radius:8px; background:black; letter-spacing:{self.dateLabelLetterSpacing}px; padding-top:{self.paddingTop}px; padding-bottom: {self.paddingBottom}px;")

        self.exitStyle()
        self.closeStyle()
    #----

    #--COLOR CHANGERS--
    def colorChangerGreen(self):
        self.currentColor = "green"
        self.colorFunc()

    def colorChangerLightGreen(self):
        self.currentColor = "lightgreen"
        self.colorFunc()

    def colorChangerDarkGreen(self):
        self.currentColor = "darkgreen"
        self.colorFunc()
       
    def colorChangerForestGreen(self):
        self.currentColor = "forestgreen"
        self.colorFunc()
    #----

    def maxChanger(self):
        self.resize(728, 390)

    def minChanger(self):
        self.resize(365,390)

    def hider(self):
        self.clockWin.hide() 
        self.dateWin.hide()

    def clockChanger(self):
        if self.currentFontStyle == "fonts/bigmacca.ttf":
            self.clockWin.setGeometry(1200, -62, 200, 114)
        elif self.currentFontStyle == "fonts/good timing bd.otf":
            self.clockWin.setGeometry(1200, -63, 200, 114)
        elif self.currentFontStyle =="fonts/OldNewspaperTypes.ttf":
            self.clockWin.setGeometry(1200, -55, 200, 114)
        elif self.currentFontStyle =="fonts/DS-DIGIT.TTF":
            self.clockWin.setGeometry(1200, -60, 200, 114)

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
    window.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint)

    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
