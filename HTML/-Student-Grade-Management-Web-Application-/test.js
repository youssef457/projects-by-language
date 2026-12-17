function verifNumEleve(num) {
    if (num.length != 5) return false;
    if (num.substring(0, 3) != "4SI") return false;
    var c1 = num.charAt(3);
    var c2 = num.charAt(4);
    if (isNaN(c1) || c1 == "0" || c1 == " ") return false;
    if (isNaN(c2) || c2 == "0" || c2 == " ") return false;
    return true;
}

function verif() {
    var num = document.getElementById("numele").value;
    var mat = document.getElementById("mat").selectedIndex;
    var dc = document.getElementById("dc").value;
    var ds = document.getElementById("ds").value;

    if (!verifNumEleve(num)) {
        alert("Numéro de l'élève invalide (doit commencer par 4SI suivi de 2 chiffres non nuls)");
        return false;
    }
    if (mat == 0) {
        alert("Veuillez choisir une matière");
        return false;
    }
    if (dc == "" || isNaN(dc) || Number(dc) < 0 || Number(dc) > 20) {
        alert("La note du DC doit être comprise entre 0 et 20");
        return false;
    }
    if (ds == "" || isNaN(ds) || Number(ds) < 0 || Number(ds) > 20) {
        alert("La note du DS doit être comprise entre 0 et 20");
        return false;
    }
    return true;
}

function verif2() {
    var num = document.getElementById("numele").value;
    if (!verifNumEleve(num)) {
        alert("Numéro de l'élève invalide (doit commencer par 4SI suivi de 2 chiffres non nuls)");
        return false;
    }
    return true;
}
