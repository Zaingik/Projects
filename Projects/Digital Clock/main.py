import sys
from PyQt5.QtWidgets import QApplication , QVBoxLayout , QLabel , QWidget
from PyQt5.QtCore import QTimer, QTime , Qt # Qt for Alignment , QtCore for Time
from PyQt5.QtGui import QFont, QFontDatabase 

class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label = QLabel(self)
        self.timer = QTimer(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Digital Clock")
        self.setGeometry(500, 300, 700, 100)

        vbox = QVBoxLayout()

        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setStyleSheet("font-size : 150px;"
                                      "color : hsl(112 , 100% , 50%);")
        
        font_id = QFontDatabase.addApplicationFont("DS-DIGIT.TTF")
        # FontDataBase to add font available to the application
        
        font_family = QFontDatabase.applicationFontFamilies(font_id)[0] 
        # Return the list of font name so we take its first element

        my_font = QFont(font_family , 150)

        self.time_label.setFont(my_font) # Apply the font to the label

        self.setStyleSheet("background-color : BLACK;") # To change window background color
        
        self.update_time()

        self.timer.start(1000) # update time every second 1000 for ms
        self.timer.timeout.connect(self.update_time)
    def update_time(self):
        current_time = QTime.currentTime()
        formatted_time = current_time.toString("hh:mm:ss AP") # AP for AM or PM
        self.time_label.setText(formatted_time)
if __name__ == "__main__":
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec_())

# exec_() it also handle event such as mouse click and mouse movement    










