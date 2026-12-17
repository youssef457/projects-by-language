from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QApplication,QMessageBox,QTableWidget,QTableWidgetItem
from numpy import * 
ta=array[int()*100]
tb=array[int()*100]
def russe():
    a=w.a1.text()
    b=w.a2.text()
    if (a.isdigital()==False or b.isdigital()==False):
        QMessageBox.critical(w,"Erreur","a est b deux nembre entiers")
    else:
        w.lw1.clear()
        w.lw2.clear()
        i=1
        a=int(a)
        b=int(b)
        ta[0]=a
        tb[0]=b
        while a!=1:
            a=a//2
            b=b%2
            ta[i]=a
            tb[i]=b
            i=i+1
        ch=str(a)+"x"+str(b)+"="
        for j in range(i-1):
            w.lw1.addItem(str(ta[j]))
            w.lw2.addItem(str(tb[j]))
            if ta[j]%2==1 and j!=0:
                ch=ch+str(tb[j])+"+"
        ch=ch[:len(ch)-1]+str(a*b)
        w.aff.setText(ch)
app = QApplication([])
w = loadUi ("mult.ui")
w.show()
w.b1.clicked.connect (russe)
app.exec_()