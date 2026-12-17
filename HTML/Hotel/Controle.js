function GenererCaptche() {
    ch = ""
    for (i = 0; i < 10; i++) {
        k = Math.floor(((Math.random() * 26) + 1))
        if (k % 2 == 0) {
            ch = ch + String.fromCharCode(k + 64)
        } else {
            ch = ch + String.fromCharCode(k + 96)
        }
    }
    document.getElementById("cap").value = ch
}

function somme(cap) {
    s = 0
    for (i = 0; i < 10; i++) {
        if ("A" <= cap[i] && "Z" >= cap[i]) {
            s = s + 1
        }
    }
    return s
}

function verif() {
    hotel = document.getElementById("hotel").selectedIndex
    r1 = document.getElementById("r1").checked
    r2 = document.getElementById("r2").checked
    r3 = document.getElementById("r3").checked
    r4 = document.getElementById("r4").checked
    r5 = document.getElementById("r5").checked
    r6 = document.getElementById("r6").checked
    cap = document.getElementById("cap").value
    rep = document.getElementById("rep").value


    if (hotel == 0) {
        GenererCaptche()
        alert("choisir un hotel ")
        return false
    } else if (r1 == false && r2 == false && r3 == false) {
        GenererCaptche()
        alert("choisir un acceuil")
        return false
    } else if (r4 == false && r5 == false && r6 == false) {
        GenererCaptche()
        alert("choisir un restauration")
        return false
    } else if (rep != somme(cap)) {
        alert("reponse incorrect")
        GenererCaptche()
        return false
    }
    return true
}