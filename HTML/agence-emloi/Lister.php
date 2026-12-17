<?php
mysql_connect("localhost","root","");
mysql_select_db("bac2013_10h30");
$dom=$_POST["dom"];
$ville=$_POST["ville"];
$req=mysql_query("select * from offre where VilleEntreprise='$ville' or DomaineOffre='$dom'") or die(mysql_error());
if(mysql_num_rows($req)==0) { die("Désolé , il n'y a pas d'offres pour ce domain et/ou cette ville");}

if (mysql_num_rows($req)!=0){
    
    echo("<table>
            <tr>
                <th colspan=5>Liste des Offre</th>
            </tr>
            <tr>
                <th>Ref</th>
                <th>LibelleEntreprise</th>
                <th>DomaineOffre</td>
                <th>NombrePostes</th>
                <th>VilleEntreprise</th>
            </tr>");
    while($t=mysql_fetch_array($req)){
        echo("
            <tr>
                <td>".$t[0]."</td>
                <td>".$t[1]."</td>
                <td>".$t[2]."</td>
                <td>".$t[3]."</td>
                <td>".$t[4]."</td>
            </tr>");

    }
}
?>