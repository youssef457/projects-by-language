<?php
mysql_connect("localhost", "root", "");
mysql_select_db("BD2014_8H");
$req = mysql_query("select p.MAT, NOM, PRENOM, DATECONS, DATERDV, DETAILCONS from patient p, consultation c where p.MAT = c.MAT order by DATECONS desc") or die(mysql_error());
echo("<table border='1'>
        <tr>
            <th>Matricule</th>
            <th>Nom</th>
            <th>Prénom</th>
            <th>Date Consultation</th>
            <th>Prochain RDV</th>
            <th>Détail</th>
        </tr>");
while ($t = mysql_fetch_array($req)) {
    echo("<tr>
            <td>".$t[0]."</td>
            <td>".$t[1]."</td>
            <td>".$t[2]."</td>
            <td>".$t[3]."</td>
            <td>".$t[4]."</td>
            <td>".$t[5]."</td>
          </tr>");
}
echo("</table>");
?>
