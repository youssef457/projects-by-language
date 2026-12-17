<?php
mysql_connect("localhost","root")
mysql_select_db("654321")
$cin=$_POST['cin'];
$nom=$_POST['nom'];
$pnom=$_POST['pnom'];
$tel=$_POST['tel'];
$a=$_POST['a'];
$prix=$_POST['prix'];
$r=mysql_query("select * from article where PRIXBASE<'$prix'");
if mysql_num_rows($r)!=0
echo("Offre rejetée");
else
{
    $y=mysql_query("select * from client where CIN='$cin' and NOM='$nom' and PRENOM='$pnom' and TEL='$tel'");
    if mysql_query($y)==0{
        $b=mysql_query("insert into client valurs('$cin','$nom','$prenom','$tel')");
        $c=mysql_query("insert into client valurs('$cin','$a','$prenom','$tel')");
        if($b==true and $c==true)
        echo("Offre enregistrée pour ce nouveau client")
    }
    else{
        $z=mysql_query("select * from offre where CIN='$cin' and CODE='$a'");
        if(mysql_num_rows($z)==0){
            $d=mysql_query("insert into offre values('$cin','$a','$prix')");
            if($d==true)
            echo("Nouvelle offre enregistrée");
        }
        else{
            $e=mysql_query("update offre set PRIXPROPOSE='$prix' where CIN='$cin' and CODE='$a'");
            if($e==true)
            echo("Offre mise à jour");
        }
    }
    
}
?>