---
title: "dblink_fetch"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_fetch</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-fetch.html">18</a> / <a href="../17/contrib-dblink-fetch.html">17</a> / <strong>16</strong> / <a href="../15/contrib-dblink-fetch.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-open.html" title="dblink_open">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.12. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-close.html" title="dblink_close">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_open </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_close</td></tr></table></div><a id="CONTRIB-DBLINK-FETCH"></a><div class="titlepage"></div><a id="id-1.11.7.23.11.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_fetch</span>

<div class="pgContent"><p>dblink_fetch — renvoie des lignes à partir d'un curseur ouvert sur une
    base de données distante</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_fetch(text cursorname, int howmany [, bool fail_on_error]) returns setof record
    dblink_fetch(text connname, text cursorname, int howmany [, bool fail_on_error]) returns setof record
   </pre></div>

## Description { id="id-1.11.7.23.11.5" }

<div class="pgContent"><p>
    <code class="function">dblink_fetch</code> récupère des lignes à partir d'un
    curseur déjà ouvert par <code class="function">dblink_open</code>.
   </p></div>

## Arguments { id="id-1.11.7.23.11.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Nom de la connexion à utiliser ; ce paramètre doit être omis pour
       utiliser une connexion sans nom.
      </p></dd><dt><span class="term"><em class="parameter"><code>cursorname</code></em></span></dt><dd><p>
       Le nom du curseur à partir duquel récupérer les lignes.
      </p></dd><dt><span class="term"><em class="parameter"><code>howmany</code></em></span></dt><dd><p>
       Nombre maximum de lignes à récupérer. Les
       <em class="parameter"><code>howmany</code></em> lignes suivantes sont récupérées, en
       commençant à la position actuelle du curseur, vers l'avant. Une fois
       le curseur arrivé à la fin, aucune ligne supplémentaire n'est
       renvoyée.
      </p></dd><dt><span class="term"><em class="parameter"><code>fail_on_error</code></em></span></dt><dd><p>
       Si true (valeur par défaut en cas d'omission), une erreur distante
       est reportée localement comme une erreur locale. Dans le cas contraire, un
       message d'erreur distant est traité localement comme un message de type
       NOTICE, et la fonction ne retourne aucune ligne.
      </p></dd></dl></div></div>

## Valeur de retour { id="id-1.11.7.23.11.7" }

<div class="pgContent"><p>
    La fonction renvoie les lignes récupérées à partir du curseur. Pour
    utiliser cette fonction, l'ensemble des colonnes
    attendues doit être spécifié, comme décrit précédemment pour
    <code class="function">dblink</code>.
   </p></div>

## Notes { id="id-1.11.7.23.11.8" }

<div class="pgContent"><p>
    Si le nombre de colonnes de retour spécifiées dans
    la clause <code class="literal">FROM</code>, et le nombre réel de colonnes renvoyées
    par le curseur distant diffèrent, une erreur est remontée. Dans ce cas, le curseur
    distant est tout de même avancé du nombre de lignes indiqué, comme si
    l'erreur n'avait pas eu lieu. Il en est de même pour toute autre erreur
    survenant dans la requête locale après l'exécution
    du <code class="command">FETCH</code> distant.
   </p></div>

## Exemple { id="id-1.11.7.23.11.9" }

<div class="pgContent"><pre class="screen">
SELECT dblink_connect('dbname=postgres options=-csearch_path=');
 dblink_connect
----------------
 OK
(1 row)

SELECT dblink_open('foo', 'select proname, prosrc from pg_proc where proname like ''bytea%''');
 dblink_open
-------------
 OK
(1 row)

SELECT * FROM dblink_fetch('foo', 5) AS (funcname name, source text);
 funcname |  source
----------+----------
 byteacat | byteacat
 byteacmp | byteacmp
 byteaeq  | byteaeq
 byteage  | byteage
 byteagt  | byteagt
(5 rows)

SELECT * FROM dblink_fetch('foo', 5) AS (funcname name, source text);
 funcname  |  source
-----------+-----------
 byteain   | byteain
 byteale   | byteale
 bytealike | bytealike
 bytealt   | bytealt
 byteane   | byteane
(5 rows)

SELECT * FROM dblink_fetch('foo', 5) AS (funcname name, source text);
  funcname  |   source
------------+------------
 byteanlike | byteanlike
 byteaout   | byteaout
(2 rows)

SELECT * FROM dblink_fetch('foo', 5) AS (funcname name, source text);
 funcname | source
----------+--------
(0 rows)
   </pre></div>
