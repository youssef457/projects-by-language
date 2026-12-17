<?php
mysql_connect("localhost","root");
mysql_select_db("bac2023");
$codeh=$_post["codeh"];
$cin=$_post["cin"];
$duree=$_post["duree"];
$req=mysql_query("select * from habit where codeHab='$codeh'");
if (mysql_num_rows($req)==0) die("Erreur : habit inexistant");
$req=mysql_query("select * from habit where disponible='N'");
if(msql_num_rows($req)!=0) die("Erreur : habit deja loué");
$req=mysql_query("select * from client where cin='$cin'");
if (mysql_num_rows($req)==0) die("Erreur : client inexistant");
$req=mysql_query("insert into location values(date(y-m-d),'$codeh','$cin','$duree')");
$req2=mysql_query("update habit set disponible='N' where codeHub='$codeh'");
if($req==true && $req2==true) die("Location effecturée avec succés");
?>