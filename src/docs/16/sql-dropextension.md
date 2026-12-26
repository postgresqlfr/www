<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DROP EXTENSION</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-dropeventtrigger.html" title="DROP EVENT TRIGGER" /><link rel="next" href="sql-dropforeigndatawrapper.html" title="DROP FOREIGN DATA WRAPPER" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP EXTENSION</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropeventtrigger.html" title="DROP EVENT TRIGGER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropforeigndatawrapper.html" title="DROP FOREIGN DATA WRAPPER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP EVENT TRIGGER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP FOREIGN DATA WRAPPER</td></tr></table></div><div class="refentry" id="SQL-DROPEXTENSION"><div class="titlepage"></div><a id="id-1.9.3.111.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DROP EXTENSION</span></h2><p>DROP EXTENSION — Supprime une extension</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
DROP EXTENSION [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div><div class="refsect1" id="id-1.9.3.111.5"><h2>Description</h2><p>
   <code class="command">DROP EXTENSION</code> supprime les extensions de la base de
   données. La suppression d'une extension entraine la suppression des objets
   membres de l'extension et des autres routines dépendantes explicitement
   (voir <a class="xref" href="sql-alterroutine.html" title="ALTER ROUTINE"><span class="refentrytitle">ALTER ROUTINE</span></a>, pour les dépendances des
   extensions).
  </p><p>
   Vous devez être propriétaire de l'extension pour utiliser <code class="command">DROP EXTENSION</code>.
  </p></div><div class="refsect1" id="id-1.9.3.111.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Permet de ne pas retourner d'erreur si l'extension n'existe pas. Une simple notice est alors rapportée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'une extension préalablement installée.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets dont dépend cette extension, ainsi
      que tous les objets dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Cette option empêche les extensions indiquées d'être supprimées si
      d'autres objets en dépendent, en dehors de ces extensions, de leurs
      membres, et des routines qui en dépendent explicitement.  C'est le
      fonctionnement par défaut.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.111.7"><h2>Exemples</h2><p>
   Pour supprimer l'extension <code class="literal">hstore</code> de la base de données en cours:
   </p><pre class="programlisting">
DROP EXTENSION hstore;
   </pre><p>
   Cette commande va échouer si parmi les objets de <code class="literal">hstore</code>
   certains sont en cours d'utilisation sur la base de données. Par exemple, si des tables
   ont des colonnes du type <code class="type">hstore</code>. Dans ce cas de figure, ajoutez l'option
   cascade <code class="literal">CASCADE</code> pour forcer la suppression de ces objets.
  </p></div><div class="refsect1" id="id-1.9.3.111.8"><h2>Compatibilité</h2><p>
   <code class="command">DROP EXTENSION</code> est une extension <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.111.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createextension.html" title="CREATE EXTENSION"><span class="refentrytitle">CREATE EXTENSION</span></a>, <a class="xref" href="sql-alterextension.html" title="ALTER EXTENSION"><span class="refentrytitle">ALTER EXTENSION</span></a></span></div></div></div></body></html>