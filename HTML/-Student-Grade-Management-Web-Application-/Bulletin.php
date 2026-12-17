<?php
mysql_connect("localhost","root","");
mysql_select_db("bac2013");
$num=$_POST["numele"];
$req=mysql_query("select NomPrenom from eleve where Numero='$num'") or die(mysql_error());
if(mysql_num_rows($req)==0) die("Vous n'etes pas inscrit");
$r=mysql_fetch_array($req);
$req=mysql_query("select count(Code)  from matiere ") or die(mysql_error());
$t=mysql_fetch_array($req);
$req=mysql_query("select count (NumEleve) from note where NumEleve='$num'") or die(mysql_error());
$f=mysql_fetch_array($req);
if ($t!=$f) die("Saisie incompléte des notes");
echo("Bulletin de notes de l'éléve      ".$r[0]); echo("<br>");
$req=mysql_query("select Libelle ,coeff , dc , ds ,(ds*2+dc)/3 Moyenne,((ds*2+dc)/3)*coeff
                 Produit from Matiere M ,Note N where M.code=N.codeMatiere and numeleve='$num'") or die (mysql_error());
$co=0;
$pro=0;
while ($t=mysql_fetch_array($req)){
    echo($t[0]."         ".$t[1]."   ".$t[2]."   ".$t[3]."  ".$t[4]."  " .$t[5] ); echo("<br>");
    $co=$co+$t[1];
    $pro=$pro+$t[5];
}
echo("<center>Moyenne générale     ".$pro/$co."</center>");

?> 