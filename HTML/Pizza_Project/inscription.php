<?php
mysql_connect("localhost","root","");
mysql_select_db("bd2020");
$nom=$_POST['nom'];
$prenom=$_POST['prenom'];
$tel=$_POST['tel'];
$adresse=$_POST['adresse'];
$mdp=$_POST['mdp'];

$r=mysql_query("select * from client where tel='$tel'");
if(mysql_num_rows($r)!=0)
    echo("Client déjà inscrit");
else{
    $y=mysql_query("insert into client values('$tel','$nom','$prenom','$adresse','$mdp')");
    if($y==true)
        echo("Inscription réussie");
}
?>
