import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLineEdit, QLabel, QComboBox, QMainWindow
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import pyqtSlot


class App(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Elif Yaren")
        self.setGeometry(100, 100, 300, 200)
        combo = QComboBox(self)
        combo.addItem("BMW")
        combo.addItem("Mercedes")
        combo.addItem("VW")

        combo.move(50, 50)

        self.label = QLabel(self)
        self.label.setText("BMW")
        self.label.move(50, 20)

        combo.activated[str].connect(self.degistirme)

        self.show()

    def degistirme(self, yazi):
        self.label.setText(yazi)
        self.label.adjustSize()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    calis = App()
    sys.exit(app.exec_())
