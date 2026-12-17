from pickle import dump, load
from PyQt5.uic import *
from PyQt5.QtWidgets import *
e={}
def Ajouter():
    
    ch=w.a1.text()
    base=w.cb.currentText()
    c="0123456789ABCDEF"
    code=c[0:int(base)]
    b=True
    i=0
    while b and i<len(ch):
        if code.find(ch[i])==-1:
            b=False
        else:
            i=i+1
    if b and len(ch)<=10:
        f1=open("Nombre.dat","wb")
        e["nombre"]=ch
        e["base"]=int(base)
        dump(e,f1)
        f1.close()
        QMessageBox.information(w,"Validation","Ajout succer")
    else:
        QMessageBox.critical(w,"Erreur","verif votre formation")
    
def Aff_nombre():
    f1=open("Nombre.dat","rb")
    w.tw.setRowCount(0)
    i=0
    fin=False
    while fin==False:
        try:
            e=load(f1)
            w.tw.insertRow(i)
            w.tw.setItem(i,0, QTableWidgetItem(e["nombre"]))
            w.tw.setItem(i,1, QTableWidgetItem(e["base"]))
            i=i+1
        except:
            fin=True
    f1.close()
def Convertir():
    f1=open("Nombre.dat","rb")
    f2=open("resultat.txt","w")
    fin=False
    while fin==False:
        try:
            e=load(f1)
            if e["base"]==10:
                ch="("+e["nombre"]+")10"
            else:
                ch=bqb10(e["nombre"],e["base"])
            w.lw.addItem(ch)
            f2.write(ch +"\n")
        except:
            fin=True
    f1.close()
    f2.close()
def bqb10(ch,b):
    code="123456789ABCDEF"
    p=1
    s=0
    for i in range (len(ch)-1,0,-1):
        r=ch[i].find(code)
        s=s+r*p
        p=p*b
    ch1="("+ch+")"+str(b)+"=("+str(s)+")10"
    return ch1


# Pg Principal
app = QApplication([])
w = loadUi("Inter_Conv.ui")
w.show()
w.b1.clicked.connect(Ajouter)
w.b2.clicked.connect(Aff_nombre)
w.b3.clicked.connect(Convertir)
app.exec_()