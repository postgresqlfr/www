---
title: "dblink_send_query"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_send_query</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-send-query.html">18</a> / <a href="../17/contrib-dblink-send-query.html">17</a> / <strong>16</strong> / <a href="../15/contrib-dblink-send-query.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-error-message.html" title="dblink_error_message">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.12. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-is-busy.html" title="dblink_is_busy">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_error_message </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_is_busy</td></tr></table></div><a id="CONTRIB-DBLINK-SEND-QUERY"></a><div class="titlepage"></div><a id="id-1.11.7.23.15.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_send\_query</span>

<div class="pgContent"><p>dblink_send_query — envoie une requête asynchrone à une base de données
    distante</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_send_query(text connname, text sql) returns int
   </pre></div>

## Description { id="id-1.11.7.23.15.5" }

<div class="pgContent"><p>
    <code class="function">dblink_send_query</code> envoie une requête à exécuter
    de façon asynchrone, c'est-à-dire sans attendre immédiatement le résultat.
    Il ne doit pas déjà exister de requête asynchrone en exécution sur la
    connexion.
   </p><p>
    Après l'envoi réussi d'une requête asynchrone, le statut de fin
    d'exécution de la requête se vérifie avec
    <code class="function">dblink_is_busy</code>, et les résultats sont finalement
    récupérés avec <code class="function">dblink_get_result</code>. Il est
    aussi possible de tenter l'annulation d'une requête asynchrone
    active en utilisant  <code class="function">dblink_cancel_query</code>.
   </p></div>

## Arguments { id="id-1.11.7.23.15.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Le nom de la connexion à utiliser.
      </p></dd><dt><span class="term"><em class="parameter"><code>sql</code></em></span></dt><dd><p>
       L'instruction SQL à exécuter dans la base de données
       distante, par exemple <code class="literal">select * from pg_class</code>.
      </p></dd></dl></div></div>

## Valeur de retour { id="id-1.11.7.23.15.7" }

<div class="pgContent"><p>
    Renvoie 1 si la requête a été envoyée avec succès, 0 sinon.
   </p></div>

## Exemple { id="id-1.11.7.23.15.8" }

<div class="pgContent"><pre class="programlisting">
    SELECT dblink_send_query('dtest1', 'SELECT * FROM foo WHERE f1 &lt; 3');
   </pre></div>
