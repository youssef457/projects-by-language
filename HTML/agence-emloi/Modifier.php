<?php
mysql_connect("localhost","root","");
mysql_select_db("bac2013_10h30");
$ncin=$_POST["ncin"];
$nville=$_POST["nville"];
$req=mysql_query("select * from Demandeur where Ncin='$ncin'") or die(mysql_error());
if (mysql_num_rows($req)==0) die("Vous n'etes pas inscrit");
$req=mysql_query("update Demandeur set ville='$nville' where Ncin='$ncin'") or die(mysql_error());
if($req==true) die("change avec succes");
?>