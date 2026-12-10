import sys
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5.QtWidgets import *


def ekran():
    app = QApplication(sys.argv)
    w = QWidget()
    w.setWindowTitle('Elif Yaren')
    w.resize(300, 400)

    buton1 = QPushButton(w)
    buton1.setText('Bilgilendirme!')
    buton1.move(100, 50)
    buton1.clicked.connect(bilgilendirme)

    w.show()
    sys.exit(app.exec_())


def bilgilendirme():
    msg = QMessageBox()
    msg.setIcon(QMessageBox.Information)

    msg.setText("Bu bir bilgilendirme mesajıdır!")
    msg.setInformativeText("Bu ek bilgi kısmıdır.")
    msg.setWindowTitle("Bilgilendirme")
    msg.setDetailedText("Burası detaylar kısmıdır.")
    msg.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)
    msg.buttonClicked.connect(mesajButonu)

    msg.exec_()


def mesajButonu(i):
    print("Tıklanan buton:", i.text())


if __name__ == '__main__':
    ekran()
