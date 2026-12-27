---
title: "8.20. Type pg_lsn"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Type <code class="type">pg_lsn</code></span><div class="supported-versions">Supported Versions: <a href="../18/datatype-pg-lsn.html">18</a> / <strong>17</strong> / <a href="../16/datatype-pg-lsn.html">16</a> / <a href="../15/datatype-pg-lsn.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datatype-oid.html" title="8.19. Types identifiant d'objet">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datatype.html" title="Chapitre 8. Types de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datatype-pseudo.html" title="8.21. Pseudo-Types">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">8.19. Types identifiant d'objet </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 8.21. Pseudo-Types</td></tr></table></div></div>

## 8\.20\. Type <code class="type">pg\_lsn</code> { id="DATATYPE-PG-LSN" }

<div class="pgContent"><a id="id-1.5.7.28.2" class="indexterm"></a><p>
    Le type de données <code class="type">pg_lsn</code> peut être utilisé pour stocker des
    données LSN (Log Sequence Number ou Numéro de Séquence de Journal), qui
    sont un pointeur vers une position dans les journaux de transactions. Ce
    type est une représentation de <code class="type">XLogRecPtr</code> et un type système
    interne de <span class="productname">PostgreSQL</span>.
   </p><p>
    En interne, un LSN est un entier sur 64 bits, représentant une position
    d'octet dans le flux des journaux de transactions.  Il est affiché comme
    deux nombres hexadécimaux allant jusqu'à 8 caractères chacun, séparés par
    un slash. Par exemple, <code class="literal">16/B374D848</code>.  Le type
    <code class="type">pg_lsn</code> gère les opérateurs de comparaison standard, comme
    <code class="literal">=</code> et <code class="literal">&gt;</code>.  Deux LSN peuvent être
    soustraits en utilisant l'opérateur <code class="literal">-</code>.  Le résultat est
    le nombre d'octets séparant ces deux emplacements dans les journaux de
    transactions. De plus, un nombre d'octets peut être additionné ou
    soustrait à un LSN en utilisant respectivement les opérateurs <code class="literal">+
    (pg_lsn,numeric)</code> et <code class="literal">-(pg_lsn,numeric)</code>. Notez
    que le LSN calculé sera dans l'intervalle de type <code class="type">pg_lsn</code>,
    i.e. entre <code class="literal">0/0</code> et
    <code class="literal">FFFFFFFF/FFFFFFFF</code>.
   </p></div>
