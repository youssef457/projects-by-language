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
        $c=mysql_query("insert into offre valurs('$cin','$a','$prix')");
        if($b==true and $c==true)
        echo("Offre enregistrée pour ce nouveau client")
    }
    else{
        $d=mysql_query("insert into client valurs('$cin','$nom','$prenom','$tel')");
        $f=mysql_query("insert into offre valurs('$cin','$a','$prix')");
        $g=mysql_query("insert into article('$a','$prix')")
        if(d==true and f==true and g==true)
        echo("Nouvelle offre enregistrée")
    else{
        $h=mysql_query("update offre set PRIXBASE='$prix'")
    }
    }
    
}
?>