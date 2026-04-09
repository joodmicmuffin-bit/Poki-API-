import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt, QTimer, QTime
from PyQt5.QtGui import QFont, QFontDatabase


class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label = QLabel( self)
        self.timer = QTimer()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Digital Clock")
        self.setGeometry(700, 300, 250, 150)

        Vbox = QVBoxLayout()
        Vbox.addWidget(self.time_label)
        self.setLayout(Vbox)

        self.time_label.setAlignment(Qt.AlignCenter)

        self.time_label.setStyleSheet("font-size: 150px;"
                                      "color: Green;")
        self.setStyleSheet("background-color: Black;")

        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)

        self.update_time()

        font_id = QFontDatabase.addApplicationFont("DS-DIGIT.TTF")
        font_Family = QFontDatabase.applicationFontFamilies(font_id)[0]
        my_font = QFont(font_Family, 150)
        self.time_label.setFont(my_font)


    def update_time(self):
        current_time = QTime.currentTime().toString("hh:mm:ss")
        self.time_label.setText(current_time)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    Clock = DigitalClock()
    Clock.show()
    sys.exit(app.exec_())