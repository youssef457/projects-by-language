<?php
mysql_connect("localhost","root","");
mysql_select_db("bd123456");
$a=$_post["a"];
$b=$_post["b"];
$r=mysql_query("select* from client where ncin="$a"");
if mysql_num_rows($r)==0
echo("nein inexisistant-");
?>