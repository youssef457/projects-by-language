function uniquementLettres(x) {
  x = x.toUpperCase();
  var i = 0;
  while (x.charAt(i) >= "A" && x.charAt(i) <= "Z" && i < x.length) {
    i++;
  }
  return i == x.length;
}

function verif1() {
  ncin = document.getElementById("ncin").value;
  nom = document.getElementById("nom").value;
  pre = document.getElementById("pre").value;
  tel = document.getElementById("tel").value;
  if (ncin.length != 8 || isNaN(ncin) || ncin.indexOf(" ") != -1) {
    alert("ncin incorrect");
    return false;
  }
  if (nom.length < 3 || !uniquementLettres(nom)) {
    alert("Nom incorrect");
    return false;
  }
  if (pre.length < 3 || !uniquementLettres(pre)) {
    alert("Prénom incorrect");
    return false;
  }
  if (
    tel.length != 8 ||
    isNaN(tel) ||
    tel.indexOf(" ") != -1 ||
    tel.charAt(0) == "0" ||
    tel.charAt(0) == "1" ||
    tel.charAt(0) == "6"
  ) {
    alert("téléphone incorrect");
    return false;
  }
  return true;
}

function verif2() {
  ns = document.getElementById("ns").value;
  ne = document.getElementById("ne").value;
  if (ns.length != 3 || isNaN(ns) || ns.indexOf(" ") != -1) {
    alert("numéro de série incorrect");
    return false;
  }
  if (ne == "" || isNaN(ne) || Number(ne) < 1 || Number(ne) > 9999 || parseInt(ne) != Number(ne)) {
    alert("numéro d'enregistrement incorrect");
    return false;
  }
  return true;
}
