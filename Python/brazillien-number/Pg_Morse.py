from pickle import dump, load
from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication, QTableWidgetItem
from numpy import *
t=array([str]*100)
e=dict()
def Ajout():
    ch=w.a1.Text()
    if ch=="" and ch.isdigit()==False:
        QMessageBox.critical(w,"Erreur 404","verifier votre nombre")
    else:
        f1=open("Nombres.txt","w")
        f1.write(ch+"\n")
        QMessageBox.information(w,"Succes","Ajouter avec succes")
        f1.close()
def AfficheNbr():
    f1=open("Nombres.txt","r")
    ch=f1.readline()
    while ch!="":
        w.lw.addItem(ch)
        ch=f1.readline()
    f1.close()
def genre():
    f1=open("Nombres.txt","r")
    ch=f1.readline()
    w.tw.setRowCount(0)
    i=0
    while ch!="":
        x=int(ch)
        base=2
        b=False
        if x<18:
            d=x-2
        else:
            d=16
        while(b==False and base<=d ):
            ch1=b10bq(x,base)
            if verif_br(ch1)==True:
                b=True
            else:
                base=base+1
        if b :
            f2=open("F_Brésilien.dat","wb")
            e["N"]=x
            e["b"]=base
            e["Rep"]=ch1
            w.tw.insertRow(i)
            w.tw.setItem(i,0,str(e["N"]))
            w.tw.setItem(i,1,str(e["b"]))
            w.tw.setItem(i,2,e["Rep"])
            dump(e,f2)
            f2.close()
def b10bq(x,b):
    code="0123456789ABCDEF"
    ch=""
    while x!=0:
        r=x%b
        ch=code[r]+ch
        x=x//b
    if ch=="":
        ch="0"
    return ch
def verif_br(ch):
    b=True
    i=1
    while b and i<len(ch):
        if ch[0]==ch[i]:
            i=i+1
        else:
            b=False
    return b
def AfficheSuc():
    n=0
    f1=open("Nombres.txt","r")
    ch=f1.readline()
    while ch!="":
        w.lw.addItem(ch)
        t[n]=f1.readline()
        n=n+1
    f1.close()
    for i in range (1,n+1):
        ch=t[i-1]+t[i]
        if parfaite(ch):
            w.lw.addItem("M=",t[i-1]+",N= "+t[i]+" , ch="+ch +"les chifres ch forment une succession parfait")
def parfaite(ch):
    b=False
    while b==False:
        b=True
        for i in range (1,len(ch)):
            if ch[i-1]>ch[i]:
                ch=ch[0:i]+ch[i]+ch[i-1]+ch[i+1:len(ch)]
                b=False
    c=ch[0]
    par=True
    i=1
    while par and i<len(ch):
        if int(c)+1==int(ch[i]):
            c=ch[i]
            i=i+1
        else:
            par=False
    return par



# Pg Principal
app = QApplication([])
w = loadUi("Inter_Brésilien.ui")
w.show()
w.b1.clicked.connect(Ajout)
w.b2.clicked.connect(AfficheNbr)
w.b3.clicked.connect(genre)
w.b4.clicked.connect(AfficheSuc)
app.exec_()