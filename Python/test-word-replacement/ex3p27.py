from numpy import *
def affiche():
    w.lw1.clear()
    f=open("phrases.txt","r")    
    ch=f.read()
    w.lw1.addItem(ch)
    f.close()   
def alpha(ch):
    if ch=="":
        return True
    elif "A"<=ch[0].upper()<="Z":
        return alpha (ch[1,len(ch)])
    else:
        return False
def remplacer():
    w.lw2.clear()
    f=open("phrases.txt","r")    
    ch=f.read()
    mot1=w.a1.text()
    mot2=w.a2.text()
    if alpha(mot1)==False and alpha(mot2)==False:
        QMessageBox.critical(w,"Erreur","Veuillez saisir toutes les informations")
    while ch.find(mot1):
        p=ch.find(mot1)
        ch=ch[0:p]+mot2+ch[p+1:len(ch)]
    w.lw2.addItem(ch)
    f.close()
def taille():
    f=open("phrases.txt","r")
    n=0
    ch=f.readline()
    while ch!="":
        ch=f.readline()
        n=n+1 
    f.close()
    return(n)
def deplacer():
    w.lw3.clear()
    n=taille()
    t=array([]*n)
    p=w.a3.text()
    q=w.a4.text()
    if not (p<q and q<n and p<0):
        QMessageBox.critical(w,"Erreur","Veuillez saisir toutes les informations")
    f=open("phrases.txt","r")
    for i in range (n):
        t[i]=f.readline()
    for i in range (p):
        if i == p-1 :
            t[i],t[q]=t[q],t[i]
    for i in range (n):
        ch=t[i]
        w.lw3.addItem(ch)        
    f.close()
    






#P.P
app = QApplication([])
w=loadUi("ex3p27.ui")
w.show()

w.b1.clicked.connect(affiche)
w.b2.clicked.connect(remplacer)
w.b3.clicked.connect(deplacer)