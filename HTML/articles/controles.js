
// Cette fonction permet de vérifier si le paramètre x est composé uniquement par des lettres alphabétiques
function uniquementLettres(x)
{
	x=x.toUpperCase()
    var i=0
    while (x.charAt(i)>="A" && x.charAt(i)<="Z" && i<x.length) 
				i++

	return i == x.length
}
function Verif(){
    cin=getElementById("cin").value
    nom=getElementById("nom").value
    pnom=getElementById("pnom").value
    tel=getElementById("tel").value
    a=getElementById("a").SelectedIndex
    prix=getElementById("prix").value
    if(!((cin.charAt(0)=="0" || cin.charAt(0)=="1")&& cin.length()==8 && isNaN(cin))){
        return false
        alert("correct cin")
    }
    if(!( (3<=nom.length() && nom.length()<=30) && uniquementLettres(nom))){
        return false
        alert("correct nom")
    }
    if(!( (3<=pnom.length() && pnom.length()<=30) && uniquementLettres(pnom))){
        return false
        alert("correct prénom")
    }
    if(!(tel.charAt(0)!="0" && cin.length()==8 && isNaN(tel))){
        return false
        alert("correct tel")
    }
    if(a<=0){
        return false
        alert("correct Article")
    }
    if(Number(prix)<=1){
        return false
        alert("correct prix")
    }
}
function Espaces(ch){
    a=ch.length()
    ch=ch.substr(1,a-1)
    b=false
    while (b==false){
        if(ch.charCodeAt(" ")!=-1){
            ch1=ch.substr(0,p-1)
            ch2=ch.substr(p+1,a-p)
        }
        else{
            b=true
        }
    }
    y=ch.substr(0,1)
    k=substr(1,a)
    ch=y.toUpperCase()+k
    return ch
}
