from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication,QMessageBox,QTableWidget,QTableWidgetItem
from random import *
from array import *
t=array([])*4
def ajout():
    n=int(w.a1.text())
    if n<1:
        QMessageBox.critical(w,"Erreur","N>0")
    else:
        w.lw1.clear()
        f=open("nombre.txt","w")
        i=0
        while i<n:
            a=randint(10,99)
            f.write(str(a)+"\n")
            i=i+1
        f.close()
        f=open("nombre.txt","r")
        for i in range(3):
            ch=f.readline()
            w.lw1.addItem(ch)
        f.close()
        QMessageBox.information(w,"Validation","remplir avec succés")
        
def affiche():
    if ((w.r1.isChecked()==False and w.r2.isChecked()==False) or(w.r1.isChecked()==True and w.r2.isChecked()==True)):
        QMessageBox.critical(w,"Erreur","il faut choisir un ordre de tri")
    elif(w.r1.isChecked()):
        f=open("nombre.txt","r")
        for i in range(3):
            t[i]=f.readline()
        f.close()
        b=True
        while b :
            b=False
            for i in range (2):
                if t[i]>t[i+1]:
                    t[i],t[i+1]=t[i+1],t[i]
                    b=True
        for i in range(3):
            w.lw.addItem(t[i])
    else :
        f=open("nombre.txt","r")
        for i in range(3):
            t[i]=f.readline()
        f.close()
        b=True
        while b :
            b=False
            for i in range (2):
                if t[i]<t[i+1]:
                    t[i],t[i+1]=t[i+1],t[i]
                    b=True
        for i in range(3):
            w.lw.addItem(t[i])



app= QApplication([])
w = loadUi ("tri.ui")
w.show()
w.b1.clicked.connect (ajout)
w.b2.clicked.connect (affiche)
app.exec_()