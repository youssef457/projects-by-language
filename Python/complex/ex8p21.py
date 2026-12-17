def fact(x):
    if x==0:
        return 1
    else:
        return x* fact(x-1)




def generer (adr1,adr2):
    f1=open(adr1,"r")
    f2=open(adr2,"w")
    ch= f1.readline()
    while ch!="":
        p=ch.find(" ")
        chA=ch[0:p]
        chB=ch[p+1:len(ch)]
        a=int(chA)
        b=int(chB)
        if (fact(a)*fact(b))%(a+b) in {a,b}:
            f2.write(chA + "+i*" + chB + "\n")
        ch= f1.readline()
    f1.close()
    f2.close()


def affiche(adr2):
    f2=open(adr2,"r")
    ch=f2.read()
    print(ch)
    f2.close()



#P.P
adr1="source.txt"
adr2="Resultat.txt"
generer(adr1,adr2)
affiche(adr2)
