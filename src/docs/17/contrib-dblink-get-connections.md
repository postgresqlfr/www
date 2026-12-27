---
title: "dblink_get_connections"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_get_connections</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-get-connections.html">18</a> / <strong>17</strong> / <a href="../16/contrib-dblink-get-connections.html">16</a> / <a href="../15/contrib-dblink-get-connections.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-close.html" title="dblink_close">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.11. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-error-message.html" title="dblink_error_message">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_close </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_error_message</td></tr></table></div><a id="CONTRIB-DBLINK-GET-CONNECTIONS"></a><div class="titlepage"></div><a id="id-1.11.7.22.15.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_get\_connections</span>

<div class="pgContent"><p>dblink_get_connections — renvoie les noms de toutes les connexions nommées
    ouvertes</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_get_connections() returns text[]
   </pre></div>

## Description { id="id-1.11.7.22.15.5" }

<div class="pgContent"><p>
    <code class="function">dblink_get_connections</code> renvoie un tableau contenant
    le nom de toutes les connexions nommées ouvertes de
    <code class="filename">dblink</code>.
   </p></div>

## Valeur de retour { id="id-1.11.7.22.15.6" }

<div class="pgContent"><p>Renvoie un tableau texte des noms des connexions, ou NULL s'il n'y
    en a pas.</p></div>

## Exemple { id="id-1.11.7.22.15.7" }

<div class="pgContent"><pre class="programlisting">
   SELECT dblink_get_connections();
   </pre></div>
