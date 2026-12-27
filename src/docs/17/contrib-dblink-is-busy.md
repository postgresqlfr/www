---
title: "dblink_is_busy"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_is_busy</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-is-busy.html">18</a> / <strong>17</strong> / <a href="../16/contrib-dblink-is-busy.html">16</a> / <a href="../15/contrib-dblink-is-busy.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-send-query.html" title="dblink_send_query">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.11. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-get-notify.html" title="dblink_get_notify">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_send_query </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_get_notify</td></tr></table></div><a id="CONTRIB-DBLINK-IS-BUSY"></a><div class="titlepage"></div><a id="id-1.11.7.22.18.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_is\_busy</span>

<div class="pgContent"><p>dblink_is_busy — vérifie si la connexion est occupée par le traitement d'une requête
    asynchrone</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_is_busy(text connname) returns int
   </pre></div>

## Description { id="id-1.11.7.22.18.5" }

<div class="pgContent"><p>
    <code class="function">dblink_is_busy</code> teste si une requête asynchrone est
    en cours d'exécution.
   </p></div>

## Arguments { id="id-1.11.7.22.18.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Le nom de la connexion à vérifier.
      </p></dd></dl></div></div>

## Valeur de retour { id="id-1.11.7.22.18.7" }

<div class="pgContent"><p>
    Renvoie 1 si la connexion est occupée, 0 dans le cas contraire.
    Si cette fonction renvoie 0, il est garanti que l'appel à
    <code class="function">dblink_get_result</code> ne bloque pas.
   </p></div>

## Exemple { id="id-1.11.7.22.18.8" }

<div class="pgContent"><pre class="programlisting">
    SELECT dblink_is_busy('dtest1');
   </pre></div>
