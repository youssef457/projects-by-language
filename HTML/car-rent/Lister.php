<?php
mysql_connect("localhost", "root", "");
mysql_select_db("location");
$req = mysql_query("select imat, model, prixloc from voiture where disponible='D'") or die(mysql_error());
echo("<table border='1'>
        <tr>
            <th>Matricule Voiture</th>
            <th>Modèle Voiture</th>
            <th>Prix de location</th>
        </tr>");
while ($t = mysql_fetch_array($req)) {
    echo("<tr>
            <td>".$t[0]."</td>
            <td>".$t[1]."</td>
            <td>".$t[2]."</td>
          </tr>");
}
echo("</table>");
?>
