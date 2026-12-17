from PyQt5.QtWidgets import *
from PyQt5.uic import *
from pickle import dump,load
e={}
def ajout():
    x=w.a1.text()
    if(x=="" or x.isdigital()==False):
        QMessageBox.critical(w,"Erreur","entre un numbre")
    else:
        f1=open("nombre.dat","rb")
        e["nombre"]=int(x)
        e["Mersenne"]=verif(int(x))
        dump(e,f1)
        f1.close()
def verif(x):
    ch=""
    while x!=0:
        r=x%2
        x=x//2
        ch=str(r)+ch
    if ch=="":
        ch="0"
    b=True
    i=0
    while i<len(ch) and b :
        if ch[i]=="1":
            i=i+1
        else:
            b=False
    return b

def affclient():
    f1=open("nombre.dat","rb")
    b=True
    w.tw.setRowCount(0)
    i=0
    while b :
        try:
            e=load(f1)
            w.tw.insertRow(i)
            w.tw.setItem(i,0,QTableWidgetItem(e["nombre"]))
            w.tw.setItem(i,1,QTableWidgetItem(e["Mersenne"]))
            i=i+1
        except:
            b=False

#----------------------------------------------Exploitation de l'interface graphique-------------
app=QApplication([])
w=loadUi("zigzag.ui")
w.show()
w.b2.clicked.connect(ajout)
w.b1.clicked.connect(affclient)
app.exec_()