<?php
mysql_connect("localhost","root","");
mysql_select_db("bac2013_10h30");
$ncin=$_POST["ncin"];
$ref=$_POST["ref"];
$req=mysql_query("select * from Demandeur where ncin='$ncin'") or die(mysql_error());
if (mysql_num_rows($req)==0) die($ncin."n'existe pas dans la table Demandeur");
$req=mysql_query("select * from Offre where Ref='$ref'") or die(mysql_error());
if (mysql_num_rows($req)==0) die($ref."n'existe pas dans la table Offre");

$req=mysql_query("select * from ChoixOffre where Refoffre='$ref' and ncindemandeur='$ncin'") or die(mysql_error());
if (mysql_num_rows($req)!=0) die("Vous etes déja inscrit a cette offre");

$d=date('y-m-d h:i:s');
$req=mysql_query("insert into ChoixOffre values('$ncin','$ref','$d')") or die(mysql_error());
if($req) die("ajout avec succes");
?>