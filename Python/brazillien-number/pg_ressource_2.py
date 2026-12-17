from pickle import dump, load
from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication, QTableWidgetItem


# Pg Principal
app = QApplication([])
w = loadUi("Inter_Brésilien.ui")
w.show()
w.b1.clicked.connect(Ajout)
w.b2.clicked.connect(AfficheNbr)
w.b3.clicked.connect(Genre)
w.b4.clicked.connect(AfficheSuc)
app.exec_()