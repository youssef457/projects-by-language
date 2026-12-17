<?php
mysql_connect("localhost","root","");
mysql_select_db("bdproinf");
$nom=$_POST["nom"];
$prix=$_POST["prix"];
$req=mysql_query("select * from articles where Nom='$nom'") or die(mysql_error());
if(mysql_num_rows($req)!=0) die("Article déja existant");
$req=mysql_query("insert into articles values('$nom','$prix')") or die(mysql_error());
if($req) die("Article ajouter avec succes");
?>