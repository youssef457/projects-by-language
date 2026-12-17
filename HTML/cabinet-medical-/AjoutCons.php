<?php
mysql_connect("localhost", "root", "");
mysql_select_db("BD2014_8H");
$m = $_POST["m"];
$d = $_POST["d"];
$pr = $_POST["pr"];

$req = mysql_query("select * from patient where MAT='$m'") or die(mysql_error());
if (mysql_num_rows($req) == 0) {
    echo("Patient inexistant");
} else {
    $datecons = date("Y-m-d");
    $req2 = mysql_query("select * from consultation where MAT='$m' and DATECONS='$datecons'") or die(mysql_error());
    if (mysql_num_rows($req2) != 0) {
        echo("Consultation déjà enregistrée aujourd'hui");
    } else {
        $daterdv = date("Y-m-d", strtotime("+$pr days"));
        $res = mysql_query("insert into consultation values('$m', '$datecons', '$daterdv', '$d')") or die(mysql_error());
        if ($res == true) {
            echo("Consultation ajoutée avec succès");
        }
    }
}
?>
