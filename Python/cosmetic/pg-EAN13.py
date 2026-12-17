from PyQt5.uic import *
from PyQt5.QtWidgets import *
from pickle import *
from numpy import array

def play():
    np = w.a1.text()
    code = w.a2.text()
    if(np=="" or alphanum(np)==False):
        QMessageBox.critical(w,"erreur","verifier nom produit")
    elif(len(code)!=13 or code.isdecimal()==False):
        QMessageBox.critical(w,"erreur","verifier code")
    elif(w.r1.isChecked()==False and w.r2.isChecked()==False):
        QMessageBox.critical(w,"erreur","choisir origine")
    elif(w.cb.currentText()=="saisir un type"):
        QMessageBox.critical(w,"erreur","choisir type produit")
    else:
        e = dict()
        f  = open ("produit.dat","ab")
        e["nom"] = np
        e["code"] = code
        if(w.r1.isChecked()):
            e["origine"]="local"
        else:
            e["origine"]="importé"
        e["type"]=w.cb.currentText()
        dump(e,f)
        QMessageBox.information(w,'Info',"Ajout d'un produit avec succe") 
        f.close()
    
def alphanum(ch):
    i=0
    b=True
    while(i<len(ch) and b):
        if("A"<=ch[i].upper()<="Z" or ch[i]==" " or 1<int(ch[i])<9):
            i=i+1
        else:
            b=False
    return(b)

def affiche():
    w.tw.setRowCount(0)
    f  = open ("produit.dat","rb")
    i = 0
    fin = True
    while fin == True:
        try:
            e = load(f)
            w.tw.insertRow(i)
            w.tw.setItem(i, 0, QTableWidgetItem(e['nom']))
            w.tw.setItem(i, 1, QTableWidgetItem(e['code']))
            w.tw.setItem(i, 2, QTableWidgetItem(e['origine']))
            w.tw.setItem(i, 3, QTableWidgetItem((e['type'])))            
            i = i + 1
        except:
            fin = False
    f.close()
    
def authentique():
    n = taille()
    f  = open ("produit.dat","rb")
    w.lw.clear() 
    for i in range(n):
        e = load(f)
        if auth(e["code"]):
            ch=e["nom"]+" # "+e["code"]+" # "+e["origine"]+ " # "+e["type"]
            w.lw.addItem(ch)
    f.close()
def taille():
    f=open("produit.dat","rb")
    n=0
    fin=False
    while fin==False :
        try:
            e=load(f)
            n=n+1
        except:
            fin=True
    f.close()
    return(n)
 
def auth(ch):
    cc=ch[len(ch)-1]
    q=ch[:len(ch)-1]
    s=0
    for i in range(len(q)):
        if(i % 2 == 0):
            s=s+int(ch[i])
        else:
            s=s+(int(ch[i])*3)
    p=10-(s % 10)
    return(p==int(cc))

def classement_pays():
    n = taille()
    f=open("produit.dat","rb")
    t=array([{}]*n)
    for i in range(n):
        t[i]=load(f)
    f.close()
    b=True
    while b==True :
        b=False
        for i in range(0,n-1):
            if(t[i]["code"][:2]>t[i+1]["code"][:2]):
                aux=t[i]
                t[i]=t[i+1]
                t[i+1]=aux
                b=True
    w.tw.clear()
    w.tw.setRowCount(0)
    for i in range(0,n):
        w.tw.insertRow(i)
        w.tw.setItem(i,0,QTableWidgetItem(t[i]["nom"]))
        w.tw.setItem(i,1,QTableWidgetItem(t[i]["code"]))
        w.tw.setItem(i,2,QTableWidgetItem(t[i]["origine"]))
        w.tw.setItem(i,3,QTableWidgetItem(t[i]["type"]))

def Imitation():
    n = taille()
    f1  = open ("produit.dat","rb")
    f2=open("Imitation.txt","w")
    w.lw.clear() 
    for i in range(n):
        e = load(f1)
        if auth(e["code"])==False:
            ch=e["nom"]+" # "+e["code"]+" # "+e["origine"]+ " # "+e["type"]
            f2.write(ch+"\n")
            w.lw.addItem(ch)
    f1.close()
    f2.close()
    
def clear():
    w.a1.clear()
    w.a2.clear()
    w.tw.setRowCount(0)
    w.lw.clear() 
    
app=QApplication([])
w=loadUi("Interface_EAN13.ui")
w.show()
w.b1.clicked.connect(play)
w.b2.clicked.connect(clear)
w.b3.clicked.connect(affiche)
w.b4.clicked.connect(classement_pays)
w.b5.clicked.connect(authentique)
w.b6.clicked.connect(Imitation)
app.exec_()