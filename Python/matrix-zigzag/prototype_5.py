from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication,QMessageBox,QTableWidget,QTableWidgetItem
from numpy import *
from random import *
M=array([int()]10*10)
def Remplir():
    n=int(w.a1.text())
    if not(2<n<10):
        QMessageBox.critical(w,"Erreur","2<n<10")
    elif(w.r1.isChecked()==False and w.r2.isChecked()==False and  w.r3.isChecked()==False ):
        QMessageBox.critical(w,"Erreur","Chois une methode")
    else:
        for i in range(1,n):
            for j in range(1,n):
                M[i,j]=randint(0,100)
        w.tw.setRowCount(0)
        for i in range(0,n): 
            w.tw.insertRow(i)
            for j in range(1,n):
                if i==0:
                    w.tw.setItem(i,j,QTableWidgetItem(j))
                else:
                    w.tw.setItem(i,j,QTableWidgetItem(M[i,j]))
        if w.r1.isChecked() :
            f1=open("croissant.txt","w")
            f1.write("Les lignes croissant :"+"\n")
            for i in range(1,n):
                j=1
                b=True
                while j<n and b :
                    if M[i,j]<M[i,j+1]:
                        j=j+1
                    else:
                        b=False 
                if b :
                    f1.write("ligne "+str(i)+"\n")
            f1.close()
                
        elif w.r2.isChecked() :
            f2=open("decroissant.txt","w")
            f2.write("Les lignes decroissant :"+"\n")
            for i in range(1,n):
                j=1
                b=True
                while j<n and b :
                    if M[i,j]>M[i,j+1]:
                        j=j+1
                    else:
                        b=False 
                if b :
                    f2.write("ligne "+str(i)+"\n")
            f2.close()
        else:
            f3=open("Zigzag.txt","w")
            f3.write("Les lignes Zigzag :"+"\n")
            for i in range(1,n):
                if M[i,1]>M[i,2]:
                    c="C"
                else:
                    c="D"
                j=2
                b=True
                while j<n and b :
                    if c=="C":
                        if M[i,j]<M[i,j+1]:
                            j=j+1
                            c="D"
                        else:
                            b=False 
                    else :
                        if M[i,j]>M[i,j+1]:
                            j=j+1
                            c="C"
                        else:
                            b=False
                if b :
                    f3.write("ligne "+str(i)+"\n")
            f3.close()


def affiche():
    if w.r1.isChecked():
        f1=open("croissant.txt","r")
        ch=f1.readline()
        while ch!="":
            w.lw.addItem(ch)
            ch=f1.readline()
        f1.close()
    elif w.r2.isChecked():
        f2=open("decroissant","r")
        ch=f2.readline()
        while ch!="":
            w.lw.addItem(ch)
            ch=f2.readline()
        f2.close()
    else :
        f3=open("Zigzag.txt","r")
        ch=f3.readline()
        while ch!="":
            w.lw.addItem(ch)
            ch=f3.readline()
            while ch!="":
                w.lw.addItem(ch)
                ch=f3.readline
        f3.close()
app = QApplication([])
w= loadUi ("matrice.ui")
w.show()
w.b1.clicked.connect (Remplir)
w.b2.clicked.connect (affiche)
app.exec_()