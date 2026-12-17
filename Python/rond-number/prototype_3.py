from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication,QMessageBox,QTableWidget,QTableWidgetItem
from pickle import * 
e={}

def test():
    n=w.a1.text()
    if (n=="" or n.isdigit()==False):
        QMessageBox.critical(w,"erreur","entrer un entier")
    else :
        f=open("rond.dat","wb")
        ch=b10b2(int(n))
        s0=0
        s1=0
        for i in range(len(ch)):
            if ch[i]=="0":
                s0=s0+1
            else:
                s1=s1+1
        e["nbr"]=int(n)
        e["conv"]=ch
        e["nbr1"]=s1
        e["nbr0"]=s0
        e["rond"]=s1==s0
        dump(e,f)
        f.close()
def b10b2(x):
    ch=""
    while x!=0:
        r=x%2
        ch=str(r)+ch
        x=x//2
    if ch=="":
        ch="0"
    return ch
def affiche():
    f=open("rond.dat","rb")
    w.tw1.setRowCount(0)
    i=0
    fin=False
    while fin==False:
        try:
            e=f.load()
            w.tw1.insertRow(i)
            w.tw1.setItem(i,0, QTableWidgetItem(e["nbr"]))
            w.tw1.setItem(i,1, QTableWidgetItem(e["conv"]))
            w.tw1.setItem(i,2, QTableWidgetItem(e["nbr1"]))
            w.tw1.setItem(i,3, QTableWidgetItem(e["nbr0"]))
            w.tw1.setItem(i,4, QTableWidgetItem(e["rond"]))
        except:
            fin=True
    f.close()

app = QApplication([])
w = loadUi ("Nom_Interface.ui")
w.show()
w.b1.clicked.connect (test)
w.b2.clicked.connect (affiche)
app.exec_()