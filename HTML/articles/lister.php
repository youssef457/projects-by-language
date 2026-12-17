<?php
mysql_connect("localhost", "root", "");
mysql_select_db("BD2017");
$req = mysql_query("select a.CODE, LIBELLE, PRIXBASE, c.CIN, NOM, PRENOM, PRIXPROPOSE from article a, client c, offre o where a.CODE = o.CODE and c.CIN = o.CIN") or die(mysql_error());
echo("<table border='1'>
        <tr>
            <th>Code Article</th>
            <th>Article</th>
            <th>Prix de Base</th>
            <th>CIN Client</th>
            <th>Client</th>
            <th>Prix Proposé</th>
        </tr>");
while ($t = mysql_fetch_array($req)) {
    echo("<tr>
            <td>".$t[0]."</td>
            <td>".$t[1]."</td>
            <td>".$t[2]."</td>
            <td>".$t[3]."</td>
            <td>".$t[4]." ".$t[5]."</td>
            <td>".$t[6]."</td>
          </tr>");
}
echo("</table>");
?>
