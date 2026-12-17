<?php
mysql_connect("localhost", "root", "");
mysql_select_db("location");
$ns = $_POST["ns"];
$ne = $_POST["ne"];
$imat = $ns . "TU" . $ne;

$req = mysql_query("select * from voiture where imat='$imat'") or die(mysql_error());
if (mysql_num_rows($req) == 0) {
    echo("Voiture inexistante");
} else {
    $t = mysql_fetch_array($req);
    if ($t["disponible"] == "D") {
        echo("Attention! Vérifier le numéro d'immatriculation de la voiture");
    } else {
        $d = date("Y-m-d H:i:s");
        $r1 = mysql_query("update voiture set disponible='D' where imat='$imat'") or die(mysql_error());
        $r2 = mysql_query("update louer set dateret='$d' where imat='$imat' and dateret='2000-01-01 00:00:00'") or die(mysql_error());
        if ($r1 == true && $r2 == true) {
            echo("Retour enregistré avec succès");
        }
    }
}
?>
