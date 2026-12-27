---
title: "dblink_get_notify"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_get_notify</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-get-notify.html">18</a> / <strong>17</strong> / <a href="../16/contrib-dblink-get-notify.html">16</a> / <a href="../15/contrib-dblink-get-notify.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-is-busy.html" title="dblink_is_busy">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.11. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-get-result.html" title="dblink_get_result">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_is_busy </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_get_result</td></tr></table></div><a id="CONTRIB-DBLINK-GET-NOTIFY"></a><div class="titlepage"></div><a id="id-1.11.7.22.19.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_get\_notify</span>

<div class="pgContent"><p>dblink_get_notify — récupère les notifications asynchrones sur une
    connexion</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_get_notify() returns setof (notify_name text, be_pid int, extra text)
    dblink_get_notify(text connname) returns setof (notify_name text, be_pid int, extra text)
   </pre></div>

## Description { id="id-1.11.7.22.19.5" }

<div class="pgContent"><p>
    <code class="function">dblink_get_notify</code> récupère les notifications soit
    sur une connexion anonyme (sans nom), soit sur une connexion nommée si le
    nom est précisé. Pour recevoir des notifications via dblink,
    <code class="function">LISTEN</code> doit d'abord être lancé en utilisant
    <code class="function">dblink_exec</code>. Pour les détails, voir <a class="xref" href="sql-listen.html" title="LISTEN"><span class="refentrytitle">LISTEN</span></a> et <a class="xref" href="sql-notify.html" title="NOTIFY"><span class="refentrytitle">NOTIFY</span></a>.
   </p></div>

## Arguments { id="id-1.11.7.22.19.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Le nom d'une connexion nommée qui veut récupérer les notifications.
      </p></dd></dl></div></div>

## Valeur de retour { id="id-1.11.7.22.19.7" }

<div class="pgContent"><p>Renvoie <code class="type">setof (notify_name text, be_pid int, extra text)</code>
    ou un ensemble vide.</p></div>

## Exemple { id="id-1.11.7.22.19.8" }

<div class="pgContent"><pre class="screen">
SELECT dblink_exec('LISTEN virtual');
 dblink_exec
-------------
 LISTEN
(1 row)

SELECT * FROM dblink_get_notify();
 notify_name | be_pid | extra
-------------+--------+-------
(0 rows)

NOTIFY virtual;
NOTIFY

SELECT * FROM dblink_get_notify();
 notify_name | be_pid | extra
-------------+--------+-------
 virtual     |   1229 |
(1 row)
   </pre></div>
