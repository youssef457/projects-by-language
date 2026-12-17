from PyQt5.uic import * 
from PyQt5.QtWidgets import *
from pickle import *
def ajouter():
    codeP = str(w.l1.text())
    NomP = str(w.l2.text())
    TypeP = str(w.cb1.currentText())
    Prix = str(w.l3.text())
    if ( codeP.isdecimal() == False or len(codeP) != 6):
        QMessageBox.critical(w,"Erreur","Code Produit Invalid")
    elif alpha(NomP) == False:
        QMessageBox.critical(w,"Erreur","Nom Produit Invalid")
    elif( int(Prix) <=0 ):
        QMessageBox.critical(w,"Erreur","Prix Invalid")
    else:
        f1 = open('ProBoycots.dat',"ab")
        e = dict()
        e['codeP'] = codeP
        e['NomP'] = NomP
        e['TypeP'] = TypeP
        e['Prix'] = Prix
        dump(e,f1)
        QMessageBox.information(w,"validation","Ajout Produit avec succes")
        f1.close()
def alpha(ch):
    b = True
    i = 0
    while i < len(ch) and b == True  :
        if ("A" <= ch[i].upper() <= "Z") or ("0" <= ch[i] <= "9" ) or (ch[i] == " "):
            i = i+1
        else:
            b = False
    return(b)
def Aff_boycotts():
    w.tw.setRowCount(0)
    f1 = open('ProBoycots.dat',"rb")
    n = taille()
    for i in range(0,n):
        w.tw.insertRow(i)
        e = load(f1)
        w.tw.setItem(i, 0, QTableWidgetItem(e['codeP']))
        w.tw.setItem(i, 1, QTableWidgetItem(e['NomP']))
        w.tw.setItem(i, 2, QTableWidgetItem(e['TypeP']))
        w.tw.setItem(i, 3, QTableWidgetItem(e['Prix']))
    f1.close()
def taille():
    f1 = open('ProBoycots.dat',"rb")
    n = 0
    b = True
    while b :
        try:
            e = load(f1)
            n = n + 1
        except:
            b = False
    return(n)
def Aff_pays():
    f1 = open("Pays.txt",'r')
    n = tailletxt()
    t = [str()]*n
    for i in range(0,n):
        ch =f1.readline()
        t[i]= ch[:-1]
    b = False
    while b == False:
        b = True
        for i in range(0,n-1):
            ch1 = t[i]
            ch2 = t[i+1]
            n1 = ch1[ch1.find('#')+1:]
            n2 = ch2[ch2.find('#')+1:]
            if int(n1) < int(n2) :
                aux = t[i]
                t[i] = t[i+1]
                t[i+1] = aux
                b = False
    w.lw.clear()
    for i in range(0,n):
        w.lw.addItem(t[i])
    f1.close()
def tailletxt():
    f1 = open('Pays.txt',"r")
    n = 0
    ch = f1.readline()
    while ch != "" :
        try:
            n = n + 1
            ch = f1.readline()
        except:
            b = False
    f1.close()
    return(n) 
def Perte():
    nb=0
    f1 = open('Pays.txt','r')
    t = [str()]*6
    for i in range(0,5):
        ch =f1.readline()
        t[i]= ch[:-1]
    pay = str(w.cb2.currentText())
    if (w.r1.isChecked() == True ):
        mois = 3
    elif(w.r2.isChecked() == True ):
        mois = 6
    else:
        mois = 9
    if pay =="Choisir un pays":
       QMessageBox.critical(w,"Erreur","Code Produit Invalid") 
    else:
        for i in range(0,5):
            ch1 = t[i]
            n1 = ch1[:ch1.find('#')]
            if n1 == pay : 
                nb =int(ch1[ch1.find('#')+1:])*mois
        w.res.setText(str(nb))
    f1.close()
def clear():
    w.l1.clear()
    w.l2.clear()
    w.l3.clear()
    w.lw.clear()
    w.tw.setRowCount(0)
        
app = QApplication([])
w = loadUi('Inter_boycotts.ui')
w.show()
w.b1.clicked.connect(ajouter)
w.b4.clicked.connect(Aff_boycotts)
w.b5.clicked.connect(Aff_pays)
w.b3.clicked.connect(Perte)
w.b2.clicked.connect(clear)
app.exec()