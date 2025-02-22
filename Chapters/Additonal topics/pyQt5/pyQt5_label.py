import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QLabel
from PyQt5.QtGui import QIcon , QFont
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Zain Application")
        self.setGeometry(0, 0 , 400 , 400) # (x , y , width , height)
        self.setWindowIcon(QIcon("pic goku.jpeg"))
        label = QLabel("Hello" , self) # self for window
        label.setFont(QFont("Arial" , 25))
        label.setGeometry(0 , 0 , 200 , 250) # (x , y , width , height)
        label.setStyleSheet("color : #6C5921;" "background-color : yellow;"
                             "font-weight : bold;" "font-style : italic; "
                             "text-decoration : underline;" ) # Use RGB or hex color
        label.setAlignment(Qt.AlignCenter)
        label.setAlignment(Qt.AlignTop)    
        label.setAlignment(Qt.AlignBottom)
        label.setAlignment(Qt.AlignVCenter)

        # Above align vertically

        label.setAlignment(Qt.AlignRight)    
        label.setAlignment(Qt.AlignLeft)      
        label.setAlignment(Qt.AlignHCenter)     

        # Below align horizontally
        
        label.setAlignment(Qt.AlignHCenter | Qt.AlignTop)  # mixedIn

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())




if __name__ == "__main__":
    main()












