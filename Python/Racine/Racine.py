from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication, QTableWidgetItem
from pickle import dump, load
from math import math
e={}
def ajout():
    ch=w.a1.Text()
    x=int(ch)
    if(ch==""):
        QMessageBox.critical(w,"Erreur","Veuillez saisir une valeur pour x")
    elif (not(2<=x or x<=200)):
        QMessageBox.critical(w,"Erreur","Veuillez saisir une valeur entre 2 et 200")
    else:
        f=open("Approchee.dat","wb")
        e["nb"]=x
        e["rc"]=apres(x)
        dump(e,f)
        f.close()
        QMessageBox.information(w,"Valider","Ajouter avec succ")
def apres(x):
    ch=str(math.sqrt(x))
    ch1="."
    p=ch1.find(ch)
    ch1=ch[0:p+6]
    return ch1
def Afficher():
    f=open("Approchee.dat","rb")
    fin=False
    w.tw.setRowCount(0)
    i=0
    while fin ==False:
        try:
            e=load(f)
            w.tw.insertRow(i)
            w.tw.setItem(i,0,QTableWidgetItem(e["nb"]))
            w.tw.setItem(i,1,QTableWidgetItem(e["rc"]))
            i=i+1
        except:
            fin=True
    f.close()
# Pg Principal
app = QApplication([])
w = loadUi("Interface_Racine.ui")
w.show()
w.b1.clicked.connect(ajout)
w.b2.clicked.connect(Afficher)
app.exec_()