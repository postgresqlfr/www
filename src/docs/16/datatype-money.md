<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>8.2. Types monétaires</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="datatype-numeric.html" title="8.1. Types numériques" /><link rel="next" href="datatype-character.html" title="8.3. Types caractère" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Types monétaires</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datatype-numeric.html" title="8.1. Types numériques">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datatype.html" title="Chapitre 8. Types de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datatype-character.html" title="8.3. Types caractère">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">8.1. Types numériques </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 8.3. Types caractère</td></tr></table></div><div class="sect1" id="DATATYPE-MONEY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">8.2. Types monétaires <a href="#DATATYPE-MONEY" class="id_link">#</a></h2></div></div></div><p>
    Le type <code class="type">money</code> stocke un montant en devise avec un nombre fixe
    de décimales. Voir le <a class="xref" href="datatype-money.html#DATATYPE-MONEY-TABLE" title="Tableau 8.3. Types monétaires">Tableau 8.3</a>. La précision
    de la partie fractionnée est déterminée par le paramètre <a class="xref" href="runtime-config-client.html#GUC-LC-MONETARY">lc_monetary</a> de la base de données. L'échelle indiquée dans
    la table suppose qu'il y a deux chiffres dans la partie fractionnée. De
    nombreux formats sont acceptés en entrée, dont les entiers et les nombres
    à virgule flottante, ainsi que les formats classiques de devises, comme
    <code class="literal">'$1,000.00'</code>. Le format de sortie est généralement dans
    le dernier format, mais dépend de la locale.
   </p><div class="table" id="DATATYPE-MONEY-TABLE"><p class="title"><strong>Tableau 8.3. Types monétaires</strong></p><div class="table-contents"><table class="table" summary="Types monétaires" border="1"><colgroup><col /><col /><col /><col /></colgroup><thead><tr><th>Nom</th><th>Taille de stockage</th><th>Description</th><th>Étendue</th></tr></thead><tbody><tr><td><code class="type">money</code></td><td>8 octets</td><td>montant monétaire</td><td>-92233720368547758.08 à +92233720368547758.07</td></tr></tbody></table></div></div><br class="table-break" /><p>
    Comme la sortie de type de données est sensible à la locale, la recharge
    de données de type <code class="type">money</code> dans une base de données pourrait ne
    pas fonctionner si la base a une configuration différente pour
    <code class="varname">lc_monetary</code>. Pour éviter les problèmes, avant de
    restaurer une sauvegarde dans une nouvelle base de données, assurez-vous
    que <code class="varname">lc_monetary</code> a la même valeur ou une valeur
    équivalente à celle de la base qui a été sauvegardée.
   </p><p>
    Les valeurs de types <code class="type">numeric</code>, <code class="type">int</code> et
    <code class="type">bigint</code> peuvent être converties en type <code class="type">money</code>. La
    conversion à partir du type <code class="type">real</code> et <code class="type">double
    precision</code> peut être faite en convertissant tout d'abord vers le
    type <code class="type">numeric</code>. Par exemple :
</p><pre class="programlisting">
SELECT '12.34'::float8::numeric::money;
    </pre><p>
    Néanmoins, ce n'est pas recommandé. Les nombres à virgules flottantes ne
    doivent pas être utilisés pour gérer de la monnaie à cause des erreurs
    potentielles d'arrondis.
   </p><p>
    Une valeur <code class="type">money</code> peut être convertie en <code class="type">numeric</code>
    sans perdre de précision. Les conversions vers d'autres types peuvent
    potentiellement perdre en précision et doivent aussi se faire en deux
    étapes :
    </p><pre class="programlisting">
SELECT '52093.89'::money::numeric::float8;
    </pre><p>
   </p><p>
    La division d'une valeur de type <code class="type">money</code> par une valeur de type
    entier est réalisée en tronquant la partie décimale. Pour obtenir un
    résultat arrondi, il faut diviser par une valeur en virgule flottante ou
    convertir la valeur de type <code class="type">money</code> en <code class="type">numeric</code>
    avant de réaliser la division. Il faudra ensuite convertir vers le type
    <code class="type">money</code>. (Cette dernière méthode est préférable pour éviter de
    perdre en précision.) Quand une valeur de type <code class="type">money</code> est
    divisée par une autre valeur de type <code class="type">money</code>, le résultat est
    du type <code class="type">double precision</code> (c'est-à-dire un nombre pur, pas une
    monnaie). Les unités de monnaie s'annulent dans la division.
   </p></div></div></body></html>