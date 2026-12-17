
// Cette fonction permet de vérifier si le paramètre x est composé uniquement par des lettres alphabétiques
function uniquementLettres(x)
{
	x=x.toUpperCase()
    var i=0
    while (x.charAt(i)>="A" && x.charAt(i)<="Z" && i<x.length) 
				i++

	return i == x.length
}
function valider(){
    m=document.getElementById("m").value 
    nom=document.getElementById("nom").value
    prenom=document.getElementById("prenom").value
    if (m<1000 || m>9999){
        return false
        alert("matricule")
    }
    if (uniquementLettres(nom)==false){
        return false
        alert("nom")
    }
    if (uniquementLettres(prenom)==false){
		return false
		alert("prenom")
	}
}
function confirmer(){
	m=document.getElementById("m").value
	d=document.getElementById("d").value
	pr=document.getElementById("pr").value
	if (m<1000 || m>9999){
        return false
        alert("matricule")
	}
	if(d==""){
		return false
		alert("Détail")
	}
	if(pr<0){
		return false
		alert ("R.D.V")
	}
}