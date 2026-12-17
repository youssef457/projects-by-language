from pickle import *
E = {}


def saisie():
    N=int(input("N="))
    while not 3<=N<=50 :
        N=int(input("N="))
    return N


def alpha(ch):
    i=0
    b=True
    while not (i<len(ch) and b):
        if "A"<=ch[i].upper()>="Z":
            i=i+1
        else:
            b=False
    return b


def affiche (adr1,adr2,N):
    F2=open (adr2 ,"r")
    ch=F2.read()
    print(ch)
    F2.close()
    F1=open(adr1,"rb")
    for i in range (N):
        E=load(F1)
        print(E["CIN"]," ",E["Nomp"]," ",E["avis"])
    F1.close()

def remplir (adr1 , N):
    F1=open(adr1,"wb")
    for i in range (N):
        E["CIN"]=input("CIN=")
        while not (len(E["CIN"])==2 and E["CIN"].isdecimal()):
            E["CIN"]=input("CIN=")
        E["Nomp"]=input("Nomp=")
        while not alpha(E["Nomp"]):
            E["Nomp"]=input("Nomp=")
        E["avis"]=input("saisir votre avis N-F-D:")
        while not E["avis"].upper() in {'N','F','D'}:
            E["avis"]=input("saisir votre avis N-F-D:")
        dump(E,F1)
    F1.close()


def resvote (adr1,adr2,N):
    F1=open(adr1,"rb")
    F2=open(adr2,"w")
    nbn=0
    nbf=0
    nbd=0
    for i in range (N):
        E=load(F1)
        if E["avis"].upper()=="N":
            nbn=nbn+1
        elif E["avis"].upper()=="F":
            nbf=nbf+1
        else:
            nbd=nbd+1
    if nbn>(N//2):
        res="Reportée"
    elif nbf>nbd:
        res="Accepter"
    else:
        res="Refusée"
    F2.write("***Le Resultat de vote***"+"\n")
    F2.write("Favorable"+" "+str(nbf)+"\n")
    F2.write("Defavorable"+" "+str(nbd)+"\n")
    F2.write("Neutre"+" "+str(nbn)+"\n")
    F2.write("resultat: "+res+"\n")
    F1.close()
    F2.close()




#P.P
N=saisie ()
adr1="vote.dat"
adr2="resultat.txt"
remplir (adr1,N)
resvote (adr1,adr2,N)
affiche (adr1,adr2,N)