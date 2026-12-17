from pickle import *
from PyQt5.uic import *
from PyQt5.QtWidgets import*
from random import*
from array import array
e = {}
def ajout():
    ss = w.a1.text()
    if ss == "" or not ss.replace(" ", "").isalpha():
        QMessageBox.critical(w, "Attention", "nomp inc")
    elif w.cb1.currentText() == "saisir un statut":
        QMessageBox.critical(w, "Attention", "statut inc")
    elif not w.br1.isChecked() and not w.br2.isChecked():
        QMessageBox.critical(w, "Attention", "etat inc")
    else:
        e["nomp"] = ss
        e["statut"] = w.cb1.currentText()
        if w.br2.isChecked():
            e["etat"] = "Titulaire"
        else:
            e["etat"] = "contractuel"
        with open("employes.dat", "ab") as f:
            dump(e, f)
        QMessageBox.information(w, "ajout", "ajout avec succès")

def aff():
    w.tw.setRowCount(0)
    with open("employes.dat", "rb") as f:
        i = 0
        b=True
        try:
            while b==True:
                e = load(f)
                w.tw.insertRow(i)
                w.tw.setItem(i, 0, QTableWidgetItem(e.get("nomp", "")))
                w.tw.setItem(i, 1, QTableWidgetItem(e.get("statut", "")))
                w.tw.setItem(i, 2, QTableWidgetItem(e.get("etat", "")))
                i += 1
        except :
            b=False
    f.close()
def taille():
    f=open("employes.dat","rb")
    n=0
    fin=False
    while fin==False:
        try:
            e=load(f)
            n=n+1
        except:
            fin=True
    f.close()
    return n
def stat():
    w.lw.clear()
    f=open("employes.dat","rb")
    fin=False
    nb,nb1,p,nb3,nb2,s,p=0,0,0,0,0,0,0
    while not(fin):
        try:
            e=load(f)
            p=p+1
            if e["etat"]=="Titulaire" and e["statut"] == "ingenieur" :
                nb=nb+1
            elif e["etat"]=="contractuel" and e["statut"] == "ingenieur" :
                nb1=nb1+1
            elif e["etat"]=="contractuel" :
                nb2=nb2+1
            elif e["etat"]=="Titulaire" :
                nb3=nb3+1
        except:
            fin=True
    nb=nb+1
    nb1=nb1+1
    nb2=nb2+1
    nb3=nb3+1
    w.lw.addItem("*******Statistique********")
    w.lw.addItem("nombre employes titulaire ="+str(nb3)+" pourcentage="+str(nb3/p*100)+"%")
    w.lw.addItem("nombre employes contractuel ="+str(nb2)+" pourcentage="+str(nb2/p*100)+"%")
    w.lw.addItem("nombre ingenieur titulaire ="+str(nb)+" pourcentage="+str(nb/p*100)+"%")
    w.lw.addItem("nombre ingenieur contractuel ="+str(nb1)+" pourcentage="+str(nb1/p*100)+"%")
    f.close()
def mod1(ch):
    r = randint(0, len(ch) - 1)
    v = ch[r]
    return v
def mod2(ch):
    s=0
    for i in range(len(ch)-1):
        s += ord(ch[i])
        ch1=str(s)
        p=ch1[len(ch1)-1]
    return p
def mod4():
    w = "&_*#"
    r = randint(0, len(w) - 1)
    p = w[r]
    return p
def mod5(ch1):
    k=ch1[0]
    return k
def mod3(ch):
    s=0
    p=0
    for i in range(len(ch)-1):
        if "a"<=ch[i]<="z":
            p=p+1
        else:
            if p>s:
                s=p
                p=0
            else:
                p=0
    return p
def code():
    n = taille()
    ch5 = ""
    f = open("Employes.dat", "rb")
    f1 = open("CodeAc.txt", "w")
    for i in range(n):
        try:
            e = load(f)
            ch = e["nomp"]
            ch1 = e["statut"]
            g = mod3(ch)
            m = mod2(ch)
            z = mod1(ch)
            j = mod5(ch1)
            l = mod4()
            ch2 = str(z) + str(m) + str(g) + str(l) + str(j)
            ch5 += ch + "***" + ch1 + "***" + ch2 + "\n"
            f1.write(ch + "***" + ch1 + "***" + ch2 + "\n")
        except:
            pass
    f.close()
    f1.close()
    w.lw.addItem(ch5)
        
def len_mim(ch):
    s=0
    i=0
    if("a"<ch[i]<"z"):
        s=s+1
    else:
        i=i+1
    return(s)
    
    
app = QApplication([])
w = loadUi("employes.ui")
w.show()
w.b1.clicked.connect(ajout)
w.b1_3.clicked.connect(aff)
w.b5.clicked.connect(stat)
w.b4.clicked.connect(code)
app.exec()
