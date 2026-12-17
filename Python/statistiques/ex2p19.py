from pickle import *
e = {}



def saisie ():
    n=int(input("n ="))
    while not (3<=n):
        n=int(input("n ="))
    return n


def remplir(adr1,n):
    f1=open(adr1,"wb")
    for i in range (n):
        e["mat"]=input("mat = ")
        while not (len(e["mat"])==4 and (e["mat"]).isdecimal()):
            e["mat"]=input("mat = ")
        e["nomp"]=input("nomp = ")
        while not ( (e["nomp"]).isalpha()):
            e["nomp"]=input("nomp = ")
        e["sexe"]=input("sexe = ")
        while not ((e["sexe"]).upper() in {"M","F"}):
            e["sexe"]=input("sexe = ")
        e["moy"]=float(input("moy = "))
        while not (0<=(e["moy"])<=20):
            e["moy"]=float(input("moy = "))
        dump(e,f1)
    f1.close()



def transfert(adr1,adr2,n):
    f1=open(adr1,"rb")
    f2=open(adr2,"w")
    moyn=0
    admis=0
    admisM=0
    nbM=0
    admisF=0
    nbF=0
    for i in range(n):
        e=load(f1)
        moyn=moyn+(e["moy"])
        if ((e["moy"])>=10):
            admis=admis+1
        if ((e["moy"])>=10 and (e["sexe"]).upper()=="M"):
            admisM=admisM+1
            nbM=nbM+1
        elif ((e["moy"])>=10 and (e["sexe"]).upper()=="F"):
            admisF=admisF+1
            nbF=nbF+1
        elif ((e["moy"])<=10 and (e["sexe"]).upper()=="M"):
            nbM=nbM+1
        else : 
            nbF=nbF+1
    f2.write("le moyenne de la classe "+ (moyn/n)+"
")
    f2.write("le pourcentage de admis "+ ((admis/n)*100)+"% 
")
    f2.write("le pourcentage de admis mal "+ ((admisM/nbM)*100)+"% 
")
    f2.write("le pourcentage de admis feminin "+ ((admisF/nbF)*100)+"% 
")
    f1.close()
    f2.close()


def ajouter(adr1,adr2,n):
    f1=open(adr1,"rb")
    f2=open(adr2,"a")
    f2.write("les eleve admis est : 
")
    for i in range (n):
        e=load(f1)
        if (e["moy"])>=10:
            f2.write(e["mat"]+" "+e["nomp"]+" "+e["sexe"]+" "+e["moy"]+" ")
            f1.close()
            f2.close()



def afficher(adr2):
    f2=open(adr2,"r")
    ch=f2.read()
    print(ch)
    f2.close()




#P.P
n=saisie()
adr1="eleves.dat"
remplir(adr1,n)
adr2="stat.txt"
transfert(adr1,adr2,n)
ajouter(adr1,adr2,n)
afficher(adr2)