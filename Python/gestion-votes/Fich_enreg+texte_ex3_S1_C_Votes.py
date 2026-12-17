from pickle import*
'''from numpy import *'''
'''e={'cin':'','nomp':'','avis':''}'''
e={}
def saisie():
    N=int(input('donner N='))
    while not 1<=N<=20:
        N=int(input('donner N='))
    return N
def remplir(adr1,N):
    f1=open(adr1,'wb')
    for i in range (N):
        print("************* vote du membre n° ",i+1,"************") 
        e['cin']=input('donner cin=')
        while not (e['cin'].isdecimal() and len(e['cin'])==2):
            e['cin']=input('donner cin=')
        e['nomp']=input('donner et prenom=')
        while not (alphaes(e['nomp'])):
            e['nomp']=input('donner et prenom=')
        e['avis']=input('donner votre avis=')
        while not(e['avis'].upper() in {'F','D','N'}):
            e['avis']=input('donner l avis=')
        dump(e,f1)
    f1.close()
def alphaes(ch):
    b=True
    i=0
    while  i<len(ch) and b==True :
        if 'A'<=ch[i].upper()<='Z' or ch[i]==' ':
           i=i+1
        else:
           b=False
    
    return b
def transfert(adr1,adr2,N):
    f1=open(adr1,'rb')
    f2=open(adr2,'w')
    nbf, nbd, nbn=0, 0, 0
    for i in range (N):
        e=load(f1)
        if(e['avis']).upper()=='F':
            nbf=nbf+1
        elif(e['avis']).upper()=='D':
            nbd=nbd+1
        else:
            nbn=nbn+1
    
    if nbn > N/2:
        decision='Reportée'
    elif nbf>nbd:
        decision='Acceptée'
    else:
        decision='Refusée'
        
    f2.write('***Le résultat de votre avis***' + '\n')
    f2.write('Favorable :'+ str(nbf) + '\n')
    f2.write('Défavorable :'+ str(nbd) + '\n')
    f2.write('Neutre :'+str(nbn) + '\n')
    f2.write('La décision prise par le conseil est ='+decision+'\n')
    f1.close()
    f2.close()
    
def affiche(adr2):
    f2=open(adr2,'r')
    ch=f2.read()
    print(ch)
    f2.close()
def afficheFich1(adr1,N):
    print("Affichage de F1")
    print("__________  _____")
    f1=open(adr1,'rb')
    B = True  
    while B == True : 
       try : 
          e = load(f1)
          print(e['cin'],'   ',e['nomp'],'   ',e['avis'])
       except : 
          B = False
    
    '''for i in range(N):
        e=load(f1)
        print(e['cin'],'   ',e['nomp'],'   ',e['avis'])'''

    f1.close()
#pp
N=saisie()
adr1='vote.dat'
remplir(adr1,N)
adr2='resultat.txt'
transfert(adr1,adr2,N)
affiche(adr2)
afficheFich1(adr1,N)

        
            
            
                                               
        
    