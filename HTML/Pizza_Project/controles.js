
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
	qu=document.getElementById("qu").value
	tel=document.getElementById("tel").value
	mdp=document.getElementById("mdp").value
	if(p==0){
		return false
		alert("Choisir une pizza")
	}
	if("1">=qu || qu>="5"){
		return false
		alert("Quantité entre 1 et 5")
	}
	if(tel.charAt(0)<"1" && tel.length()==8){
		return false
		alert("tel incorrect")
	}
	if(uniquementLettres(mdp)==false){
		return false
		alert("mot passe incorrect")
	}
}

function verif1(){
	nom=document.getElementById("nom").value
	prenom=document.getElementById("prenom").value
	tel=document.getElementById("tel").value
	adresse=document.getElementById("adresse").value
	mdp=document.getElementById("mdp").value
	cmdp=document.getElementById("cmdp").value
	if(nom=="" || uniquementLettres(nom)==false){
		alert("Nom incorrect")
		return false
	}
	if(prenom=="" || uniquementLettres(prenom)==false){
		alert("Prénom incorrect")
		return false
	}
	if(tel.length!=8 || isNaN(tel) || tel.charAt(0)<"1"){
		alert("Tél incorrect")
		return false
	}
	if(adresse.length<10){
		alert("Adresse incorrecte")
		return false
	}
	if(mdp.length!=6 || uniquementLettres(mdp)==false){
		alert("Mot de passe incorrect")
		return false
	}
	if(mdp!=cmdp){
		alert("Confirmation du mot de passe incorrecte")
		return false
	}
	return true
}
