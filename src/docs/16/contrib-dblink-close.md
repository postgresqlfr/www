---
title: "dblink_close"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_close</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-close.html">18</a> / <a href="../17/contrib-dblink-close.html">17</a> / <strong>16</strong> / <a href="../15/contrib-dblink-close.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-fetch.html" title="dblink_fetch">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.12. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-get-connections.html" title="dblink_get_connections">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_fetch </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_get_connections</td></tr></table></div><a id="CONTRIB-DBLINK-CLOSE"></a><div class="titlepage"></div><a id="id-1.11.7.23.12.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_close</span>

<div class="pgContent"><p>dblink_close — ferme un curseur sur une base de données distante</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_close(text cursorname [, bool fail_on_error]) returns text
    dblink_close(text connname, text cursorname [, bool fail_on_error]) returns text
   </pre></div>

## Description { id="id-1.11.7.23.12.5" }

<div class="pgContent"><p>
    <code class="function">dblink_close</code> ferme un curseur précédemment ouvert
    avec <code class="function">dblink_open</code>.
   </p></div>

## Arguments { id="id-1.11.7.23.12.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Le nom de la connexion à utiliser ; ce paramètre doit être omis pour
       utiliser une connexion sans nom.
      </p></dd><dt><span class="term"><em class="parameter"><code>cursorname</code></em></span></dt><dd><p>
       Nom du curseur à fermer.
      </p></dd><dt><span class="term"><em class="parameter"><code>fail_on_error</code></em></span></dt><dd><p>
       Si true (valeur par défaut en cas d'omission), une erreur distante
       est reportée localement comme une erreur. Dans le cas contraire, un
       message d'erreur distant est traité localement comme un message de type
       NOTICE, et la valeur de retour est positionnée à
       <code class="literal">ERROR</code>.
      </p></dd></dl></div></div>

## Valeur de retour { id="id-1.11.7.23.12.7" }

<div class="pgContent"><p>
    Renvoie le statut, soit <code class="literal">OK</code> soit
    <code class="literal">ERROR</code>.
   </p></div>

## Notes { id="id-1.11.7.23.12.8" }

<div class="pgContent"><p>
    Si <code class="function">dblink_open</code> a ouvert un bloc de transaction
    explicite, et que c'est le dernier curseur ouvert restant dans cette
    connexion, <code class="function">dblink_close</code> exécute le
    <code class="command">COMMIT</code> correspondant.
   </p></div>

## Exemple { id="id-1.11.7.23.12.9" }

<div class="pgContent"><pre class="screen">
SELECT dblink_connect('dbname=postgres options=-csearch_path=');
 dblink_connect
----------------
 OK
(1 row)

SELECT dblink_open('foo', 'select proname, prosrc from pg_proc');
 dblink_open
-------------
 OK
(1 row)

SELECT dblink_close('foo');
 dblink_close
--------------
 OK
(1 row)
   </pre></div>
