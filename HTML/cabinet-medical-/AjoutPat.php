<?php
mysql_connect("localhost", "root", "");
mysql_select_db("BD2014_8H");
$m = $_POST["m"];
$nom = $_POST["nom"];
$prenom = $_POST["prenom"];

$req = mysql_query("select * from patient where MAT='$m'") or die(mysql_error());
if (mysql_num_rows($req) != 0) {
    echo("Patient déjà existant");
} else {
    $res = mysql_query("insert into patient values('$m', '$nom', '$prenom')") or die(mysql_error());
    if ($res == true) {
        echo("Patient ajouté avec succès");
    }
}
?>
