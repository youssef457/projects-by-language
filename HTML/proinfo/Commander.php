<?php
mysql_connect("localhost","root","");
mysql_select_db("bdproinf");
$pnom=$_POST["pnom"];
$nom=$_POST["nom"];
$qn=$_POST["qn"];
$req=mysql_query("select * from articles where Nom='$nom'") or die(mysql_error());
if(mysql_num_rows($req)!=0) die("Article déja existant");
$req=mysql_query("insert into Commande values('','$pnom','$nom','$qn')") or die(mysql_error());
if($req) echo("Commande ajouter avec succes");
$req=mysql_query("select pu from articles where Nom='$pnom'") or die(mysql_error());
$t=mysql_fetch_array($req);
$prix=$t[0];
$prixtot=$prix*$qn;
echo("
    <fieldset>
            <legend><b><center>Facture N°:</center></b></legend>
            <table>
                <tr>
                    <td><b>Nom et prénom :</b></td>
                    <td><input type=text value='$nom'></td>
                    <td><b>Prix unitaire :</b></td>
                    <td><input type=text value='$prix'></td>
                </tr>
                <tr>
                    <td><b>Produit :</b></td>
                    <td><input type=text value='$pnom'></td>
                    <td><b>Quantité :</b></td>
                    <td><input type=text value='$qn'></td>
                </tr>
                <tr>
                    <td><b>Montant à payer:</b></td>
                    <td><input type=text value='$prixtot'></td>
                </tr>
            </table>
        </form>
    </fieldset>
</body>
</html>");
?>