---
title: "dblink_get_result"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_get_result</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-get-result.html">18</a> / <a href="../17/contrib-dblink-get-result.html">17</a> / <strong>16</strong> / <a href="../15/contrib-dblink-get-result.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-get-notify.html" title="dblink_get_notify">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.12. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-cancel-query.html" title="dblink_cancel_query">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_get_notify </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_cancel_query</td></tr></table></div><a id="CONTRIB-DBLINK-GET-RESULT"></a><div class="titlepage"></div><a id="id-1.11.7.23.18.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_get\_result</span>

<div class="pgContent"><p>dblink_get_result — récupère le résultat d'une requête asynchrone</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_get_result(text connname [, bool fail_on_error]) returns setof record
   </pre></div>

## Description { id="id-1.11.7.23.18.5" }

<div class="pgContent"><p>
    <code class="function">dblink_get_result</code> récupère le résultat d'une
    requête asynchrone précédemment envoyée avec
    <code class="function">dblink_send_query</code>. Si la requête n'est pas
    terminée, <code class="function">dblink_get_result</code> en attend la fin.
   </p></div>

## Arguments { id="id-1.11.7.23.18.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Le nom de la connexion à utiliser.
      </p></dd><dt><span class="term"><em class="parameter"><code>fail_on_error</code></em></span></dt><dd><p>
       Si true (valeur par défaut en cas d'omission), une erreur distante
       est reportée localement comme une erreur locale. Dans le cas contraire, un
       message d'erreur distant est traité localement comme un message de type
       NOTICE, et la fonction ne retourne aucune ligne.
      </p></dd></dl></div></div>

## Valeur de retour { id="id-1.11.7.23.18.7" }

<div class="pgContent"><p>
    Pour une requête asynchrone (c'est-à-dire une instruction SQL renvoyant des
    lignes), la fonction renvoie les lignes produites par la requête. Pour
    utiliser cette fonction, il faut spécifier l'ensemble des colonnes
    attendues, comme indiqué pour <code class="function">dblink</code>.
   </p><p>
    Pour une commande asynchrone (c'est-à-dire une instruction SQL ne renvoyant aucune
    ligne), la fonction renvoie une seule ligne avec une colonne texte
    contenant la chaîne de statut de la commande. Il est impératif
    d'indiquer dans la clause <code class="literal">FROM</code> appelante que le résultat
    est constitué d'une unique colonne texte .
   </p></div>

## Notes { id="id-1.11.7.23.18.8" }

<div class="pgContent"><p>
    Cette fonction <span class="emphasis"><em>doit</em></span> être appelée si
    <code class="function">dblink_send_query</code> a renvoyé 1. Elle doit l'être
    une fois pour chaque requête envoyée, et une fois de plus pour obtenir
    un ensemble vide, avant de pouvoir utiliser à nouveau la connexion.
   </p><p>
    Lorsqu'on utilise <code class="function">dblink_send_query</code> et
    <code class="function">dblink_get_result</code>, <span class="application">dblink</span> récupère
    l'intégralité de la requête avant de les renvoyer au système local. Si la requête
    renvoie un grand nombre de lignes, cela peut conduire à une surcharge temporaire
    de la mémoire dans la session locale. Il peut être préférable d'ouvrir un curseur
    avec <code class="function">dblink_open</code> puis de récupérer un nombre gérable de lignes.
    Sinon, vous pouvez utiliser un simple <code class="function">dblink()</code>, qui évite la
    surcharge de la mémoire en mettant en attente de gros ensembles de résultats sur disque.
   </p></div>

## Exemple { id="id-1.11.7.23.18.9" }

<div class="pgContent"><pre class="screen">
contrib_regression=# SELECT dblink_connect('dtest1', 'dbname=contrib_regression');
 dblink_connect
----------------
 OK
(1 row)

contrib_regression=# SELECT * FROM
contrib_regression-# dblink_send_query('dtest1', 'select * from foo where f1 &lt; 3') AS t1;
 t1
----
  1
(1 row)

contrib_regression=# SELECT * FROM dblink_get_result('dtest1') AS t1(f1 int, f2 text, f3 text[]);
 f1 | f2 |     f3
----+----+------------
  0 | a  | {a0,b0,c0}
  1 | b  | {a1,b1,c1}
  2 | c  | {a2,b2,c2}
(3 rows)

contrib_regression=# SELECT * FROM dblink_get_result('dtest1') AS t1(f1 int, f2 text, f3 text[]);
 f1 | f2 | f3
----+----+----
(0 rows)

contrib_regression=# SELECT * FROM
contrib_regression-# dblink_send_query('dtest1', 'select * from foo where f1 &lt; 3; select * from foo where f1 &gt; 6') AS t1;
 t1
----
  1
(1 row)

contrib_regression=# SELECT * FROM dblink_get_result('dtest1') AS t1(f1 int, f2 text, f3 text[]);
 f1 | f2 |     f3
----+----+------------
  0 | a  | {a0,b0,c0}
  1 | b  | {a1,b1,c1}
  2 | c  | {a2,b2,c2}
(3 rows)

contrib_regression=# SELECT * FROM dblink_get_result('dtest1') AS t1(f1 int, f2 text, f3 text[]);
 f1 | f2 |      f3
----+----+---------------
  7 | h  | {a7,b7,c7}
  8 | i  | {a8,b8,c8}
  9 | j  | {a9,b9,c9}
 10 | k  | {a10,b10,c10}
(4 rows)

contrib_regression=# SELECT * FROM dblink_get_result('dtest1') AS t1(f1 int, f2 text, f3 text[]);
 f1 | f2 | f3
----+----+----
(0 rows)
   </pre></div>
