from pickle import * 
e = {}
from random import *


def saise():
    n=int(input("n = "))
    while not (0<n or n<=5000):
        n=int(input("n = "))
    return n



def verif (ch):
    ch1=ch.upper()
    if (len(ch)==4) and (ch1.find("A") != -1) and  (ch1.find("E")  -1) and (ch1.find("U") != -1) and (ch1.find("A") != -1):
        return True
    else :
        return False 





def remplir(adr1,n):
    f1=open (adr1,"wb")
    for i in range (n):
        e["nomp"]=input("Nom et prenom :")
        e["tel"]=input("numero teliphone : ")
        e["sms"]=input("ton reponse :")
        if verif(e["sms"]):
            dump(e,f1)
    f1.close()



def transfert (adr1,adr2):
    f1=open(adr1,"rb")
    f2=open(adr2,"w")
    fin = False
    while fin==False:
        try:
            e=load(f1)
            if e["sms"].upper() == "EPAU":
                f2.write(e["nomp"]+" "+e["tel"]+" "+e["sms"]+"\n")
        except:
            fin=True
    f1.close()
    f2.close()


def calcul(ch):
    code="EPAU"
    nb=0
    for i in range(4):
        if ch[i]== code[i]:
            nb=nb+25
    return nb



def score(adr1,adr3):
    f1=open(adr1,"rb")
    f3=open(adr3,"w")
    fin = False
    while not fin==False:
        try:
            e=load(f1)
            x=calcul(e["sms"])
            f3.write(e["nomp"]+" "+e["tel"]+" "+str(x)+"\n")
        except:
            fin=True
    f1.close()
    f3.close()


def affiche(adr2):
    f2=open(adr2,"r")
    nb=0
    ch=f2.readline()
    while ch!="":
        nb=nb+1
        ch=f2.readline()
    p= randint(1,nb)
    f2.close()
    f2=open(adr2,"r")
    for i in range (p):
        ch=f2.readline()
    print("le gagnant est :"+ch)
    f2.close()


n=saise()
adr1="TeleJeux.dat"
remplir(adr1,n)
adr2="gangnant.txt"
transfert(adr1,adr2)
adr3="resultat.txt"
score(adr1,adr3)
affiche(adr2)