<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>dblink_connect_u</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="contrib-dblink-connect.html" title="dblink_connect" /><link rel="next" href="contrib-dblink-disconnect.html" title="dblink_disconnect" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_connect_u</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-connect.html" title="dblink_connect">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.12. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-disconnect.html" title="dblink_disconnect">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_connect </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_disconnect</td></tr></table></div><div class="refentry" id="CONTRIB-DBLINK-CONNECT-U"><div class="titlepage"></div><a id="id-1.11.7.23.6.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">dblink_connect_u</span></h2><p>dblink_connect_u — ouvre une connexion distante à une base de données de
    façon non sécurisée.</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
    dblink_connect_u(text connstr) returns text
    dblink_connect_u(text connname, text connstr) returns text
   </pre></div><div class="refsect1" id="id-1.11.7.23.6.5"><h2>Description</h2><p>
    <code class="function">dblink_connect_u()</code> est identique à
    <code class="function">dblink_connect()</code>, à ceci près qu'elle permet à des
    utilisateurs non-privilégiés de se connecter par toute méthode
    d'authentification.
   </p><p>
    Si le serveur distant sélectionne une méthode d'authentification qui
    n'implique pas de mot de passe, une impersonnalisation et une escalade
    de droits peut survenir car la session semble émaner de l'utilisateur
    qui exécute le serveur <span class="productname">PostgreSQL</span> local.
    De plus, même si le serveur distant réclame un mot de passe, il est
    possible de fournir le mot de passe à partir de l'environnement du serveur,
    par exemple en utilisant un fichier <code class="filename">~/.pgpass</code>
    appartenant à l'utilisateur du serveur. Cela apporte un risque
    supplémentaire d'impersonnification, sans parler de la possibilité d'exposer
    un mot de passe sur un serveur distant qui ne mérite pas votre confiance.
    C'est pourquoi,
    <code class="function">dblink_connect_u()</code> est installé initialement sans
    aucun droit pour <code class="literal">PUBLIC</code>, ce qui restreint son
    utilisation aux seuls superutilisateurs. Dans certaines cas,
    le droit <code class="literal">EXECUTE</code> sur
    <code class="function">dblink_connect_u()</code> peut être accordé à quelque
    utilisateur spécifique digne de confiance, mais cela doit se faire
    avec une extrême prudence. Il est aussi recommandé que tout fichier
    <code class="filename">~/.pgpass</code> appartenant à l'utilisateur du serveur ne
    contienne <span class="emphasis"><em>pas</em></span> de joker dans le nom de l'hôte.
   </p><p>
    Pour plus de détails, voir <code class="function">dblink_connect()</code>.
   </p></div></div></div></body></html>