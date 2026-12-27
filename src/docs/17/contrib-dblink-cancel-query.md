---
title: "dblink_cancel_query"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_cancel_query</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-cancel-query.html">18</a> / <strong>17</strong> / <a href="../16/contrib-dblink-cancel-query.html">16</a> / <a href="../15/contrib-dblink-cancel-query.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-get-result.html" title="dblink_get_result">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.11. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-get-pkey.html" title="dblink_get_pkey">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_get_result </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_get_pkey</td></tr></table></div><a id="CONTRIB-DBLINK-CANCEL-QUERY"></a><div class="titlepage"></div><a id="id-1.11.7.22.21.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_cancel\_query</span>

<div class="pgContent"><p>dblink_cancel_query — annule toute requête en cours d'exécution sur la connexion
    nommée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_cancel_query(text connname) returns text
   </pre></div>

## Description { id="id-1.11.7.22.21.5" }

<div class="pgContent"><p>
    <code class="function">dblink_cancel_query</code> tente d'annuler toute requête
    en cours d'exécution sur la connexion nommée. La réussite de
    la fonction n'est pas assurée (la requête distante pourrait, par exemple,
    être déjà terminée). Une demande d'annulation augmente simplement
    la probabilité que la requête échoue rapidement. Le protocole de requête
    normal doit toujours être terminé, par exemple en appelant
    <code class="function">dblink_get_result</code>.
   </p></div>

## Arguments { id="id-1.11.7.22.21.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Le nom de la connexion à utiliser.
      </p></dd></dl></div></div>

## Valeur de retour { id="id-1.11.7.22.21.7" }

<div class="pgContent"><p>
    Renvoie <code class="literal">OK</code> si la demande d'annulation a été
    envoyée, ou le texte d'un message d'erreur en cas d'échec.
   </p></div>

## Exemple { id="id-1.11.7.22.21.8" }

<div class="pgContent"><pre class="programlisting">
    SELECT dblink_cancel_query('dtest1');
   </pre></div>
