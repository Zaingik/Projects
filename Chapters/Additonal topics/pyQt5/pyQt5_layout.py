import sys
from PyQt5.QtWidgets import (QApplication , QMainWindow , QLabel ,
                              QWidget , QVBoxLayout, QHBoxLayout , QGridLayout)
from PyQt5.QtGui import QIcon

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Zain Application")
        self.setGeometry(0, 0 , 400 , 400) # (x , y , width , height)
        self.setWindowIcon(QIcon("pic goku.jpeg"))
        self.initUI()

    def initUI(self):
        central_widget = QWidget() # General widget
        self.setCentralWidget(central_widget)

        label_1 = QLabel("#1" , self)
        label_2 = QLabel("#2" , self)
        label_3 = QLabel("#3" , self)
        label_4 = QLabel("#4" , self)
        label_5 = QLabel("#5" , self)

        label_1.setStyleSheet("background-color : brown;")
        label_2.setStyleSheet("background-color : orange;")
        label_3.setStyleSheet("background-color : yellow;")
        label_4.setStyleSheet("background-color : green;")
        label_5.setStyleSheet("background-color : purple;")
        

        grid = QGridLayout()
        grid.addWidget(label_1 , 0 , 1)
        grid.addWidget(label_2 , 1 , 2)
        grid.addWidget(label_3 , 2 , 3)
        grid.addWidget(label_4 , 3 , 4)
        grid.addWidget(label_5 , 4 , 5)

        central_widget.setLayout(grid)
        

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())




if __name__ == "__main__":
    main()












