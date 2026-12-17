from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication, QTableWidgetItem
from pickle import dump, load
e={}
def ajout():
    id=w.a1.Text()
    nt=w.a2.Text()
    ville=w.cb.currentText()
    if(id=="" or nt==""):
        QMessageBox.critical(w,"erreur","saisir toutes les information")
    elif (alphanum(id)==False and len(id)>10):
        QMessageBox.critical(w,"erreur","verifier id")
    elif(len(nt)!=8 and nt.isdegit()==False):
        QMessageBox.critical(w,"erreur","verifier numero taliphone")
    elif(w.r1.isChecked()==False and w.r2.isChecked()==False):
        QMessageBox.critical(w,"erreur","verifier genre")
    else:
        f=open("Clients.dat","wb")
        e["id"]=id
        e["numt"]=nt
        if w.r1.isChecked():
            e["g"]="Masculin"
        else:
            e["g"]="Féminin"
        e["ville"]=w.cb.currentText()
        if w.etat.isChecked():
            e["et"]="Inscrit"
        else:
            e["et"]="Non Inscrit"
        dump(e,f)
        f.close()
        QMessageBox.information(w,"Valid","ajouter succ")
def alphanum(ch):
    b=True
    i=0
    while i<len(ch) and b :
        if "A"<=ch[i].upper()<="Z" or "1"<=ch<="9":
            i=i+1
        else:
            b=False
    return b
def affclient():
    f=open("Clients.dat","rb")
    w.tw.setRowCount(0)
    i=0
    fin=False
    while fin==False:
        try:
            e=load(f)
            w.tw.insertRow(i)
            w.tw.setItem(i,0, QTableWidgetItem(e["id"]))
            w.tw.setItem(i,1, QTableWidgetItem(e["numt"]))
            w.tw.setItem(i,2, QTableWidgetItem(e["g"]))
            w.tw.setItem(i,3, QTableWidgetItem(e["ville"]))
            w.tw.setItem(i,4, QTableWidgetItem(e["et"]))
            i=i+1
        except:
            fin=True
    f.close()
def affchance():
    f2=open("Chance.txt","r")
    ch=f2.readline()
    while ch!='':
        w.lw1.addItem(ch)
        ch=f2.readline()
    f2.close()
def affgagnants():
    f1=open("Clients.dat","rb")
    f2=open("Chance.txt","r")
    w.lw2.addItem("Les client gagnants sont :")
    ch1=""
    ch=f2.readline()
    while ch!='':
        ch1=ch1+ch+"#"
        ch=f2.readline()
    f2.close()
    ch=ch1[0:len(ch1)-1]
    fin=False
    while fin==False:
        try:
            e=load(f1)
            s=summ(e["numt"])
            if s.find(ch):
                w.lw2.addItem("Identiant:"+e["id"]+"- N° Téléphone :"+e["numt"])
        except:
            fin=True
    f1.close()
def summ(ch):
    s=0
    for i in range (0,len(ch)):
        s=s+int(ch[i])
    while s>10:
        ch=str(s)
        s=0
        for i in range (0,len(ch)):
            s=s+int(ch[i])
    return s

# Pg Principal
app = QApplication([])
w = loadUi("Interface_Prototype.ui")
w.show()
w.b1.clicked.connect(ajout)
w.b2.clicked.connect(affclient)
w.b3.clicked.connect(affchance)
w.b4.clicked.connect(affgagnants)
app.exec_()
