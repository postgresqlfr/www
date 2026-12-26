<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DROP INDEX</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-dropgroup.html" title="DROP GROUP" /><link rel="next" href="sql-droplanguage.html" title="DROP LANGUAGE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP INDEX</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropgroup.html" title="DROP GROUP">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droplanguage.html" title="DROP LANGUAGE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP GROUP </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP LANGUAGE</td></tr></table></div><div class="refentry" id="SQL-DROPINDEX"><div class="titlepage"></div><a id="id-1.9.3.116.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DROP INDEX</span></h2><p>DROP INDEX — Supprimer un index</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">DROP INDEX [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
DROP INDEX [ CONCURRENTLY ] [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div><div class="refsect1" id="id-1.9.3.116.5"><h2>Description</h2><p>
   <code class="command">DROP INDEX</code> supprime un index. Seul le propriétaire de l'index
   peut exécuter cette commande.
  </p></div><div class="refsect1" id="id-1.9.3.116.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">CONCURRENTLY</code></span></dt><dd><p>
      Supprime l'index sans verrouiller les lectures et les modifications
      (insertions, modifications, suppressions) sur la table de l'index.
      Un <code class="command">DROP INDEX</code> standard acquiert un verrou de type
      <code class="literal">ACCESS EXCLUSIVE</code>
      sur la table, bloquant tous les autres accès jusqu'à ce que la suppression
      de l'index soit terminée. Avec cette option, la commande attends que toute
      transaction en conflit soit terminée.
     </p><p>
      Cette option pose quelques soucis. Un seul index peut être indiqué, et
      l'option <code class="literal">CASCADE</code> n'est pas autorisée. (Du coup, un
      index qui renforce une contrainte <code class="literal">UNIQUE</code> ou
      <code class="literal">PRIMARY KEY</code> ne peut pas être supprimée ainsi.)
      De plus, les commandes  <code class="command">DROP INDEX</code> standards sont
      exécutées dans un bloc de transaction, mais
      <code class="command">DROP INDEX CONCURRENTLY</code> ne le peut pas.
      Enfin, les index sur des tables partitionnées ne peuvent pas être
      supprimées en utilisant cette option.
     </p><p>
      Pour les tables temporaires, <code class="command">DROP INDEX</code> est toujours
      non concurrent car aucune autre session n'y a accès, et la suppression
      d'index non concurrent est moins coûteuse.
     </p></dd><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer d'erreur si l'index n'existe pas. Un message d'information
      est envoyé dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de l'index à supprimer.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets qui dépendent de l'index sont automatiquement supprimés,
      ainsi que tous les objets dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      L'index n'est pas supprimé si un objet en dépend. Comportement par défaut.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.116.7"><h2>Exemples</h2><p>
   Supprimer l'index <code class="literal">title_idx</code> :

   </p><pre class="programlisting">DROP INDEX title_idx;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.116.8"><h2>Compatibilité</h2><p>
   <code class="command">DROP INDEX</code> est une extension
   <span class="productname">PostgreSQL</span>.
   Il n'est pas fait mention des index dans le standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.116.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createindex.html" title="CREATE INDEX"><span class="refentrytitle">CREATE INDEX</span></a></span></div></div></div></body></html>