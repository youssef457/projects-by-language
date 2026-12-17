function alpha(ch){
    if (ch==""){
        return false
    }
    else{
        for (var i=0;i<ch.length;i++){
            if('A'<ch.charAt(i)>'Z'){
                return false
            }
        }
    }
    return true
}
function verif1(){
    nom=f1.nom.value;
    prenom=f1.prenom.value;
    if (!alpha(nom)){
        alert("verifer nom")
        return false
    }
    if (!alpha(prenom)){
        alert("verifer nom")
        return false
    }
    if (f1.a.selectIndex==0){
        alert("choix obligatoire")
        return false
    }
    if (f1.b.selectIndex==0){
        alert("choix obligatoire")
        return false
    }
    if (f1.c.selectIndex==0){
        alert("choix obligatoire")
        return false
    }
    if (f1.d.selectIndex==0){
        alert("choix obligatoire")
        return false
    }
    if((!f1.r1.checked)&& (!f1.r2.checked)&& (!f1.r3.checked))
    {
        alert("choix obligatoire")
        return false
    }
}
function calcul1(){
    if (verif1()){

    }
}
function verif2(){
    nom=f1.nom.value;
    prenom=f1.prenom.value;
    if (!alpha(nom)){
        alert("verifer nom")
        return false
    }
    if (!alpha(prenom)){
        alert("verifer nom")
        return false
    }
    if (f1.a.selectIndex==0){
        alert("choix obligatoire")
        return false
    }
    if (f1.b.selectIndex==0){
        alert("choix obligatoire")
        return false
    }
    if (f1.c.selectIndex==0){
        alert("choix obligatoire")
        return false
    }
    if (f1.d.selectIndex==0){
        alert("choix obligatoire")
        return false
    }
    if (f1.e.selectIndex==0){
        alert("choix obligatoire")
        return false
    }
    if (f1.f.selectIndex==0){
        alert("choix obligatoire")
        return false
    }
    if((!f1.r1.checked)&& (!f1.r2.checked)&& (!f1.r3.checked))
    {
        alert("choix obligatoire")
        return false
    }
}
function calcul1(){
    if (verif2()){

    }
}