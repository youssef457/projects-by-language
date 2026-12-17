def calcul (ch1,ch2):
    nb=0
    for i in range(len(ch1)):
        if ch1[i]==ch2[i]:
            nb=nb+1
    return (nb/len(ch1))*100




def transfert (adr1,adr2):
    f1=open(adr1,"r")
    f2=open(adr2,"w")
    ch= f1.readline()
    while ch!="":
        p=ch.find(" ")
        ch1=ch[0:p]
        ch2=ch[p+1:len(ch)]
        dr=calcul(ch1,ch2)
        f2.write(ch1+" "+ch2+" DR = "+str(dr)+"%"+"\n")
        ch= f1.readline()
    f1.close()
    f2.close()





#P.P
adr1="source.txt"
adr2="ResDR.txt"
transfert(adr1,adr2)