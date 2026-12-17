from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication,QMessageBox,QTableWidget,QTableWidgetItem
from pickle import *
e=dict()
def Ajout():
    n=w.a1.text()
    if n=="":
        QMessageBox.critical(w,"Erreur","saisie un nombre")
    elif not n.isdigit():
        QMessageBox.critical(w,"Erreur","saisie un entier")
    else:
        f1=open("Nombres.txt","a")
        f1.write(n+"
")
        f1.close()
        QMessageBox.information(w,"succes","ajouter avec succes")

def Play():
    adr=w.cb.currentText()
    w.lw.clear()
    if adr=="Affichage...?":
        QMessageBox.critical(w,"erreur","choisir un fichier")
    else:
        f1=open("Nombres.txt","r")
        if adr=="Pernicieux.txt":
            f2=open(adr,"w")
            ch=f1.readline()[:-1]
            while ch!="":
                b=2
                b2=b10bq(int(ch),b)
                s=0
                for i in range(len(b2)):
                    if b2[i]=="1":
                        s=s+1
                if premier(s):
                    f2.write("("+ch+")10=("+b2+")2 
")
                    w.lw.addItem("("+ch+")10=("+b2+")2")
                ch=f1.readline()[:-1]
            f2.close()
        elif adr=="Anacyclique.txt":
            f2=open(adr,"w")
            ch=f1.readline()[:-1]
            while ch!="":
                b=16
                b16=b10bq(int(ch),b)
                if verinv(ch,b16):
                    f2.write("("+ch+")10=("+b16+")16 
")
                    w.lw.addItem("("+ch+")10=("+b16+")16")
                ch=f1.readline()[:-1]
            f2.close()
        else:
            ch=f1.readline()[:-1]
            while ch!="":
                w.lw.addItem(ch)
                ch=f1.readline()[:-1]
        f1.close()
def verinv(ch,ch1):
    b=True
    i=0
    while i<len(ch) and b:
        if ch[i]==ch1[len(ch1)-1-i]:
            i=i+1
        else:
            b=False
    return b
def premier(x):
    b=True
    i=2
    while b and i<x//2:
        if x%i==0:
            b=False
        else:
            i=i+1
    return b
def b10bq(x,b):
    code="0123456789ABCDEF"
    ch=""
    while x!=0:
        r=x%b
        ch=code[r]+ch
        x=x//b
    return ch
def Affiche():
    f1=open("Nombres.txt","r")
    f2=open("FSucc.dat","wb")
    M=f1.readline()[:-1]
    N=f1.readline()[:-1]
    w.tw.setRowCount(0)
    i=0
    while M!="" and N!="":
        ch=M+N
        ch=tri(ch)
        if verif(ch):
            e["M"]=M
            e["N"]=N
            e["Ch"]=ch
            dump(e,f2)
            w.tw.insertRow(i)
            w.tw.setItem(i,0,QTableWidgetItem(e["M"]))
            w.tw.setItem(i,1,QTableWidgetItem(e["N"]))
            w.tw.setItem(i,2,QTableWidgetItem(e["Ch"]))
            i=i+1
        M=N
        N=f1.readline()[:-1]
    f1.close()
    f2.close()
def tri(ch):
    b=False
    while b==False:
        b=True
        for i in range(len(ch)-1):
            if ch[i]>ch[i+1]:
                ch=ch[:i]+ch[i+1]+ch[i]+ch[i+2:]
                b=False
    return ch
def verif(ch):
    b=True
    i=0
    while b and i<len(ch)-1:
        if int(ch[i])+1==int(ch[i+1]):
            i=i+1
        else:
            b=False
    return b
app = QApplication([])
w = loadUi ("Interface_Ar.ui")
w.show()
w.b1.clicked.connect (Ajout)
w.b2.clicked.connect (Play)
w.b3.clicked.connect (Affiche)
app.exec_()
