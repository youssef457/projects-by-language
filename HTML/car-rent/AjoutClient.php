<?php
mysql_connect("localhost", "root", "");
mysql_select_db("location");
$ncin = $_POST["ncin"];
$nom = $_POST["nom"];
$pre = $_POST["pre"];
$tel = $_POST["tel"];

$req = mysql_query("select * from client where ncin='$ncin'") or die(mysql_error());
if (mysql_num_rows($req) != 0) {
    echo("Client existant");
} else {
    $res = mysql_query("insert into client values('$ncin', '$nom', '$pre', '$tel')") or die(mysql_error());
    if ($res == true) {
        echo("Client ajouté avec succès");
    }
}
?>
