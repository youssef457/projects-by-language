<?php
mysql_connect("localhost","root","");
mysql_select_db("bd123456");
$r=mysql_query("select  libelle, dateloc, dateret, prixheure, montant from location ,equipement where location.refequipement=equipement.ref");
while( $t=mysql_fetch_row($r))
echo $t[0],$t[1],$t[2],$t[3],$t[4];
?>