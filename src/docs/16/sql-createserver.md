<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE SERVER</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createsequence.html" title="CREATE SEQUENCE" /><link rel="next" href="sql-createstatistics.html" title="CREATE STATISTICS" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE SERVER</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createsequence.html" title="CREATE SEQUENCE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createstatistics.html" title="CREATE STATISTICS">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE SEQUENCE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE STATISTICS</td></tr></table></div><div class="refentry" id="SQL-CREATESERVER"><div class="titlepage"></div><a id="id-1.9.3.82.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE SERVER</span></h2><p>CREATE SERVER — Définir un nouveau serveur distant</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
CREATE SERVER [ IF NOT EXISTS ] <em class="replaceable"><code>nom_serveur</code></em> [ TYPE '<em class="replaceable"><code>type_serveur</code></em>' ] [ VERSION '<em class="replaceable"><code>version_serveur</code></em>' ]
    FOREIGN DATA WRAPPER <em class="replaceable"><code>nom_fdw</code></em>
    [ OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [, ... ] ) ]
  </pre></div><div class="refsect1" id="id-1.9.3.82.5"><h2>Description</h2><p>
   <code class="command">CREATE SERVER</code> définit un nouveau serveur de données
   distantes. L'utilisateur qui définit le serveur devient son propriétaire.
  </p><p>
   Un serveur distant englobe typiquement des informations de connexion qu'un
   wrapper de données distantes utilise pour accéder à une ressource externe
   de données. Des informations de connexions supplémentaires spécifiques à
   l'utilisateur pourraient être fournies par l'intermédiaire des correspondances
   d'utilisateur.
  </p><p>
   Le nom du serveur doit être unique dans la base de données.
  </p><p>
   La création d'un serveur nécessite d'avoir le droit <code class="literal">USAGE</code>
   sur le wrapper de données distant qui est utilisé.
  </p></div><div class="refsect1" id="id-1.9.3.82.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Ne renvoie pas d'erreur si un serveur du même nom existe déjà.
      Une note est affichée dans ce cas.  Veuillez noter qu'il n'y a aucune
      garantie que le serveur existant ait quoi que ce soit à voir avec celui
      qui aurait été créé.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_serveur</code></em></span></dt><dd><p>
      Nom du serveur de données distant qui sera créé.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_serveur</code></em></span></dt><dd><p>
      Type de serveur (optionnel), potentiellement utile pour les wrappers de
      données distantes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>version_serveur</code></em></span></dt><dd><p>
      Version du serveur (optionnel), potentiellement utile pour les wrappers de
      données distantes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_fdw</code></em></span></dt><dd><p>
      Nom du wrapper de données distantes qui gère le serveur.
     </p></dd><dt><span class="term"><code class="literal">OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [, ... ] )</code></span></dt><dd><p>
      Cette clause spécifie les options pour le serveur. Typiquement, les
      options définissent les détails de connexion au serveur, mais les noms et
      valeurs réelles dépendent du wrapper de données distantes du serveur.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.82.7"><h2>Notes</h2><p>
   Lors de l'utilisation du module <a class="xref" href="dblink.html" title="F.12. dblink -- se connecter à d'autres bases de données PostgreSQL">dblink</a>, le nom du serveur
   distant peut être utilisé comme argument de la fonction <a class="xref" href="contrib-dblink-connect.html" title="dblink_connect"><span class="refentrytitle">dblink_connect</span></a> pour indiquer les paramètres de connexion.
   Il est nécessaire de disposer du droit <code class="literal">USAGE</code> sur le
   serveur distant pour être capable de l'utiliser de cette façon.
  </p><p>
   Si le serveur distant accepte d'envoyer le tri, il est essentiel que l'ordre
   de tri soit identique au serveur local.
  </p></div><div class="refsect1" id="id-1.9.3.82.8"><h2>Exemples</h2><p>
   Créer un serveur <code class="literal">monserveur</code> qui utilise le wrapper de
   données distantes <code class="literal">postgres_fdw</code> :
   </p><pre class="programlisting">
CREATE SERVER monserver FOREIGN DATA WRAPPER postgres_fdw OPTIONS (host 'truc', dbname 'trucdb', port '5432');
   </pre><p>
   Voir <a class="xref" href="postgres-fdw.html" title="F.38. postgres_fdw -- accéder à des données enregistrées dans des serveurs PostgreSQL externes">postgres_fdw</a> pour plus de détails.
  </p><p>
   Créer un serveur <code class="literal">monserveur</code> qui utilise le wrapper de
   données distantes <code class="literal">pgsql</code> :
   </p><pre class="programlisting">
CREATE SERVER monserveur FOREIGN DATA WRAPPER pgsql OPTIONS (host 'truc', dbname 'trucdb', port '5432');
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.82.9"><h2>Compatibilité</h2><p>
   <code class="command">CREATE SERVER</code> est conforme à ISO/IEC 9075-9 (SQL/MED).
  </p></div><div class="refsect1" id="id-1.9.3.82.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-alterserver.html" title="ALTER SERVER"><span class="refentrytitle">ALTER SERVER</span></a>, <a class="xref" href="sql-dropserver.html" title="DROP SERVER"><span class="refentrytitle">DROP SERVER</span></a>, <a class="xref" href="sql-createforeigndatawrapper.html" title="CREATE FOREIGN DATA WRAPPER"><span class="refentrytitle">CREATE FOREIGN DATA WRAPPER</span></a>, <a class="xref" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><span class="refentrytitle">CREATE FOREIGN TABLE</span></a>, <a class="xref" href="sql-createusermapping.html" title="CREATE USER MAPPING"><span class="refentrytitle">CREATE USER MAPPING</span></a></span></div></div></div></body></html>