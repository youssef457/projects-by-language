function verif1(){
    cat=document.getElementById("cat").selectedIndex
    des=document.getElementById("des").value
    s=document.getElementById("s").checked
    m=document.getElementById("m").checked
    l=document.getElementById("l").checked
    x=document.getElementById("x").checked
    prix=document.getElementById("prix").value
    des=des.toUpperCase()
    p=des.length
    res=true
    if (cat==0){
        res=false
        alert("Sélection obligatoire d'une catégorie")
    }
    else if((10>p || p>100) && ("A">des.charAt(0) || des.charAt(0)>"Z" ) && ("A">des.charAt(p) || des.charAt(p)>"Z" ) ){
        res=false
        alert("Une chaîne de 10 à 100 caractères dont le premier et le dernier sont des lettres. ")
    }
    else if(!(s || m || l || x)){
        res=false
        alert("Sélection obligatoire d'une taille")
    }
    else if(prix<100 || prix>2000){
        res=false
        alert("Un nombre entre 100 et 2000")
    }
    return res
}
function verif2(){
    codeh=document.getElementById("codeh").value
    cin=document.getElementById("cin").value
    duree=document.getElementById("duree").value
    res=true
    if (codeh<1){
        res=false
        alert("Code habit un entier supérieur ou égal a 1")
    }
    else if (cin.length!=8 && (cin.chartAt(0)!="0" && cin.chartAt(0)!=1)){
        res=false
        alert("cin Une chaine de 8 chiffres qui commence par 0 ou 1")
    }
    else if (duree<1 || duree>4){
        res=false
        alert("Duree entre 1 et 4")
    }
    return res
}