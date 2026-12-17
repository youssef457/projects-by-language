
// Cette fonction permet de vérifier si le paramètre x est composé uniquement par des lettres alphabétiques
function uniquementLettres(x)
{
	x=x.toUpperCase()
    var i=0
    while (x.charAt(i)>="A" && x.charAt(i)<="Z" && i<x.length) 
				i++

	return i == x.length
}
function verif2(){
	p=document.getElementById("p").selectedIndex
	if(p==0){
		alert("Sélect un pilote")
		return false
	}
	return true
}
function verif1(){
	mat=document.getElementById("mat").value
	nom=document.getElementById("nom").value
	pnom=document.getElementById("pnom").value
	r1=document.getElementById("r1").checked
	r2=document.getElementById("r2").checked
	mail=document.getElementById("mail").value
	ch=substr(0,2)
	x=substr(2,4)
	x=Number(x)
	if(!((10<=x && x<=99) && mat.length()==4 &&uniquementLettres(ch) )){
		alert("verif mat")
		return false
	}
	if((uniquementLettres(nom)==false)&& nom.lenghth()==""){
		alert("verif nom")
		return false
	}
	if((uniquementLettres(pnom)==false)&& pnom.lenghth()==""){
		alert("verif prénom")
		return false
	}
	if(validmail(mail)==false){
		alert("verif mail")
		return false
	}
	return true
}
function validmail(ch){
	test=true
	if(ch.lenghth()==0){
		test=false
	}
	p1=ch.indexOf("@")
	p2=ch.indexOf(".")
	if(p1==-1 || p2==-1 || p1>p2){
		test=false
	}
	ch1=ch.substring(0,p1)
	ch2=ch.substring(p1+1,p2)
	ch3=ch.substring(p2+1)
	if(ch=="" || ch=="" ||(2<=ch.lenghth() && ch.lenghth()<=3)){
		test=false
	}
	return test
}