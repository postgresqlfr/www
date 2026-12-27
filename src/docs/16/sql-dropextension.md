---
title: "DROP EXTENSION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP EXTENSION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropextension.html">18</a> / <a href="../17/sql-dropextension.html">17</a> / <strong>16</strong> / <a href="../15/sql-dropextension.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropeventtrigger.html" title="DROP EVENT TRIGGER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropforeigndatawrapper.html" title="DROP FOREIGN DATA WRAPPER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP EVENT TRIGGER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP FOREIGN DATA WRAPPER</td></tr></table></div><a id="SQL-DROPEXTENSION"></a><div class="titlepage"></div><a id="id-1.9.3.111.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP EXTENSION</span>

<div class="pgContent"><p>DROP EXTENSION — Supprime une extension</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP EXTENSION [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.111.5" }

<div class="pgContent"><p>
   <code class="command">DROP EXTENSION</code> supprime les extensions de la base de
   données. La suppression d'une extension entraine la suppression des objets
   membres de l'extension et des autres routines dépendantes explicitement
   (voir <a class="xref" href="sql-alterroutine.html" title="ALTER ROUTINE"><span class="refentrytitle">ALTER ROUTINE</span></a>, pour les dépendances des
   extensions).
  </p><p>
   Vous devez être propriétaire de l'extension pour utiliser <code class="command">DROP EXTENSION</code>.
  </p></div>

## Paramètres { id="id-1.9.3.111.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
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
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.111.7" }

<div class="pgContent"><p>
   Pour supprimer l'extension <code class="literal">hstore</code> de la base de données en cours:
   </p><pre class="programlisting">
DROP EXTENSION hstore;
   </pre><p>
   Cette commande va échouer si parmi les objets de <code class="literal">hstore</code>
   certains sont en cours d'utilisation sur la base de données. Par exemple, si des tables
   ont des colonnes du type <code class="type">hstore</code>. Dans ce cas de figure, ajoutez l'option
   cascade <code class="literal">CASCADE</code> pour forcer la suppression de ces objets.
  </p></div>

## Compatibilité { id="id-1.9.3.111.8" }

<div class="pgContent"><p>
   <code class="command">DROP EXTENSION</code> est une extension <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.111.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createextension.html" title="CREATE EXTENSION"><span class="refentrytitle">CREATE EXTENSION</span></a>, <a class="xref" href="sql-alterextension.html" title="ALTER EXTENSION"><span class="refentrytitle">ALTER EXTENSION</span></a></span></div>
