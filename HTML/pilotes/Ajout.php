<?php
mysql_connect("localhost","root");
mysql_select_db("bd123456");
$mat=$_post['mat'];
$nom=$_post['nom'];
$pnom=$_post['pnom'];
$ge=$_post['g'];
$mail=$_post['mail'];
$r=mysql_query("select * from pilote where MATRICULE='$mat'");
if mysql_num_rows($r)!=0
echo("Pilote existant")
else{
    $y=mysql_query("insert into pilote values('$mat','$nom','$pnom','$ge','$mail')")
    if($y==true)
    echo("ajouter succes")
}
?>