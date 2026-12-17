from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication,QMessageBox,QTableWidget,QTableWidgetItem

def ajouter():
    ch=w.a1.text()
    ch1=ch+"."
    b=True
    i=0
    while b and ch1!="" and i<=4:
        p=ch1.find(".")
        code=int(ch1[0:p])
        ch1=ch1[p+1:len(ch1)]
        if 0<=code<=255:
            i=i+1
        else :
            b=False
    if (b==False and i!=4):
        QMessageBox.critical(w,"erreur","Taper adresse IPV4 valider")
    else :
        f1=open("F_IPV4.txt","w")
        f1.write(ch+"\n")
        f1.close()


def affiche():
    w.lw.clear()
    f1=open("F_IPV4.txt","r")
    ch=f1.readline()
    while ch!="":
        w.lw.addItem(ch)
        ch=f1.readline()
    f1.close()

def convertir():
    f1=open("F_IPV4.txt","r")
    ch=f1.readline()
    i=0
    w.tw.setRowCount(0)
    while ch!="":
        w.tw.insertRow(i)
        cl=classe(ch)
        ip6=IPV6(ch)
        w.tw.setItem(i,0, QTableWidgetItem(ch))
        w.tw.setItem(i,1, QTableWidgetItem(cl))
        w.tw.setItem(i,2, QTableWidgetItem(ip6))
    f1.close()

def IPV6(ch):
    ch=ch+"."
    ch1=""
    for i in range (1,4):
        p=ch.find(".")
        res=ch[:p]
        ch=ch[p+1:]
        cnv=b10b16(int(res))
        ch1=ch1+cnv
    return (ch1[:(len(ch1)//2)+1]+":"+ch1[(len(ch1)//2)+1:])

def b10b16(x):
    code="0123456789ABCDEF"
    ch=""
    while x!=0:
        r=x%16
        ch=code[r]+ch
        x=x//16
    if ch=="":
        ch="0"
    return ch


def classe_domminante():
    ch=w.a1.text()
    ch1=classe(ch)
    w.a2.text(ch1)

def classe(ch):
    ch=ch+"."
    cnv=""
    while ch!="":
        p=ch.find(".")
        ch1=ch[:p]
        ch1=b10b2(int(ch1))
        ch=ch[p+1:]
        cnv=cnv+ch1
    i=1
    b=False
    c="0"
    while b==False and i<5:
        ver=cnv[:i]
        if c==ver:
            b=True
        else :
            c="1"+c
            i=i+1
    return chr(64+i)

def b10b2(x):
    ch=""
    while x!=0:
        r=x%2
        ch=str(r)+ch
        x=x//2
    if ch=="":
        ch="0"
    return ch

def effacer ():
    w.a1.clear()
    w.a2.clear()
    w.lw.clear()
    w.tw.setRowCount(0)

app = QApplication([])
w = loadUi ("ipv4_ipv6.ui")
w.show()
w.b1.clicked.connect (ajouter)
w.b2.clicked.connect (affiche)
w.b3.clicked.connect (convertir)
w.b4.clicked.connect (effacer)
w.b5.clicked.connect (w.close)
app.exec_()