<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DROP TRIGGER</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-droptransform.html" title="DROP TRANSFORM" /><link rel="next" href="sql-droptype.html" title="DROP TYPE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP TRIGGER</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droptransform.html" title="DROP TRANSFORM">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droptype.html" title="DROP TYPE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP TRANSFORM </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP TYPE</td></tr></table></div><div class="refentry" id="SQL-DROPTRIGGER"><div class="titlepage"></div><a id="id-1.9.3.141.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DROP TRIGGER</span></h2><p>DROP TRIGGER — Supprimer un trigger</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">DROP TRIGGER [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>nom_table</code></em> [ CASCADE | RESTRICT ]
  </pre></div><div class="refsect1" id="id-1.9.3.141.5"><h2>Description</h2><p>
   <code class="command">DROP TRIGGER</code> supprime la définition d'un trigger.
   Seul le propriétaire de la table sur laquelle le trigger est défini
   peut exécuter cette commande.
  </p></div><div class="refsect1" id="id-1.9.3.141.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du trigger à supprimer.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom de la table (éventuellement qualifié du nom du schéma)
      sur laquelle le trigger est défini.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets qui dépendent du trigger sont automatiquement supprimés,
      ainsi que tous les objets dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Le trigger n'est pas supprimé si un objet en dépend. Comportement par défaut.
     </p></dd></dl></div></div><div class="refsect1" id="SQL-DROPTRIGGER-EXAMPLES"><h2>Exemples</h2><p>
   Destruction du trigger <code class="literal">si_dist_existe</code> de la table
   <code class="literal">films</code> :

   </p><pre class="programlisting">DROP TRIGGER si_dist_existe ON films;
   </pre><p>
  </p></div><div class="refsect1" id="SQL-DROPTRIGGER-COMPATIBILITY"><h2>Compatibilité</h2><p>
   L'instruction <code class="command">DROP TRIGGER</code> de
   <span class="productname">PostgreSQL</span> est incompatible avec le
   standard SQL. Dans le standard, les noms de triggers ne se définissent pas par rapport aux tables.
   La commande est donc simplement <code class="literal">DROP TRIGGER <em class="replaceable"><code>nom</code></em></code>.
  </p></div><div class="refsect1" id="id-1.9.3.141.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createtrigger.html" title="CREATE TRIGGER"><span class="refentrytitle">CREATE TRIGGER</span></a></span></div></div></div></body></html>