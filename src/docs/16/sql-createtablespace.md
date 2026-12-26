<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE TABLESPACE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createtableas.html" title="CREATE TABLE AS" /><link rel="next" href="sql-createtsconfig.html" title="CREATE TEXT SEARCH CONFIGURATION" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE TABLESPACE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createtableas.html" title="CREATE TABLE AS">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createtsconfig.html" title="CREATE TEXT SEARCH CONFIGURATION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE TABLE AS </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE TEXT SEARCH CONFIGURATION</td></tr></table></div><div class="refentry" id="SQL-CREATETABLESPACE"><div class="titlepage"></div><a id="id-1.9.3.87.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE TABLESPACE</span></h2><p>CREATE TABLESPACE — Définir un nouvel tablespace</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">+CREATE TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em>
    [ OWNER { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER } ]
    LOCATION '<em class="replaceable"><code>répertoire</code></em>'
    [ WITH ( <em class="replaceable"><code>option_tablespace</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] ) ]
  </pre></div><div class="refsect1" id="id-1.9.3.87.5"><h2>Description</h2><p>
   <code class="command">CREATE TABLESPACE</code> enregistre un nouveau tablespace
   pour la grappe de bases de données. Le nom du tablespace doit être
   distinct du nom de tout autre tablespace de la grappe.
  </p><p>
   Un tablespace permet aux superutilisateurs de définir un nouvel
   emplacement sur le système de fichiers pour le stockage des fichiers de données
   contenant des objets de la base (comme les tables et les index).
  </p><p>
   Un utilisateur disposant des droits appropriés peut passer
   <em class="replaceable"><code>nom_tablespace</code></em> comme paramètre de
   <code class="command">CREATE DATABASE</code>, <code class="command">CREATE TABLE</code>,
   <code class="command">CREATE INDEX</code> ou <code class="command">ADD CONSTRAINT</code> pour que les fichiers
   de données de ces objets soient stockés à l'intérieur du tablespace
   spécifié.
  </p><div class="warning"><h3 class="title">Avertissement</h3><p>
    Un tablespace ne peut pas être utilisé indépendamment de l'instance dans
    laquelle il a été défini ; voir <a class="xref" href="manage-ag-tablespaces.html" title="23.6. Tablespaces">Section 23.6</a>.
   </p></div></div><div class="refsect1" id="id-1.9.3.87.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_tablespace</code></em></span></dt><dd><p>
      Le nom du tablespace à créer. Le nom ne peut pas commencer
      par <code class="literal">pg_</code>, de tels noms sont réservés pour les
      tablespaces système.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_utilisateur</code></em></span></dt><dd><p>
      Le nom de l'utilisateur, propriétaire du tablespace. En cas
      d'omission, il s'agit de l'utilisateur ayant exécuté la commande. Seuls
      les superutilisateurs peuvent créer des tablespaces mais ils peuvent
      en donner la propriété à des utilisateurs standard.
     </p></dd><dt><span class="term"><em class="replaceable"><code>répertoire</code></em></span></dt><dd><p>
      Le répertoire qui sera utilisé pour le tablespace. Le répertoire
      doit exister (<code class="command">CREATE TABLESPACE</code> ne le créera pas),
      doit être vide et doit appartenir à l'utilisateur système
      <span class="productname">PostgreSQL</span>. Le répertoire doit être spécifié par un
      chemin absolu.
     </p></dd><dt><span class="term"><em class="replaceable"><code>option_tablespace</code></em></span></dt><dd><p>
      Un paramètre à configurer ou réinitialiser pour un tablespace.
      Actuellement, les seuls paramètres disponibles sont
      <code class="varname">seq_page_cost</code> et <code class="varname">random_page_cost</code>,
      <code class="varname">effective_io_concurrency</code> et
      <code class="varname">maintenance_io_concurrency</code>. Configurer ces valeurs
      pour un tablespace particulier surchargera l'estimation habituelle de
      l'optimiseur pour le coût de lecture des pages provenant de tables
      stockées dans ce tablespace, ainsi que le comportement de lecture en
      avance de l'exécuteur, telle qu'établie par les paramètres de
      configuration du même nom (voir <a class="xref" href="runtime-config-query.html#GUC-SEQ-PAGE-COST">seq_page_cost</a>,
      <a class="xref" href="runtime-config-query.html#GUC-RANDOM-PAGE-COST">random_page_cost</a>, <a class="xref" href="runtime-config-resource.html#GUC-EFFECTIVE-IO-CONCURRENCY">effective_io_concurrency</a>, <a class="xref" href="runtime-config-resource.html#GUC-MAINTENANCE-IO-CONCURRENCY">maintenance_io_concurrency</a>). Ceci peut se révéler utile
      si un des tablespaces est situé sur un disque plus rapide ou plus lent
      que le reste du système d'entrées/sorties.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.87.7"><h2>Notes</h2><p>
   <code class="command">CREATE TABLESPACE</code> ne peut pas être exécuté à l'intérieur
   d'un bloc de transactions.
  </p></div><div class="refsect1" id="id-1.9.3.87.8"><h2>Exemples</h2><p>
   Pour créer un tablespace <code class="literal">dbspace</code> à l'emplacement
   <code class="literal">/data/dbs</code> du système de fichiers, créer d'abord
   le répertoire en utilisant les commandes du système d'exploitation
   et lui donner le propriétaire adéquat :
   </p><pre class="programlisting">
mkdir /data/dbs
chown postgres:postgres /data/dbs
   </pre><p>
   Puis passer la commande de création de tablespace dans
   <span class="productname">PostgreSQL</span>:
   </p><pre class="programlisting">CREATE TABLESPACE espace_base LOCATION '/data/dbs';
   </pre><p>
  </p><p>
   Pour créer un tablespace appartenant à un autre utilisateur de base de
   données, utiliser une commande comme ceci :
   </p><pre class="programlisting">CREATE TABLESPACE espace_index OWNER genevieve LOCATION '/data/indexes';
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.87.9"><h2>Compatibilité</h2><p>
   <code class="command">CREATE TABLESPACE</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.87.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createdatabase.html" title="CREATE DATABASE"><span class="refentrytitle">CREATE DATABASE</span></a>, <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a>, <a class="xref" href="sql-createindex.html" title="CREATE INDEX"><span class="refentrytitle">CREATE INDEX</span></a>, <a class="xref" href="sql-droptablespace.html" title="DROP TABLESPACE"><span class="refentrytitle">DROP TABLESPACE</span></a>, <a class="xref" href="sql-altertablespace.html" title="ALTER TABLESPACE"><span class="refentrytitle">ALTER TABLESPACE</span></a></span></div></div></div></body></html>