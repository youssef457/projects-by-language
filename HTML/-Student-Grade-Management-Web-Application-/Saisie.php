<?php
mysql_connect("localhost","root","");
mysql_select_db("bac2013");
$num=$_POST["numele"];
$mat=$_POST["mat"];
$dc=$_POST["dc"];
$ds=$_POST["ds"];
$req=mysql_query("select * from eleve where Numero='$num'") or die(mysql_error());
if(mysql_num_rows($req)==0) die("Eleve non inscrit");
$res=mysql_query(("select code from matiere where Libelle ='$mat'")) or die(mysql_error());
$t=mysql_fetch_array(($res));
$mcode=$t[0];
$req=mysql_query("select * from note where NumEleve='$num' and codematiere='$mcode'") or die(mysql_error());
if(mysql_fetch_array($req)!=0) die("Notes déja saisies");
$req=mysql_query("insert into note values('$num','$mcode','$dc','$ds')") or die(mysql_error());
if($req==true) die("ajout avec succes");
?> 