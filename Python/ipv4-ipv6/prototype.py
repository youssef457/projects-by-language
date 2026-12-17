from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication,QMessageBox,QTableWidget,QTableWidgetItem



app = QApplication([])
form = loadUi ("Nom_Interface.ui")
form.show()
form.Nom_Bouton1.clicked.connect (Nom_Module)
form.Nom_Bouton2.clicked.connect (Nom_Module)
app.exec_()