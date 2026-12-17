function verif1() {
    nom = document.getElementById("nom").value
    prix = document.getElementById("prix").value
    if (nom == "") {
        alert("Nom article est obligatoire")
        return false
    } else if (prix == "" || isNaN(prix) || prix < 0) {
        alert("Obligatoire strictement positif.")
        return false
    }
}

function verif2() {
    nom = document.getElementById("nom").value
    pnom = document.getElementById("pnom").value
    qn = document.getElementById("qn").value
    p = nom.indexOf(" ")
    if (p == -1 || alpha(nom) == false) {
        alert("Nom et prénom est obligatoire")
        return false
    } else if (pnom == "") {
        alert("Nom article est obligatoire")
        return false
    } else if (qn == "" || isNaN(qn) || qn < 0) {
        alert("Obligatoire strictement positif.")
        return false
    }
}

function alpha(ch) {
    i = 0
    ch = ch.toUpperCase()
    b = true
    while (b && i < ch.length) {
        if (("A" <= ch.charAt(i) && ch.charAt(i) <= "Z") || ch.charAt(i) == " ") {
            i = i + 1
        } else {
            b = false
        }
        return b
    }
}