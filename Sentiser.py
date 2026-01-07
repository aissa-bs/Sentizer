from textblob import TextBlob
import sys
from PyQt5 import QtCore, QtGui, QtWidgets

import model

class Ui_MainWindow(object):
        
    def action(self):
             E = self.comboBox_2.currentText()
             if E == "English" :
            
                  N = str(self.textEdit_2.toPlainText())
                  tb = TextBlob(N)
                  polarity = tb.sentiment.polarity
                  if polarity > 0.1:
                          s= "                        🙂                                                  *    Positive Sentiment    * "

                          self.textBrowser.setText(s)
                          self.textBrowser.setStyleSheet("background-color: rgb(176, 181, 255);\n"
                               "font: 19pt \"Impact\";color : green")
                  elif polarity < -0.1:
                          s="                         🙁                                               *  Negative Sentiment   * "    
                          self.textBrowser.setText(s)
                          self.textBrowser.setStyleSheet("background-color: rgb(176, 181, 255);\n"
                               "font: 19pt \"Impact\";color : red")
                  else: 
                          s="                         😑                                                  *    neutral Sentiment     * "   
                          self.textBrowser.setText(s)
                          self.textBrowser.setStyleSheet("background-color: rgb(176, 181, 255);\n"
                               "font: 19pt \"Impact\";color : black")
                          
 
                  
                  
                  
                  
             else : 
                N = str(self.textEdit_2.toPlainText())
                s = model.model(N)
                if s == "pos" : 
                          s= "                        🙂                                                  *   Positive Sentiment    *"

                          self.textBrowser.setText(s)
                          self.textBrowser.setStyleSheet("background-color: rgb(176, 181, 255);\n"
                               "font: 19pt \"Impact\";color : green")
                else :
                         s="                          🙁                                            *   Negative Sentiment   * "    
                         self.textBrowser.setText(s)
                         self.textBrowser.setStyleSheet("background-color: rgb(176, 181, 255);\n"
                               "font: 19pt \"Impact\";color : red")
                
                  
    
    
    
    
    
    
    
        
        
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(495, 418)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setStyleSheet("background-color: qlineargradient(spread:reflect, x1:0.153, y1:0.386364, x2:1, y2:0.789773, stop:0.579545 rgba(27, 24, 87, 255), stop:0.880682 rgba(46, 44, 154, 255));")
        self.centralwidget.setObjectName("centralwidget")
        self.gridLayout_8 = QtWidgets.QGridLayout(self.centralwidget)
        self.gridLayout_8.setObjectName("gridLayout_8")
        self.frame_2 = QtWidgets.QFrame(self.centralwidget)
        self.frame_2.setStyleSheet("background-color: rgb(245, 247, 248);\n"
"border-radius:25px;")
        self.frame_2.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_2.setObjectName("frame_2")
        self.gridLayout = QtWidgets.QGridLayout(self.frame_2)
        self.gridLayout.setObjectName("gridLayout")
        self.frame_12 = QtWidgets.QFrame(self.frame_2)
        self.frame_12.setStyleSheet("background-color: rgb(255, 255, 255);")
        self.frame_12.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_12.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_12.setObjectName("frame_12")
        self.gridLayout_3 = QtWidgets.QGridLayout(self.frame_12)
        self.gridLayout_3.setObjectName("gridLayout_3")
        self.horizontalLayout_4 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_4.setObjectName("horizontalLayout_4")
        spacerItem = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_4.addItem(spacerItem)
        self.label_2 = QtWidgets.QLabel(self.frame_12)
        font = QtGui.QFont()
        font.setFamily("Tw Cen MT Condensed Extra Bold")
        font.setPointSize(20)
        font.setBold(False)
        font.setUnderline(False)
        font.setWeight(50)
        self.label_2.setFont(font)
        self.label_2.setStyleSheet("QLabel{\n"
"    color: rgb(29, 25, 91);\n"
"}\n"
"QLabel:hover{\n"
"color: rgb(64, 59, 212);\n"
"}")
        self.label_2.setObjectName("label_2")
        self.horizontalLayout_4.addWidget(self.label_2)
        spacerItem1 = QtWidgets.QSpacerItem(40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_4.addItem(spacerItem1)
        self.gridLayout_3.addLayout(self.horizontalLayout_4, 0, 0, 1, 1)
        self.horizontalLayout_8 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_8.setObjectName("horizontalLayout_8")
        spacerItem2 = QtWidgets.QSpacerItem(98, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_8.addItem(spacerItem2)
        self.comboBox_2 = QtWidgets.QComboBox(self.frame_12)
        self.comboBox_2.setMinimumSize(QtCore.QSize(70, 0))
        self.comboBox_2.setStyleSheet("background-color: rgb(165, 165, 165);\n"
"color: rgb(26, 6, 38);\n"
"border-radius:8px;\n"
"font: 63 8pt \"Bahnschrift SemiBold SemiConden\";\n"
"")
        self.comboBox_2.setObjectName("comboBox_2")
        self.comboBox_2.addItem("English")
        self.comboBox_2.addItem("Arabic")
        self.horizontalLayout_8.addWidget(self.comboBox_2)
        spacerItem3 = QtWidgets.QSpacerItem(108, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_8.addItem(spacerItem3)
        self.gridLayout_3.addLayout(self.horizontalLayout_8, 1, 0, 1, 1)
        self.horizontalLayout_9 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_9.setObjectName("horizontalLayout_9")
        spacerItem4 = QtWidgets.QSpacerItem(34, 18, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_9.addItem(spacerItem4)
        self.textEdit_2 = QtWidgets.QTextEdit(self.frame_12)
        self.textEdit_2.setMaximumSize(QtCore.QSize(400, 100))
        self.textEdit_2.setToolTipDuration(-1)
        self.textEdit_2.setStyleSheet("background-color: rgb(168, 168, 168);\n"
"font: 8pt \"Tw Cen MT Condensed Extra Bold\";")
        self.textEdit_2.setObjectName("textEdit_2")
        self.horizontalLayout_9.addWidget(self.textEdit_2)
        spacerItem5 = QtWidgets.QSpacerItem(17, 18, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_9.addItem(spacerItem5)
        self.gridLayout_3.addLayout(self.horizontalLayout_9, 2, 0, 1, 1)
        self.horizontalLayout_5 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        spacerItem6 = QtWidgets.QSpacerItem(18, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_5.addItem(spacerItem6)
        self.pushButton_7 = QtWidgets.QPushButton(self.frame_12)
        self.pushButton_7.setMinimumSize(QtCore.QSize(70, 20))
        self.pushButton_7.setMaximumSize(QtCore.QSize(80, 16777215))
        self.pushButton_7.setStyleSheet("QPushButton{\n"
"border-radius:10px;\n"
"font: 8pt \"Forte\";\n"
"\n"
"color: rgb(255, 255, 255);\n"
"background-color: rgb(135, 135, 135);\n"
"}\n"
"\n"
"QPushButton:hover{\n"
"color: rgb(255, 0, 0);\n"
"background-color: rgb(184, 191, 255);\n"
"\n"
"}")
        self.pushButton_7.setObjectName("pushButton_7")
        self.horizontalLayout_5.addWidget(self.pushButton_7)
        self.pushButton_8 = QtWidgets.QPushButton(self.frame_12)
        self.pushButton_8.setMinimumSize(QtCore.QSize(70, 20))
        self.pushButton_8.setMaximumSize(QtCore.QSize(80, 16777215))
        font = QtGui.QFont()
        font.setFamily("Forte")
        font.setPointSize(8)
        font.setBold(False)
        font.setItalic(False)
        font.setWeight(50)
        self.pushButton_8.setFont(font)
        self.pushButton_8.setToolTipDuration(-18)
        self.pushButton_8.setStyleSheet("QPushButton{\n"
"border-radius:10px;\n"
"color: rgb(255, 255, 255);\n"
"font: 8pt \"Forte\";\n"
"background-color: rgb(2, 82, 255);\n"
"}\n"
"QPushButton:hover{\n"
"color: rgb(0, 0, 255);\n"
"background-color: rgb(193, 205, 255);\n"
"    border-color: rgb(0, 0, 255);\n"
"\n"
"}")
        self.pushButton_8.setCheckable(False)
        self.pushButton_8.setAutoDefault(False)
        self.pushButton_8.setDefault(False)
        self.pushButton_8.setFlat(False)
        self.pushButton_8.setObjectName("pushButton_8")
        self.horizontalLayout_5.addWidget(self.pushButton_8)
        spacerItem7 = QtWidgets.QSpacerItem(78, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_5.addItem(spacerItem7)
        self.gridLayout_3.addLayout(self.horizontalLayout_5, 3, 0, 1, 1)
        self.horizontalLayout_10 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_10.setObjectName("horizontalLayout_10")
        spacerItem8 = QtWidgets.QSpacerItem(18, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_10.addItem(spacerItem8)
        self.label_3 = QtWidgets.QLabel(self.frame_12)
        font = QtGui.QFont()
        font.setFamily("Forte")
        font.setPointSize(10)
        font.setBold(False)
        font.setWeight(50)
        self.label_3.setFont(font)
        self.label_3.setStyleSheet("color: rgb(29, 25, 91);")
        self.label_3.setObjectName("label_3")
        self.horizontalLayout_10.addWidget(self.label_3)
        spacerItem9 = QtWidgets.QSpacerItem(248, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_10.addItem(spacerItem9)
        self.gridLayout_3.addLayout(self.horizontalLayout_10, 4, 0, 1, 1)
        self.horizontalLayout_11 = QtWidgets.QHBoxLayout()
        self.horizontalLayout_11.setObjectName("horizontalLayout_11")
        spacerItem10 = QtWidgets.QSpacerItem(34, 28, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_11.addItem(spacerItem10)
        self.textBrowser = QtWidgets.QTextBrowser(self.frame_12)
        self.textBrowser.setMaximumSize(QtCore.QSize(500, 200))
        self.textBrowser.setStyleSheet("background-color: rgb(176, 181, 255);\n"
"font: 19pt \"Impact\";")
        self.textBrowser.setObjectName("textBrowser")
        self.horizontalLayout_11.addWidget(self.textBrowser)
        spacerItem11 = QtWidgets.QSpacerItem(17, 38, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum)
        self.horizontalLayout_11.addItem(spacerItem11)
        self.gridLayout_3.addLayout(self.horizontalLayout_11, 5, 0, 1, 1)
        self.gridLayout.addWidget(self.frame_12, 0, 0, 1, 1)
        self.gridLayout_8.addWidget(self.frame_2, 0, 1, 1, 1)
        self.frame = QtWidgets.QFrame(self.centralwidget)
        self.frame.setMinimumSize(QtCore.QSize(150, 0))
        self.frame.setMaximumSize(QtCore.QSize(0, 16777215))
        self.frame.setStyleSheet("background-color: rgb(27, 24, 87);")
        self.frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame.setObjectName("frame")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.frame)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName("verticalLayout")
        self.frame_3 = QtWidgets.QFrame(self.frame)
        self.frame_3.setStyleSheet("")
        self.frame_3.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_3.setObjectName("frame_3")
        self.gridLayout_2 = QtWidgets.QGridLayout(self.frame_3)
        self.gridLayout_2.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_2.setSpacing(0)
        self.gridLayout_2.setObjectName("gridLayout_2")
        self.frame_4 = QtWidgets.QFrame(self.frame_3)
        self.frame_4.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_4.setObjectName("frame_4")
        self.gridLayout_4 = QtWidgets.QGridLayout(self.frame_4)
        self.gridLayout_4.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_4.setSpacing(0)
        self.gridLayout_4.setObjectName("gridLayout_4")
        self.frame_9 = QtWidgets.QFrame(self.frame_4)
        self.frame_9.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_9.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_9.setObjectName("frame_9")
        self.widget = QtWidgets.QWidget(self.frame_9)
        self.widget.setGeometry(QtCore.QRect(0, 0, 110, 76))
        self.widget.setObjectName("widget")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.widget)
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.label = QtWidgets.QLabel(self.widget)
        self.label.setStyleSheet("QLabel{\n"
"font: 20pt \"Impact\";\n"
"    color: rgb(176, 181, 255);\n"
"}\n"
"QLabel:hover{\n"
"color: rgb(28, 255, 104);\n"
"\n"
"}")
        self.label.setObjectName("label")
        self.verticalLayout_2.addWidget(self.label)
        self.label_4 = QtWidgets.QLabel(self.widget)
        self.label_4.setMaximumSize(QtCore.QSize(16777215, 11))
        self.label_4.setStyleSheet("font: 8pt \"Impact\";\n"
"color: rgb(190, 190, 0);")
        self.label_4.setObjectName("label_4")
        self.verticalLayout_2.addWidget(self.label_4)
        self.label_5 = QtWidgets.QLabel(self.widget)
        self.label_5.setStyleSheet("font: 12pt \"Forte\";\n"
"color: rgb(255, 255, 255);")
        self.label_5.setObjectName("label_5")
        self.verticalLayout_2.addWidget(self.label_5)
        self.gridLayout_4.addWidget(self.frame_9, 0, 0, 1, 1)
        self.frame_10 = QtWidgets.QFrame(self.frame_4)
        self.frame_10.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_10.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_10.setObjectName("frame_10")
        self.gridLayout_4.addWidget(self.frame_10, 1, 0, 1, 1)
        self.gridLayout_2.addWidget(self.frame_4, 0, 0, 1, 1)
        self.frame_5 = QtWidgets.QFrame(self.frame_3)
        self.frame_5.setStyleSheet("")
        self.frame_5.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_5.setObjectName("frame_5")
        self.gridLayout_5 = QtWidgets.QGridLayout(self.frame_5)
        self.gridLayout_5.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_5.setSpacing(0)
        self.gridLayout_5.setObjectName("gridLayout_5")
        self.frame_7 = QtWidgets.QFrame(self.frame_5)
        self.frame_7.setMaximumSize(QtCore.QSize(100, 120))
        self.frame_7.setStyleSheet("")
        self.frame_7.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_7.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_7.setObjectName("frame_7")
        self.gridLayout_5.addWidget(self.frame_7, 0, 0, 1, 1)
        self.frame_8 = QtWidgets.QFrame(self.frame_5)
        self.frame_8.setMaximumSize(QtCore.QSize(100, 30))
        self.frame_8.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_8.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_8.setObjectName("frame_8")
        self.gridLayout_6 = QtWidgets.QGridLayout(self.frame_8)
        self.gridLayout_6.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_6.setSpacing(0)
        self.gridLayout_6.setObjectName("gridLayout_6")
        self.frame_6 = QtWidgets.QFrame(self.frame_8)
        self.frame_6.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_6.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_6.setObjectName("frame_6")
        self.gridLayout_7 = QtWidgets.QGridLayout(self.frame_6)
        self.gridLayout_7.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_7.setSpacing(0)
        self.gridLayout_7.setObjectName("gridLayout_7")
        self.horizontalLayout = QtWidgets.QHBoxLayout()
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.label_i = QtWidgets.QLabel(self.frame_4)
        self.label_i.setGeometry(QtCore.QRect(90, 45, 35, 35))
        self.label_i.setScaledContents(True)
        self.label_i.setPixmap(QtGui.QPixmap('emotions.png'))
        self.label_h = QtWidgets.QLabel(self.frame_7)
        self.label_h.setGeometry(QtCore.QRect(30, 75, 40, 40))
        self.label_h.setScaledContents(True)
        self.label_h.setPixmap(QtGui.QPixmap('cl.png'))
        self.label_6 = QtWidgets.QLabel(self.frame_6)
        self.label_6.setStyleSheet("font: italic 10pt \"Monotype Corsiva\";\n"
"color: rgb(190, 190, 0);")
        self.label_6.setObjectName("label_6")
        self.horizontalLayout.addWidget(self.label_6)
        self.label_7 = QtWidgets.QLabel(self.frame_6)
        self.label_7.setToolTipDuration(-1)
        self.label_7.setStyleSheet("QLabel{\n"
"font: 8pt \"Impact\";\n"
"    color: rgb(176, 181, 255);\n"
"}\n"
"QLabel:hover{\n"
"color: rgb(255, 255, 255);\n"
"}")
        self.label_7.setObjectName("label_7")
        self.horizontalLayout.addWidget(self.label_7)
        self.gridLayout_7.addLayout(self.horizontalLayout, 0, 0, 1, 1)
        self.gridLayout_6.addWidget(self.frame_6, 0, 0, 1, 1)
        self.gridLayout_5.addWidget(self.frame_8, 1, 0, 1, 1)
        self.gridLayout_2.addWidget(self.frame_5, 1, 0, 1, 1)
        self.verticalLayout.addWidget(self.frame_3)
        self.gridLayout_8.addWidget(self.frame, 0, 0, 1, 1)
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)
        self.pushButton_7.clicked.connect(self.textEdit_2.clear) # type: ignore
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "SENTISER"))
        MainWindow.setWindowIcon(QtGui.QIcon('sa4.png'))
        self.label_2.setText(_translate("MainWindow", "Analyse your text here"))
        self.comboBox_2.setItemText(0, _translate("MainWindow", "English"))
        self.comboBox_2.setItemText(1, _translate("MainWindow", "Arabic"))
        self.textEdit_2.setToolTip(_translate("MainWindow", "tap text"))
        self.textEdit_2.setStatusTip(_translate("MainWindow", "typing..."))
        self.textEdit_2.setPlaceholderText(_translate("MainWindow", "   text..."))
        self.pushButton_7.setText(_translate("MainWindow", "Cancel"))
        self.pushButton_8.setToolTip(_translate("MainWindow", "<html><head/><body><p><span style=\" font-weight:600; font-style:italic; vertical-align:super;\">confirm</span></p></body></html>"))
        self.pushButton_8.setWhatsThis(_translate("MainWindow", "ok"))
        self.pushButton_8.setText(_translate("MainWindow", "OK"))
        self.pushButton_8.clicked.connect(self.action)
        self.label_3.setText(_translate("MainWindow", "Result"))
        self.label.setText(_translate("MainWindow", " WELCOME"))
        self.label_4.setText(_translate("MainWindow", "    TO "))
        self.label_5.setStatusTip(_translate("MainWindow", "sentiser is a sentiment analysis app"))
        self.label_5.setText(_translate("MainWindow", "  SENTiSER"))
        self.label_6.setText(_translate("MainWindow", "By :"))
        self.label_7.setToolTip(_translate("MainWindow", "<html><head/><body><p>sentiser\'s creator</p></body></html>"))
        self.label_7.setStatusTip(_translate("MainWindow", "aissabensadia2@gmail.com"))
        self.label_7.setText(_translate("MainWindow", "Aissa Bensadia"))



if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())
