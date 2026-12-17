from pickle import *
from numpy import *
from random import *
fiche = dict(id=str, nomp=str)
t = array([fiche] * 150)


def saisie ():
    n= int(input("n= "))
    while not (5<=n<=100):
        n= int(input("n= "))
    return n 



#isalpha()
def alpha (ch):
    i=0
    b=True
    while not (i<=len(ch)-1 and b):
        if "A"<=ch[i].upper()<="Z" or ch[i]==" ":
            i=i+1
        else:
            b=False
    return b



def remplir(n):
    for i in range (n):
        t[i]["id"]=str(input("Id = "))
        while not(len (t[i]["id"])==4 and t[i]["id"].isdecimal()):
            t[i]["id"]=str(input("Id = "))
        t[i]["nomp"]=input("nomp : ")
        while not (alpha (t[i]["nomp"])):
            t[i]["nomp"]=input("nomp : ")
 



def tri(t,n):
    p=randint(0,3)
    b=False
    while not (b==False):
        b=False
        for i in range (n-1):
            if t[i+1]["nomp"][p]< t[i]["nomp"][p]:
                aux=t[i]
                t[i]=t[i+1]
                t[i+1]=aux
                b=True
    


def transfert(adr1,t,n):
    f1=open(adr1,"w")
    for i in range (n):
        if (i%4)!=3:
            f1.write(t[i]["id"]+" ")
        else:
            f1.write(t[i]["id"]+"\n")
    f1.close()



def affiche(adr1):
    f1=open(adr1,"r")
    ch=f1.read()
    print(ch)





#P.P
n=saisie()
t=remplir(n)
tri(t,n)
adr1="DispoSal.txt"
transfert(adr1,t,n)
affiche(adr1)
