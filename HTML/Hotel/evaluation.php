<?php
mysql_connect("localhost","root","");
mysql_select_db("bac2018");
$id=$_post["id"];
$r1=$_post["r1"];
$r2=$_post["r2"];
$cb1=$_post["cb1"];
$cb2=$_post["cb2"];
$cb3=$_post["cb3"];
$cb=0;
if (isset($cb1))$cb=$cb+$cb1;
if (isset($cb2))$cb=$cb+$cb2;
if (isset($cb3))$cb=$cb+$cb3;
$date="date(y-m-d)";
$req=mysql_query("select * from evaluation where IdHote='$id' and DateEval='$date'");
if(mysql_num_rows($req)!=0) echo("Cet hotel déja évalué !");
else{
$req=mysql_query("insert into evaluation values('$date','$id','$r1','$r2','$cb')");
if ($req==true) echo("Evaluation enregistrée avec succes");}
echo("<table border=1>
        <tr>
            <td><b>N°</b></td>
            <td><b>Hotel</b></td>
            <td><b>Accueil</b></td>
            <td><b>Restauration</b></td>
            <td><b>Extra</b></td>
        </tr>");
$req=mysql_query("select NomHotel , AVG(NoteAccueil) , AVG(NoteRest) , AVG(NoteExtra)
from Hotel h, Evaluation e where e.IdHotel=h.IdHotel group by(Nom Hotel)");
$i=1;
while($t=mysql_fatch_array($req)){
echo"<tr>
<td>".$i."</td>
<td>".$t[0]."</td>
<td>".$t[1]."</td>
<td>".$t[2]."</td>
<td>".$t[3]."</td>
</tr>";
$i++;}
echo"</table>";
?>