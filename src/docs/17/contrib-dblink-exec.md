---
title: "dblink_exec"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_exec</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-exec.html">18</a> / <strong>17</strong> / <a href="../16/contrib-dblink-exec.html">16</a> / <a href="../15/contrib-dblink-exec.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-function.html" title="dblink">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.11. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-open.html" title="dblink_open">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_open</td></tr></table></div><a id="CONTRIB-DBLINK-EXEC"></a><div class="titlepage"></div><a id="id-1.11.7.22.11.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_exec</span>

<div class="pgContent"><p>dblink_exec — exécute une commande sur une base de données
    distante</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_exec(text connname, text sql [, bool fail_on_error]) returns text
    dblink_exec(text connstr, text sql [, bool fail_on_error]) returns text
    dblink_exec(text sql [, bool fail_on_error]) returns text
   </pre></div>

## Description { id="id-1.11.7.22.11.5" }

<div class="pgContent"><p>
    <code class="function">dblink_exec</code> exécute une commande (c'est-à-dire toute
    instruction SQL qui ne renvoie pas de lignes) dans une base de données
    distante.
   </p><p>
    Quand deux arguments de type <code class="type">text</code> sont fournis, le premier
    est d'abord considéré comme nom d'une connexion persistante ; si cette
    connexion est trouvée, la commande est exécutée sur cette connexion. Dans
    le cas contraire, le premier argument est traitée comme une chaîne de
    connexion pour <code class="function">dblink_connect</code>, et la connexion
    indiquée n'est maintenue que pour la durée d'exécution de cette
    commande.
   </p></div>

## Arguments { id="id-1.11.7.22.11.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Le nom de la connexion à utiliser ; ce paramètre doit être omis
       pour utiliser une connexion sans nom.
      </p></dd><dt><span class="term"><em class="parameter"><code>connstr</code></em></span></dt><dd><p>
       Une chaîne de connexion similaire à celle décrite précédemment pour
       <code class="function">dblink_connect</code>.
      </p></dd><dt><span class="term"><em class="parameter"><code>sql</code></em></span></dt><dd><p>
       La commande SQL à exécuter sur la base de données
       distante ; par exemple
       <code class="literal">INSERT INTO foo VALUES(0, 'a', '{"a0","b0","c0"}')</code>.
      </p></dd><dt><span class="term"><em class="parameter"><code>fail_on_error</code></em></span></dt><dd><p>
       Si true (valeur par défaut en cas d'omission), une erreur distante
       est reportée localement comme une erreur locale. Dans le cas contraire, un
       message d'erreur distant est traité localement comme un message de type
       NOTICE, et la valeur de retour de la fonction est positionné à
       <code class="literal">ERROR</code>.
      </p></dd></dl></div></div>

## Valeur de retour { id="id-1.11.7.22.11.7" }

<div class="pgContent"><p>
    Renvoie le statut de la commande ou <code class="literal">ERROR</code> en cas
    d'échec.
   </p></div>

## Exemple { id="id-1.11.7.22.11.8" }

<div class="pgContent"><pre class="screen">
SELECT dblink_connect('dbname=dblink_test_standby');
 dblink_connect
----------------
 OK
(1 row)

SELECT dblink_exec('insert into foo values(21, ''z'', ''{"a0","b0","c0"}'');');
   dblink_exec
-----------------
 INSERT 943366 1
(1 row)

SELECT dblink_connect('myconn', 'dbname=regression');
 dblink_connect
----------------
 OK
(1 row)

SELECT dblink_exec('myconn', 'insert into foo values(21, ''z'', ''{"a0","b0","c0"}'');');
   dblink_exec
------------------
 INSERT 6432584 1
(1 row)

SELECT dblink_exec('myconn', 'insert into pg_class values (''foo'')',false);
NOTICE:  sql error
DETAIL:  ERROR:  null value in column "relnamespace" violates not-null constraint

 dblink_exec
-------------
 ERROR
(1 row)
   </pre></div>
