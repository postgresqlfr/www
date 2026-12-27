---
title: "dblink_disconnect"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_disconnect</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-disconnect.html">18</a> / <a href="../17/contrib-dblink-disconnect.html">17</a> / <strong>16</strong> / <a href="../15/contrib-dblink-disconnect.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-connect-u.html" title="dblink_connect_u">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.12. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-function.html" title="dblink">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_connect_u </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink</td></tr></table></div><a id="CONTRIB-DBLINK-DISCONNECT"></a><div class="titlepage"></div><a id="id-1.11.7.23.7.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_disconnect</span>

<div class="pgContent"><p>dblink_disconnect — ferme une connexion persistante vers une base de données
    distante.</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_disconnect() returns text
    dblink_disconnect(text connname) returns text
   </pre></div>

## Description { id="id-1.11.7.23.7.5" }

<div class="pgContent"><p>
    <code class="function">dblink_disconnect()</code> ferme une connexion ouverte
    par <code class="function">dblink_connect()</code>. La forme sans argument
    ferme une connexion non nommée.
   </p></div>

## Arguments { id="id-1.11.7.23.7.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Le nom de la connexion à fermer
      </p></dd></dl></div></div>

## Valeur de retour { id="id-1.11.7.23.7.7" }

<div class="pgContent"><p>
    Renvoie le statut qui est toujours <code class="literal">OK</code> (puisque toute
    erreur amène la fonction à lever une erreur, sans retour).
   </p></div>

## Exemple { id="id-1.11.7.23.7.8" }

<div class="pgContent"><pre class="screen">
SELECT dblink_disconnect();
  dblink_disconnect
 -------------------
  OK
 (1 row)

 SELECT dblink_disconnect('myconn');
  dblink_disconnect
 -------------------
  OK
 (1 row)
   </pre></div>
