import sys
from PyQt5.QtWidgets import QMainWindow, QApplication, QWidget, QPushButton, QTabWidget, QVBoxLayout, QLabel
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import pyqtSlot


class App(QMainWindow):
    def __init__(self):
        super().__init__()
        self.title = 'Elif Yaren'
        self.sol = 0
        self.ust = 0
        self.en = 300
        self.boy = 200
        self.setWindowTitle(self.title)
        self.setGeometry(self.sol, self.ust, self.en, self.boy)

        self.tablar_widget = Tablar(self)
        self.setCentralWidget(self.tablar_widget)

        self.show()


class Tablar(QWidget):
    def __init__(self, temel):
        super(QWidget, self).__init__(temel)
        self.arayuz = QVBoxLayout()

        self.tablar = QTabWidget()
        self.tab1 = QWidget()
        self.tab2 = QWidget()
        self.tablar.resize(300, 200)

        self.tablar.addTab(self.tab1, "Tab1")
        self.tablar.addTab(self.tab2, "Tab2")

        self.tab1.arayuz = QVBoxLayout()
        self.button_tab1 = QPushButton("Ben Kimim?")
        self.button_tab1.clicked.connect(self.tiklama1)
        self.tab1.arayuz.addWidget(self.button_tab1)
        self.tab1.setLayout(self.tab1.arayuz)

        self.tab2.arayuz = QVBoxLayout()
        self.yazi_tab2 = QLabel("Burası Tab2")
        self.tab2.arayuz.addWidget(self.yazi_tab2)
        self.tab2.setLayout(self.tab2.arayuz)

        self.arayuz.addWidget(self.tablar)
        self.setLayout(self.arayuz)

    @pyqtSlot()
    def tiklama1(self):
        print("Tab1 ait butonsun sen!")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    goster = App()
    sys.exit(app.exec_())
