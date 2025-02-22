import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QLabel
from PyQt5.QtGui import QIcon , QPixmap

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Zain Application")
        self.setGeometry(0, 0 , 400 , 400) # (x , y , width , height)
        self.setWindowIcon(QIcon("pic goku.jpeg"))
        label = QLabel(self) # self is the window
        label.setGeometry(0, 0, 245, 350) # (x , y , width , height)
        pic = QPixmap("pic goku.jpeg")
        label.setPixmap(pic)
        label.setScaledContents(True)
        label.setGeometry(self.width() - label.width() , 0 , label.width(), label.height())

        # Above is top right corner image
        label.setGeometry(self.width() - label.width() , self.height() - label.height() , label.width(), label.height())
        # Above is bottom right corner image
        label.setGeometry(0 , self.height() - label.height() , label.width(), label.height())
        # Above is bottom left corner image
        label.setGeometry((self.width() - label.width()) //2 , (self.height() - label.height()) //  2 , label.width(), label.height())
        # Above is center image by // integer division
        
        
        

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())




if __name__ == "__main__":
    main()












