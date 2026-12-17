from numpy import *
def affiche ():
    w.lw1.clear()
    n=w.a1.text()
    w.a1.setfocus
    f1=open("sourse.txt","r")
    if 3<=n<=15:
        QMessageBox.critical(w,"Erreur","Veuillez saisir toutes les informations")
    ch=f1.read()
    w.lw1.setItem(ch)
    f1.close()
def matrice():
    w.tw1.clear()
    f1=open("sourse.txt","r")
    n=w.a1.text()
    w.tw1.setRowCount(0)
    for i in range (n):
        w.tw1.insertRow(i)
        ch=f1.readline()
        while len(ch)<n :
            ch=0+ch
        if len(ch)>n:
            ch=ch[0,n]
        for j in range(n):
            w.tw1.setItem(i,j,QTableWidgetItem(ch[j]))
    f1.close()
def trie():
    w.tw2.clear()
    n=w.a1.text()
    M= array (n *n)
    f1=open("sourse.txt","r")
    for i in range(n):
        ch=f1.readline()
        for j in range (n):
            M[i,j]=ch[j]
    for i in range (n):
        b=True
        while b:
            b=False
            for i in range (n-1):
                if M[i,j]<M[i,j+1]:
                    M[i,j],M[i,j+1]=M[i,j+1],M[i,j]
                    b=False
    w.tw2.setRowCount(0)
    for i in range (n):
        w.tw2.insertRow(i)
        for j in range(n):
            w.tw2.setItem(i,j,QTableWidgetItem(M[i,j]))
def transfert (M):
    w.lw2.clear()
    n=w.a1.text()
    f2=open("MatColon.txt","w")
    ch=""
    for j in range(n):
        for i in range (n):
            ch=ch+M[i,j]
        f2.write(ch+"\n")
    f2.close()
    f2=open("MatColon.txt","r")
    for i in range (n):
        ch=f2.readline()
        w.lw2.addItem(ch)
    f2.close()




#P.P
app = QApplication([])
w=loadUi("ex17p46.ui")
w.show()

w.b1.clicked.connect(matrice)
w.b2.clicked.connect(trie)
w.b3.clicked.connect(affiche)
w.b3.clicked.connect(transfert)