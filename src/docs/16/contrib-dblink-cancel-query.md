<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>dblink_cancel_query</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="contrib-dblink-get-result.html" title="dblink_get_result" /><link rel="next" href="contrib-dblink-get-pkey.html" title="dblink_get_pkey" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_cancel_query</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-get-result.html" title="dblink_get_result">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.12. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-get-pkey.html" title="dblink_get_pkey">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_get_result </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_get_pkey</td></tr></table></div><div class="refentry" id="CONTRIB-DBLINK-CANCEL-QUERY"><div class="titlepage"></div><a id="id-1.11.7.23.19.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">dblink_cancel_query</span></h2><p>dblink_cancel_query — annule toute requête en cours d'exécution sur la connexion
    nommée</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
    dblink_cancel_query(text connname) returns text
   </pre></div><div class="refsect1" id="id-1.11.7.23.19.5"><h2>Description</h2><p>
    <code class="function">dblink_cancel_query</code> tente d'annuler toute requête
    en cours d'exécution sur la connexion nommée. La réussite de
    la fonction n'est pas assurée (la requête distante pourrait, par exemple,
    être déjà terminée). Une demande d'annulation augmente simplement
    la probabilité que la requête échoue rapidement. Le protocole de requête
    normal doit toujours être terminé, par exemple en appelant
    <code class="function">dblink_get_result</code>.
   </p></div><div class="refsect1" id="id-1.11.7.23.19.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Le nom de la connexion à utiliser.
      </p></dd></dl></div></div><div class="refsect1" id="id-1.11.7.23.19.7"><h2>Valeur de retour</h2><p>
    Renvoie <code class="literal">OK</code> si la demande d'annulation a été
    envoyée, ou le texte d'un message d'erreur en cas d'échec.
   </p></div><div class="refsect1" id="id-1.11.7.23.19.8"><h2>Exemple</h2><pre class="programlisting">
    SELECT dblink_cancel_query('dtest1');
   </pre></div></div></div></body></html>