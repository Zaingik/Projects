import sys
from PyQt5.QtWidgets import QApplication , QMainWindow , QCheckBox
from PyQt5.QtGui  import QIcon 
from PyQt5.QtCore  import Qt 

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Zain Application")
        self.setGeometry(0, 0 , 700 , 700) # (x , y , width , height)
        self.setWindowIcon(QIcon("pic goku.jpeg"))
        self.checkBox = QCheckBox("Do you go out?" , self)
        self.initUI()

    def initUI(self):
        self.checkBox.setGeometry(0, 0, 500, 300) # Font size cut off due to less width
        self.checkBox.setStyleSheet("font-size : 30px;"
                                    "font-family : Arial;")
        self.checkBox.setChecked(False) # Already checked for True
        self.checkBox.stateChanged.connect(self.checkBox_changed)

    def checkBox_changed(self , state):
        # print(state) # 2 for check and 0 for not checked
        if state == Qt.Checked: # Qt == 2 for check and 0 for not checked
            print("You have changed to checked")
        else:
            print("You have changed to not checked")
        # print("You have changed")
        
        

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())




if __name__ == "__main__":
    main()












