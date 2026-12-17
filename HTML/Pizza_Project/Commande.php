<?php
mysql_connect("localhost","root");
mysql_select_bd("bd_youssef mtiri_");
$pizza=$_POST['p'];
$qu=$_POST['qu'];
$tel=$_POST['tel'];
$mdp=$_POST['mdp'];
$r=mysql_query("select * from client where tel='$tel' and motdepass='$mdp'");
if mysql_numbre_row($r)==0
echo("N° Tél ou mot de passe erroné");
else{
    $y=mysql_query("insert into commande value('$pizza','$tel',date(y/m/d),'$qu'");
    if($y==true)
    echo("Opération réussie");
}
?>