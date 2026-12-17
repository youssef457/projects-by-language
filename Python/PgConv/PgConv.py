from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication,QMessageBox,QTableWidget,QTableWidgetItem
from pickle import *
e=dict()
def Ajouter():
    n=w.a1.text()
    ba=w.cb.currentText()
    if n=="":
        QMessageBox.critical(w,"erreur","saisie nombre")      
    elif len(n)>10:
        QMessageBox.critical(w,"erreur","saisie entier maximum 10 caracteres")
    elif not verif(n,int(ba)):
        QMessageBox.critical(w,"erreur","saisie entier n compatible avec sa base choisie")
    else:
        e["Nbr"]=n
        e["Ba"]=int(ba)
        f1=open("nombre.dat","ab")
        dump(e,f1)
        f1.close() 
        QMessageBox.information(w,"succes","Ajouter avec succes")
def verif(ch,ba):
    code="0123456789ABCDEF"
    code=code[:ba]
    i=0
    test=True
    while test and i<len(ch):
        if code.find(ch[i])==-1:
            test=False
        else:
            i=i+1
    return test
def Aff_nombre():
    f1=open("nombre.dat","rb")
    w.tw.setRowCount(0)
    i=0
    fin=False
    while fin==False:
        try:
            e=load(f1)
            w.tw.insertRow(i)
            w.tw.setItem(i,0, QTableWidgetItem(e["Nbr"]))
            w.tw.setItem(i,1, QTableWidgetItem(str(e["Ba"])))
            i=i+1
        except:
            fin=True
    f1.close()

def Convertir():
    w.lw.clear()
    f1=open("nombre.dat","rb")
    f2=open("Resultat.txt","w")
    fin=False
    while fin==False:
        try:
            e=load(f1)
            ch=bqb10(e["Nbr"],e["Ba"])
            ch1="("+e["Nbr"]+")"+str(e["Ba"])+"=("+ch+")10"
            w.lw.addItem(ch1)
            f2.write(ch1+"
")
        except:
            fin=True
    f1.close()
    f2.close()


def bqb10(ch,ba):
    s=0
    puis=1
    for i in range(len(ch)-1,-1,-1):
        s=s+int(ch[i])*puis
        puis=puis*ba
    return str(s)


app = QApplication([])
w = loadUi ("InterConv.ui")
w.show()
w.b1.clicked.connect (Ajouter)
w.b2.clicked.connect (Aff_nombre)
w.b3.clicked.connect (Convertir)
app.exec_()
