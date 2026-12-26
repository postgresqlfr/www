<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DROP CAST</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-dropaggregate.html" title="DROP AGGREGATE" /><link rel="next" href="sql-dropcollation.html" title="DROP COLLATION" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP CAST</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropaggregate.html" title="DROP AGGREGATE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropcollation.html" title="DROP COLLATION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP AGGREGATE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP COLLATION</td></tr></table></div><div class="refentry" id="SQL-DROPCAST"><div class="titlepage"></div><a id="id-1.9.3.105.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DROP CAST</span></h2><p>DROP CAST — Supprimer un transtypage</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">DROP CAST [ IF EXISTS ] (<em class="replaceable"><code>type_source</code></em> AS <em class="replaceable"><code>type_cible</code></em>) [ CASCADE | RESTRICT ]
  </pre></div><div class="refsect1" id="SQL-DROPCAST-DESCRIPTION"><h2>Description</h2><p>
   <code class="command">DROP CAST</code> supprime un transtypage (conversion
   entre deux types de données) précédemment défini.
  </p><p>
   Seul le propriétaire du type de données source ou cible peut supprimer un transtypage.
   Les mêmes droits sont requis que pour la création d'un transtypage.
  </p></div><div class="refsect1" id="id-1.9.3.105.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_source</code></em></span></dt><dd><p>
      Le nom du type de données source du transtypage.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_cible</code></em></span></dt><dd><p>
      Le nom du type de données cible du transtypage.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code><br /></span><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Ces mots clés n'ont pas d'effet car il n'y aucune dépendance
      dans les transtypages.
     </p></dd></dl></div></div><div class="refsect1" id="SQL-DROPCAST-EXAMPLES"><h2>Exemples</h2><p>
   Supprimer le transtypage du type <code class="type">text</code> en type
   <code class="type">int</code> :
   </p><pre class="programlisting">DROP CAST (text AS int);
   </pre><p>
  </p></div><div class="refsect1" id="SQL-DROPCAST-COMPAT"><h2>Compatibilité</h2><p>
   La commande <code class="command">DROP CAST</code> est conforme au standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.105.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createcast.html" title="CREATE CAST"><span class="refentrytitle">CREATE CAST</span></a></span></div></div></div></body></html>