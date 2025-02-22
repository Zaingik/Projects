import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QRadioButton , QButtonGroup
from PyQt5.QtGui import QIcon

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Zain Application")
        self.setGeometry(0, 0 , 400 , 400) # (x , y , width , height)
        self.setWindowIcon(QIcon("pic goku.jpeg"))
        self.radio_1 = QRadioButton("Visa" , self)
        self.radio_2 = QRadioButton("MasterCard" , self)
        self.radio_3 = QRadioButton("GiftCard" , self)
        self.radio_4 = QRadioButton("InStore" , self)
        self.radio_5 = QRadioButton("Online" , self)
        self.button_group_1 = QButtonGroup(self)
        self.button_group_2 = QButtonGroup(self)
        self.initUI()
    
    def initUI(self):
        self.radio_1.setGeometry(0, 50, 300, 50)
        self.radio_2.setGeometry(0, 100, 300,50)
        self.radio_3.setGeometry(0, 150, 300,50)
        self.radio_4.setGeometry(0, 200, 300,50)
        self.radio_5.setGeometry(0, 250, 300, 50)

        self.setStyleSheet("QRadioButton {font-size : 30px; font-family : Arial; padding : 10px}")
        self.button_group_1.addButton(self.radio_1)
        self.button_group_1.addButton(self.radio_2)
        self.button_group_1.addButton(self.radio_3)
        self.button_group_2.addButton(self.radio_4)
        self.button_group_2.addButton(self.radio_5)

        self.radio_1.toggled.connect(self.radio_button_change)
        self.radio_2.toggled.connect(self.radio_button_change)
        self.radio_3.toggled.connect(self.radio_button_change)
        self.radio_4.toggled.connect(self.radio_button_change)
        self.radio_5.toggled.connect(self.radio_button_change)

    def radio_button_change(self):
        radio_button = self.sender()
        if radio_button.isChecked():
            print(f"You selected: {radio_button.text()}")
        

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())




if __name__ == "__main__":
    main()












