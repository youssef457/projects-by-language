<?php
mysql_connect("localhost","root");
mysql_select_db("bac2023");
$cat=$_post["cat"];
$des=$_post["des"];
$ta=$_post["ta"];
$prix=$_post["prix"];
$req=mysql_query("insert into habit values('','$des','$ta','$prix','D','$cat')");
if ($req==true)
echo("Enregistrement réalisé avec succés");

?>