function verifNcin(ncin) {
    if (ncin.length != 8 || isNaN(ncin)) return false;
    if (ncin.charAt(0) != "0" && ncin.charAt(0) != "1") return false;
    return true;
}

function verif1() {
    var ncin = document.getElementById("ncin").value;
    var nville = document.getElementById("nville").value;

    if (!verifNcin(ncin)) {
        alert("Ncin invalide : doit être composé de 8 chiffres commençant par 0 ou 1");
        return false;
    }
    if (nville.length < 4 || nville.charAt(0) < "A" || nville.charAt(0) > "Z") {
        alert("Nouvelle ville invalide : au moins 4 caractères commençant par une lettre majuscule");
        return false;
    }
    return true;
}

function verif2() {
    var dom = document.getElementById("dom").value;
    var ville = document.getElementById("ville").value;

    if (dom == "" && ville == "") {
        alert("Veuillez saisir au moins un critère (Domaine ou Ville)");
        return false;
    }
    return true;
}

function verif3() {
    var ncin = document.getElementById("ncin").value;
    var ref = document.getElementById("ref").value;

    if (!verifNcin(ncin)) {
        alert("Ncin invalide : doit être composé de 8 chiffres commençant par 0 ou 1");
        return false;
    }
    if (ref == "" || isNaN(ref) || Number(ref) <= 0 || parseInt(ref) != Number(ref)) {
        alert("Référence invalide : doit être un entier strictement positif");
        return false;
    }
    return true;
}
