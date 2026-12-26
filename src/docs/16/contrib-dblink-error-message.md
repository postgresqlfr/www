<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>dblink_error_message</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="contrib-dblink-get-connections.html" title="dblink_get_connections" /><link rel="next" href="contrib-dblink-send-query.html" title="dblink_send_query" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_error_message</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-get-connections.html" title="dblink_get_connections">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.12. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-send-query.html" title="dblink_send_query">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_get_connections </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_send_query</td></tr></table></div><div class="refentry" id="CONTRIB-DBLINK-ERROR-MESSAGE"><div class="titlepage"></div><a id="id-1.11.7.23.14.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">dblink_error_message</span></h2><p>dblink_error_message — récupère le dernier message d'erreur sur la connexion
    nommée</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
    dblink_error_message(text connname) returns text
   </pre></div><div class="refsect1" id="id-1.11.7.23.14.5"><h2>Description</h2><p>
    <code class="function">dblink_error_message</code> récupère le dernier message
    d'erreur sur une connexion donnée.
   </p></div><div class="refsect1" id="id-1.11.7.23.14.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Nom de la connexion à utiliser.
      </p></dd></dl></div></div><div class="refsect1" id="id-1.11.7.23.14.7"><h2>Return Value</h2><p>
    Renvoie le dernier message, ou <code class="literal">OK</code> s'il n'y a pas eu
    d'erreur sur cette connexion.
   </p></div><div class="refsect1" id="id-1.11.7.23.14.8"><h2>Notes</h2><p>
    Quand des requêtes asynchrones sont initiées par
    <code class="function">dblink_send_query</code>, le message d'erreur associé avec
    la connexion pourrait ne pas être mis à jour tant que le message de
    réponse du serveur n'est pas consommé. Ceci signifie typiquement que
    <code class="function">dblink_is_busy</code> ou
    <code class="function">dblink_get_result</code> doivent être appelés avant
    <code class="function">dblink_error_message</code>, pour que toute erreur générée
    par la requête asynchrone soit visible.
   </p></div><div class="refsect1" id="id-1.11.7.23.14.9"><h2>Exemple</h2><pre class="programlisting">
    SELECT dblink_error_message('dtest1');
   </pre></div></div></div></body></html>