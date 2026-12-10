import sys
from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_Dialog(object):
    def setupUi(self, Dialog):
        Dialog.setObjectName("Dialog")
        Dialog.resize(320, 420)
        self.gridLayoutWidget = QtWidgets.QWidget(Dialog)
        self.gridLayoutWidget.setGeometry(QtCore.QRect(10, 10, 300, 400))
        self.gridLayoutWidget.setObjectName("gridLayoutWidget")
        self.gridLayout = QtWidgets.QGridLayout(self.gridLayoutWidget)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.gridLayout.setObjectName("gridLayout")

        font = QtGui.QFont()
        font.setPointSize(18)

        self.ekran = QtWidgets.QLineEdit(self.gridLayoutWidget)
        self.ekran.setReadOnly(True)
        self.ekran.setAlignment(QtCore.Qt.AlignRight)
        self.ekran.setMinimumSize(QtCore.QSize(0, 50))
        self.ekran.setFont(font)
        self.ekran.setObjectName("ekran")
        self.gridLayout.addWidget(self.ekran, 0, 0, 1, 4)

        self.btn_temizle = self.butonYap("btn_temizle", font, 1, 0)
        self.btn_parantezAc = self.butonYap("btn_parantezAc", font, 1, 1)
        self.btn_parantezKapa = self.butonYap("btn_parantezKapa", font, 1, 2)
        self.btn_bolme = self.butonYap("btn_bolme", font, 1, 3)
        self.btn_7 = self.butonYap("btn_7", font, 2, 0)
        self.btn_8 = self.butonYap("btn_8", font, 2, 1)
        self.btn_9 = self.butonYap("btn_9", font, 2, 2)
        self.btn_carpma = self.butonYap("btn_carpma", font, 2, 3)
        self.btn_4 = self.butonYap("btn_4", font, 3, 0)
        self.btn_5 = self.butonYap("btn_5", font, 3, 1)
        self.btn_6 = self.butonYap("btn_6", font, 3, 2)
        self.btn_cikarma = self.butonYap("btn_cikarma", font, 3, 3)
        self.btn_1 = self.butonYap("btn_1", font, 4, 0)
        self.btn_2 = self.butonYap("btn_2", font, 4, 1)
        self.btn_3 = self.butonYap("btn_3", font, 4, 2)
        self.btn_toplama = self.butonYap("btn_toplama", font, 4, 3)
        self.btn_0 = self.butonYap("btn_0", font, 5, 0)
        self.btn_nokta = self.butonYap("btn_nokta", font, 5, 1)
        self.btn_sil = self.butonYap("btn_sil", font, 5, 2)
        self.btn_esittir = self.butonYap("btn_esittir", font, 5, 3)

        self.retranslateUi(Dialog)

        for btn in [self.btn_0, self.btn_1, self.btn_2, self.btn_3, self.btn_4,
                    self.btn_5, self.btn_6, self.btn_7, self.btn_8, self.btn_9, self.btn_nokta]:
            btn.clicked.connect(lambda durum, b=btn: self.sayi(b.text()))
        self.btn_toplama.clicked.connect(self.toplama)
        self.btn_cikarma.clicked.connect(self.cikarma)
        self.btn_carpma.clicked.connect(self.carpma)
        self.btn_bolme.clicked.connect(self.bolme)
        self.btn_parantezAc.clicked.connect(lambda: self.parantez("("))
        self.btn_parantezKapa.clicked.connect(lambda: self.parantez(")"))
        self.btn_temizle.clicked.connect(self.temizle)
        self.btn_sil.clicked.connect(self.sil)
        self.btn_esittir.clicked.connect(self.esitlik)

        QtCore.QMetaObject.connectSlotsByName(Dialog)

    def butonYap(self, isim, font, satir, sutun):
        btn = QtWidgets.QPushButton(self.gridLayoutWidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(btn.sizePolicy().hasHeightForWidth())
        btn.setSizePolicy(sizePolicy)
        btn.setMinimumSize(QtCore.QSize(60, 60))
        btn.setSizeIncrement(QtCore.QSize(1, 1))
        btn.setBaseSize(QtCore.QSize(0, 900))
        btn.setFont(font)
        btn.setObjectName(isim)
        self.gridLayout.addWidget(btn, satir, sutun, 1, 1)
        return btn

    def retranslateUi(self, Dialog):
        _translate = QtCore.QCoreApplication.translate
        Dialog.setWindowTitle(_translate("Dialog", "Elif Yaren"))
        yazilar = {
            self.btn_temizle: "C", self.btn_parantezAc: "(", self.btn_parantezKapa: ")",
            self.btn_bolme: "/", self.btn_7: "7", self.btn_8: "8", self.btn_9: "9",
            self.btn_carpma: "*", self.btn_4: "4", self.btn_5: "5", self.btn_6: "6",
            self.btn_cikarma: "-", self.btn_1: "1", self.btn_2: "2", self.btn_3: "3",
            self.btn_toplama: "+", self.btn_0: "0", self.btn_nokta: ".",
            self.btn_sil: "⌫", self.btn_esittir: "=",
        }
        for btn, yazi in yazilar.items():
            btn.setText(_translate("Dialog", yazi))

    def yaz(self, deger):
        if self.ekran.text() == "Hata":
            self.ekran.clear()
        self.ekran.setText(self.ekran.text() + deger)

    def sayi(self, rakam):
        self.yaz(rakam)

    def toplama(self):
        self.yaz("+")

    def cikarma(self):
        self.yaz("-")

    def carpma(self):
        self.yaz("*")

    def bolme(self):
        self.yaz("/")

    def parantez(self, isaret):
        self.yaz(isaret)

    def temizle(self):
        self.ekran.clear()

    def sil(self):
        self.ekran.setText(self.ekran.text()[:-1])

    def esitlik(self):
        try:
            sonuc = eval(self.ekran.text(), {"__builtins__": {}}, {})
            if isinstance(sonuc, float) and sonuc.is_integer():
                sonuc = int(sonuc)
            self.ekran.setText(str(sonuc))
        except Exception:
            self.ekran.setText("Hata")


if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    Dialog = QtWidgets.QDialog()
    ui = Ui_Dialog()
    ui.setupUi(Dialog)
    Dialog.show()
    sys.exit(app.exec_())
