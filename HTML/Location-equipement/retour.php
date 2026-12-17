<?php
mysql_connect("localhost","root","");
mysql_select_db("bd123456");
$a=$_POST["a1"];
$b=$_POST["cb1"];
$r=mysql_query("select * from client where ncin='$a'");
if(mysql_num_rows($r)==0){
    echo("ncin inexistant");
} else {
    $d=date("Y-m-d H:i:s");
    $req=mysql_query("update location set dateret='$d' where ncin='$a' and refequipement='$b' and dateret='0000-00-00 00:00:00'");
    $req2=mysql_query("update equipement set disponible='D' where ref='$b'");
    if($req==true && $req2==true){
        echo("Retour enregistré avec succès");
    }
}
?>
