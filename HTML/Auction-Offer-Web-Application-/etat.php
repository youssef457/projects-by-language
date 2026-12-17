<?php
mysql_connect("localhost","root","");
mysql_select_db("BD2017");
$r=mysql_query("select article.CODE, LIBELLE, PRIXBASE, max(PRIXPROPOSE) as MAXPRIX from article, offre where article.CODE=offre.CODE group by article.CODE, LIBELLE, PRIXBASE");
echo("<center><h2>État des offres par article</h2><table border='1'><tr><th>Code</th><th>Libellé</th><th>Prix de base</th><th>Meilleure offre</th></tr>");
while($t=mysql_fetch_array($r)){
    echo("<tr><td>".$t['CODE']."</td><td>".$t['LIBELLE']."</td><td>".$t['PRIXBASE']."</td><td>".$t['MAXPRIX']."</td></tr>");
}
echo("</table></center>");
?>
