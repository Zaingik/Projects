import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QPushButton, QLabel
from PyQt5.QtGui import QIcon

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Zain Application")
        self.setGeometry(0, 0 , 400 , 400) # (x , y , width , height)
        self.setWindowIcon(QIcon("pic goku.jpeg"))
        self.label = QLabel("Hello" , self)
        self.initUI()
    
    def initUI(self):
        self.button = QPushButton("Click Me", self)
        self.button.setGeometry(0 , 0 , 150, 300)
        self.button.setStyleSheet("font-size : 30px;")
        self.button.clicked.connect(self.on_click)
        self.label.setGeometry(150, 0 , 250, 300)
        self.label.setStyleSheet("font-size : 30px;")

    def on_click(self):
        print("Clicked!")
        self.button.setText("Click")
        self.button.setDisabled(True)
        self.label.setText("Goodbye")
        
        

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())




if __name__ == "__main__":
    main()












