<?php
mysql_connect("localhost","root","");
mysql_select_db("bac2013"); 
$req=mysql_query("select Libelle , (count(NumEleve)/count(Numero))*100 from Eleve e , Matiere m , note n where m.code=n.codematiere group by(Libelle)") or die(mysql_error());
echo("<table>
        <tr>
        <td>Matiere</td>
        <td>nombre de saisie par %</td>
        </tr>");
while($t=mysql_fetch_array(($req))){
    echo("<tr> 
            <td>".$t[0]."</td>
            <td>".$t[1]."%"."</td>
        </tr>");
}
echo("</table>");
?> 