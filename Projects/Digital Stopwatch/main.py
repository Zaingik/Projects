import sys
from PyQt5.QtWidgets import (QApplication , QPushButton ,
                             QHBoxLayout , QVBoxLayout , QLabel , QWidget)
from PyQt5.QtCore import QTimer , QTime , Qt

class Stopwatch(QWidget):
    def __init__(self):
        super().__init__()
        self.time = QTime(0 , 0 , 0 , 0)
        self.time_label = QLabel("00:00:00.00" , self)
        self.start_button = QPushButton("Start", self)
        self.stop_button = QPushButton("Stop", self)
        self.reset_button = QPushButton("Reset", self)
        self.timer = QTimer(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Stopwatch")
        vbox = QVBoxLayout()
        self.setLayout(vbox)
        vbox.addWidget(self.time_label)
        self.time_label.setAlignment(Qt.AlignCenter)

        hbox = QHBoxLayout()
        hbox.addWidget(self.start_button)
        hbox.addWidget(self.stop_button)
        hbox.addWidget(self.reset_button)

        vbox.addLayout(hbox)

        self.setStyleSheet("""
                           QPushButton , QLabel{ 
                           padding: 20px;
                           font-weight: bold;
                           font-family: calibri;
                            }    
                           QPushButton{ 
                           font-size: 40px; 
                           } 
                           QLabel{ 
                           font-size: 120px; 
                           background-color: hsl(200 , 100%, 85%);
                           border-radius: 20px;
                           }""")

        self.start_button.clicked.connect(self.start_timer)
        self.stop_button.clicked.connect(self.stop_timer)
        self.reset_button.clicked.connect(self.reset_timer)
        self.timer.timeout.connect(self.update_time)

    def start_timer(self):
        self.timer.start(10)

    def stop_timer(self):
        self.timer.stop()

    def reset_timer(self):
        self.timer.stop()
        self.time = QTime(0 , 0 , 0 , 0)
        self.time_label.setText(self.format_time(self.time))



    def format_time(self , time): # To format current time
        hour = time.hour()
        minutes = time.minute()
        seconds = time.second()
        milliseconds = time.msec() // 10 # Milliseconds three digits to two
        return f"{hour:02}:{minutes:02}:{seconds:02}.{milliseconds:02}"

    def update_time(self):
        self.time = self.time.addMSecs(10)
        self.time_label.setText(self.format_time(self.time))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ex = Stopwatch()
    ex.show()
    sys.exit(app.exec_())
















