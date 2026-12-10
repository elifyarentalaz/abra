import sys
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.QtWidgets import QMainWindow, QApplication, QWidget, QAction


class App(QMainWindow):
    def __init__(self):
        super().__init__()
        self.baslik = "Elif Yaren"
        self.sol = 10
        self.ust = 10
        self.en = 640
        self.boy = 400
        self.arayuz()

    def arayuz(self):
        self.setWindowTitle(self.baslik)
        self.setGeometry(self.sol, self.ust, self.en, self.boy)

        anaMenu = self.menuBar()
        anaMenu.setNativeMenuBar(False)
        fileMenu = anaMenu.addMenu('File')
        editMenu = anaMenu.addMenu('Edit')
        viewMenu = anaMenu.addMenu('View')
        newProject = fileMenu.addMenu('New')
        newProject.addAction('Yeni Proje', self.tiklandi)

        cikisButon = QAction(QIcon('bug.png'), 'Çıkış', self)
        cikisButon.setShortcut('Ctrl+Q')
        cikisButon.setStatusTip('Uygulamayı Kapat')
        cikisButon.triggered.connect(self.close)
        fileMenu.addAction(cikisButon)

        self.statusBar()
        self.show()

    def tiklandi(self):
        print("tıklandı")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    sys.exit(app.exec_())
