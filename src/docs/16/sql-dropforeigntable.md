<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DROP FOREIGN TABLE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-dropforeigndatawrapper.html" title="DROP FOREIGN DATA WRAPPER" /><link rel="next" href="sql-dropfunction.html" title="DROP FUNCTION" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP FOREIGN TABLE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropforeigndatawrapper.html" title="DROP FOREIGN DATA WRAPPER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropfunction.html" title="DROP FUNCTION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP FOREIGN DATA WRAPPER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP FUNCTION</td></tr></table></div><div class="refentry" id="SQL-DROPFOREIGNTABLE"><div class="titlepage"></div><a id="id-1.9.3.113.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DROP FOREIGN TABLE</span></h2><p>DROP FOREIGN TABLE — Supprime une table distante</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
DROP FOREIGN TABLE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div><div class="refsect1" id="id-1.9.3.113.5"><h2>Description</h2><p>
   <code class="command">DROP FOREIGN TABLE</code> supprime une table distante.
  </p><p>
   Vous devez être propriétaire de la table distante pour utiliser <code class="command">DROP FOREIGN TABLE</code>.
  </p></div><div class="refsect1" id="id-1.9.3.113.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Permet de ne pas retourner d'erreur si la table distante n'existe pas. Une simple notice est alors rapportée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la table distante à supprimer.
      Il est aussi possible de spécifier le schéma qui contient cette table.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets qui dépendent de cette table
      distante (comme les vues par exemple), ainsi que tous les objets
      dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Permet de spécifier que la table distante ne sera pas supprimée si des objets
      en dépendent. Il s'agit du comportement par défaut.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.113.7"><h2>Exemples</h2><p>
   Pour supprimer deux tables distantes, <code class="literal">films</code> et
   <code class="literal">distributeurs</code>:
   </p><pre class="programlisting">
DROP FOREIGN TABLE films, distributeurs;
   </pre><p>
   Cette commande va échouer s'il existe des objets qui dépendent de <code class="literal">films</code>
   ou <code class="literal">distributeurs</code>. Par exemple, si des contraintes sont liées à des
   colonnes de <code class="literal">films</code>. Dans ce cas de figure, ajoutez l'option
   cascade <code class="literal">CASCADE</code> pour forcer la suppression de ces objets.
  </p></div><div class="refsect1" id="id-1.9.3.113.8"><h2>Compatibilité</h2><p>
   Cette commande est conforme avec le standard ISO/IEC 9075-9 (SQL/MED),
   aux exceptions prêtes que ce standard n'accepte la suppression que d'une
   table distante par commande, et de l'option <code class="literal">IF EXISTS</code>,
   qui est une spécificité de <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.113.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-alterforeigntable.html" title="ALTER FOREIGN TABLE"><span class="refentrytitle">ALTER FOREIGN TABLE</span></a>, <a class="xref" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><span class="refentrytitle">CREATE FOREIGN TABLE</span></a></span></div></div></div></body></html>