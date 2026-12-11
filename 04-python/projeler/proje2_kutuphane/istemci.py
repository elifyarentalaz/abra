import sys
import json
import zmq
from PyQt5.QtWidgets import *


class Pencere(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Kutuphane")
        self.resize(700, 550)

        context = zmq.Context()
        self.socket = context.socket(zmq.REQ)
        self.socket.connect("tcp://localhost:7342")

        layout = QVBoxLayout()

        arama = QHBoxLayout()
        self.arama_kutu = QLineEdit()
        self.arama_kutu.setPlaceholderText("Kitap adi veya yazar")
        ara_buton = QPushButton("Ara")
        ara_buton.clicked.connect(self.ara)
        listele_buton = QPushButton("Listele")
        listele_buton.clicked.connect(self.listele)
        arama.addWidget(self.arama_kutu)
        arama.addWidget(ara_buton)
        arama.addWidget(listele_buton)
        layout.addLayout(arama)

        self.tablo = QTableWidget()
        self.tablo.setColumnCount(4)
        self.tablo.setHorizontalHeaderLabels(["ISBN", "Kitap Adi", "Yazar", "Adet"])
        layout.addWidget(self.tablo)

        layout.addWidget(QLabel("Kitap Ekle"))
        ekle = QHBoxLayout()
        self.ad = QLineEdit()
        self.ad.setPlaceholderText("Kitap adi")
        self.yazar = QLineEdit()
        self.yazar.setPlaceholderText("Yazar")
        self.isbn = QLineEdit()
        self.isbn.setPlaceholderText("ISBN")
        self.adet = QLineEdit()
        self.adet.setPlaceholderText("Adet")
        ekle_buton = QPushButton("Ekle")
        ekle_buton.clicked.connect(self.ekle)
        ekle.addWidget(self.ad)
        ekle.addWidget(self.yazar)
        ekle.addWidget(self.isbn)
        ekle.addWidget(self.adet)
        ekle.addWidget(ekle_buton)
        layout.addLayout(ekle)

        layout.addWidget(QLabel("Odunc Al / Iade Et"))
        odunc = QHBoxLayout()
        self.odunc_isbn = QLineEdit()
        self.odunc_isbn.setPlaceholderText("ISBN")
        self.kisi = QLineEdit()
        self.kisi.setPlaceholderText("Kisi adi")
        odunc_buton = QPushButton("Odunc Al")
        odunc_buton.clicked.connect(self.odunc_al)
        iade_buton = QPushButton("Iade Et")
        iade_buton.clicked.connect(self.iade_et)
        odunc.addWidget(self.odunc_isbn)
        odunc.addWidget(self.kisi)
        odunc.addWidget(odunc_buton)
        odunc.addWidget(iade_buton)
        layout.addLayout(odunc)

        self.setLayout(layout)
        self.listele()

    def gonder(self, istek):
        self.socket.send_string(json.dumps(istek))
        return json.loads(self.socket.recv_string())

    def mesaj_goster(self, cevap):
        if cevap["durum"]:
            QMessageBox.information(self, "Bilgi", cevap["mesaj"])
        else:
            QMessageBox.warning(self, "Hata", cevap["mesaj"])

    def tabloya_yaz(self, kitaplar):
        self.tablo.setRowCount(len(kitaplar))
        for i in range(len(kitaplar)):
            self.tablo.setItem(i, 0, QTableWidgetItem(kitaplar[i]["isbn"]))
            self.tablo.setItem(i, 1, QTableWidgetItem(kitaplar[i]["ad"]))
            self.tablo.setItem(i, 2, QTableWidgetItem(kitaplar[i]["yazar"]))
            self.tablo.setItem(i, 3, QTableWidgetItem(str(kitaplar[i]["adet"])))

    def listele(self):
        cevap = self.gonder({"islem": "listele"})
        self.tabloya_yaz(cevap["kitaplar"])

    def ara(self):
        cevap = self.gonder({"islem": "ara", "kelime": self.arama_kutu.text()})
        if cevap["durum"]:
            self.tabloya_yaz(cevap["kitaplar"])
        else:
            self.mesaj_goster(cevap)

    def ekle(self):
        istek = {"islem": "ekle", "ad": self.ad.text(), "yazar": self.yazar.text(),
                 "isbn": self.isbn.text(), "adet": self.adet.text()}
        cevap = self.gonder(istek)
        self.mesaj_goster(cevap)
        self.listele()

    def odunc_al(self):
        cevap = self.gonder({"islem": "odunc", "isbn": self.odunc_isbn.text(), "kisi": self.kisi.text()})
        self.mesaj_goster(cevap)
        self.listele()

    def iade_et(self):
        cevap = self.gonder({"islem": "iade", "isbn": self.odunc_isbn.text(), "kisi": self.kisi.text()})
        self.mesaj_goster(cevap)
        self.listele()


app = QApplication(sys.argv)
pencere = Pencere()
pencere.show()
sys.exit(app.exec_())
