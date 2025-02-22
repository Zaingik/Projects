import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QLineEdit , QPushButton
from PyQt5.QtGui import QIcon

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Zain Application")
        self.setGeometry(0, 0 , 400 , 400) # (x , y , width , height)
        self.setWindowIcon(QIcon("pic goku.jpeg"))
        self.line_edit = QLineEdit(self)
        self.button = QPushButton("Submit", self)
        self.initUI()

    def initUI(self):
        self.line_edit.setGeometry(0, 0, 380, 40)
        self.line_edit.setStyleSheet("font-size: 30px;" "font-style: italic;")
        self.button.setGeometry(0, 40, 380, 40)
        self.button.setStyleSheet("font-size: 30px;" "font-style: italic;")
        self.button.clicked.connect(self.submit_text)
        self.line_edit.setPlaceholderText("Enter here : ")

    def submit_text(self):
        text = self.line_edit.text()
        print(f"You entered: {text}")

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())




if __name__ == "__main__":
    main()












