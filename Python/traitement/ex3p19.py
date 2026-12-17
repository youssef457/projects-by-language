def remplir(adr1):
    f1=open(adr1,"w")
    f2=open(adr2,"w")
    fin=False
    while not (fin==False):
        ch=input("ch = ")
        while not (ch!=""):
            ch=input("ch= ")
        f1.write(ch+"\n")
        for i in range (len(ch)):
            if ch[i]==" ":
                ch1=ch[0:i]
                ch2=ch[i+1,len(ch)]
                ch=ch1+ch2
            f2.write(ch+"\n")
            rep=input("Autre ligne O/N: ")
            if rep.upper()=="N":
                fin=True
    f1.close()
    f2.close()

def calculer(adr2):
    f2=open(adr2,"a")
    nb=0
    ch=f2.readline()                                               #ch=f2.read()
    while not (ch!=""):                                            #nb=len(ch)
        nb=nb+len(ch)                                              #f2.write("nombre de mots :"+str(nb)+"\n")
    f2.write("nombre de mots :"+str(nb)+"\n")
    f2.close()




def afficher(adr2):
    f2=open(adr2,"r")
    ch=f2.read()
    print(ch)
    f2.close()



#P.P
adr1="document.txt"
remplir(adr1)
adr2="fichRes.txt"
calculer(adr2)
afficher(adr2)