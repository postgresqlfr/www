---
title: "dblink_error_message"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_error_message</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-error-message.html">18</a> / <strong>17</strong> / <a href="../16/contrib-dblink-error-message.html">16</a> / <a href="../15/contrib-dblink-error-message.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-get-connections.html" title="dblink_get_connections">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.11. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-send-query.html" title="dblink_send_query">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_get_connections </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_send_query</td></tr></table></div><a id="CONTRIB-DBLINK-ERROR-MESSAGE"></a><div class="titlepage"></div><a id="id-1.11.7.22.16.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_error\_message</span>

<div class="pgContent"><p>dblink_error_message — récupère le dernier message d'erreur sur la connexion
    nommée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_error_message(text connname) returns text
   </pre></div>

## Description { id="id-1.11.7.22.16.5" }

<div class="pgContent"><p>
    <code class="function">dblink_error_message</code> récupère le dernier message
    d'erreur sur une connexion donnée.
   </p></div>

## Arguments { id="id-1.11.7.22.16.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Nom de la connexion à utiliser.
      </p></dd></dl></div></div>

## Return Value { id="id-1.11.7.22.16.7" }

<div class="pgContent"><p>
    Renvoie le dernier message, ou <code class="literal">OK</code> s'il n'y a pas eu
    d'erreur sur cette connexion.
   </p></div>

## Notes { id="id-1.11.7.22.16.8" }

<div class="pgContent"><p>
    Quand des requêtes asynchrones sont initiées par
    <code class="function">dblink_send_query</code>, le message d'erreur associé avec
    la connexion pourrait ne pas être mis à jour tant que le message de
    réponse du serveur n'est pas consommé. Ceci signifie typiquement que
    <code class="function">dblink_is_busy</code> ou
    <code class="function">dblink_get_result</code> doivent être appelés avant
    <code class="function">dblink_error_message</code>, pour que toute erreur générée
    par la requête asynchrone soit visible.
   </p></div>

## Exemple { id="id-1.11.7.22.16.9" }

<div class="pgContent"><pre class="programlisting">
    SELECT dblink_error_message('dtest1');
   </pre></div>
