import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QPushButton , QWidget , QHBoxLayout


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
         # No need of window because of layout manager 
        self.button1 = QPushButton("1")
        self.button2 = QPushButton("2")
        self.button3 = QPushButton("3")
        self.initUI()
        """ Layout manager can not be added to the main window so we need to add it
         to central widget  which then added to the main window"""

    def initUI(self):
        centralWidget = QWidget()
        self.setCentralWidget(centralWidget)
        hbox = QHBoxLayout() # Arranged horizontally

        hbox.addWidget(self.button1)
        hbox.addWidget(self.button2)
        hbox.addWidget(self.button3)
        
        centralWidget.setLayout(hbox)
        self.button1.setObjectName("button1")
        self.button2.setObjectName("button2")
        self.button3.setObjectName("button3")


        self.setStyleSheet("""QPushButton { font-size : 30px; font-family : Arial;
                            padding : 15px 75px; margin : 70px; border : 1px solid;
                            border-radius : 5px;} 
                           QPushButton#button1 { background-color : hsl(334 ,100%, 50%);}
                           QPushButton#button2 { background-color : hsl(229, 100% ,50%);}
                           QPushButton#button3 { background-color : hsl(29 ,100%, 50%);}
                           QPushButton#button1:hover{ background-color : hsl(334 ,100%, 80%);}
                           QPushButton#button2:hover{ background-color : hsl(229, 100% ,80%);}
                           QPushButton#button3:hover{ background-color : hsl(29 ,100%, 80%);}""")
        
        # By Object Name single button style can be changed
        # 15 px to top and bottom and 75px to left and right padding
        # margin is space between widgets
        

        
        

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())




if __name__ == "__main__":
    main()












