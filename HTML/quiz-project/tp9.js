function alpha1(ch){
    if (ch==""){
        return false
    }
    else{
        for (var i=0;i<ch.length;i++){
            if(!('A'<=ch.charAt(i)<='Z')){
                return false
            }
        }
    }
    return true
}
function alpha2(ch){
    if (!('A'<=ch.charAt(0)<='Z')){
        return false
    }
    else 
        {if (ch==""){
            return false
        }
        else{
            for (var i=1;i<ch.length;i++){
                if(!('a'<=ch.charAt(i)<='z')){
                    return false
                }
            }
        }
    }
    return true
}
function verif1(){
    nom=document.getElementById("nom").value;
    prenom=document.getElementById("prenom").value;
    genre=document.getElementById("genre").selectIndex;
    if (!(alpha1(nom))){
        return false
    }
    if (!(alpha2(prenom))){
        return false
    }
    if (genre==0){
        return false
    }
    if  ((!document.getElementById("r1").checked)&&(!document.getElementById("r2").checked)){
        return false
    }
    if  ((!document.getElementById("r3").checked)&&(!document.getElementById("r4").checked)){
        return false
    }
    if  ((!document.getElementById("r5").checked)&&(!document.getElementById("r6").checked)){
        return false
    }
    return true


}
function calcul1(){

    if(!(verif1())){
        alert("verif les champ")
        return false
    }
}
function alpha3(ch){
    if (ch==""){
        return false
    }
    else{
        for (var i=0;i<ch.length;i++){
            if(!('A'<=ch.charAt(i)<='Z')){
                return false
            }
        }
    }
    return true
}
function alpha4(ch){
    
        {if (ch==""){
            return false
        }
        else{
            for (var i=0;i<ch.length;i++){
                if(!('a'<=ch.charAt(i)<='z')){
                    return false
                }
            }
        }
    return true
}
function verif2(){
    nom=document.getElementById("nom").value;
    prenom=document.getElementById("prenom").value;
    genre=document.getElementById("genre").selectIndex;
    ex1=document.getElementById("ex1").selectIndex;
    if (!alpha3(nom)){
        return false
    }
    if (!alpha4(prenom)){
        return false
    }
    if (genre==0){
        return false
    }
    if (ex1==0){
        return false
    }
    if  ((!document.getElementById("r1").checked)&&(!document.getElementById("r2").checked)){
        return false
    }
    if  ((!document.getElementById("r3").checked)&&(!document.getElementById("r4").checked)){
        return false
    }
    
    }
    return true


}
function calcul2(){

    if(!verif2()){
        alert("verif les champ")
        return false
    }
}
function alpha5(ch){
    if (ch==""){
        return false
    }
    else{
        for (var i=0;i<ch.length;i++){
            if(!('A'<=ch.charAt(i)<='Z')){
                return false
            }
        }
    }
    return true
}
function alpha6(ch){

        ch=ch.ToUpperCase();
        if (ch==""){
            return false
        }
        else{
            for (var i=0;i<ch.length;i++){
                if(!('a'<=ch.charAt(i)<='z')){
                    return false
                }
            }
        }
    return true
}
function verif3(){
    nom=document.getElementById("nom").value
    prenom=document.getElementById("prenom").value
    ex2=document.getElementById("ex2").selectIndex
    if (!alpha5(nom)){
        return false
    }
    if (!alpha6(prenom)){
        return false
    }
    if  ((!document.getElementById("F").checked)&&(!document.getElementById("M").checked)){
        return false
    }
    if  ((!document.getElementById("r1").checked)&&(!document.getElementById("r2").checked)&&(!document.getElementById("r3").checked)){
        return false
    }
    if (ex2==0){
        return false
    }
    if  ((!document.getElementById("r4").checked)&&(!document.getElementById("r5").checked)&&(!document.getElementById("r6").checked)){
        return false
    
    
    
    }
    return true


}
function calcul3(){

    if(!verif3()){
        alert("verif les champ")
        return false
    }
}