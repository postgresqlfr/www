<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>REFRESH MATERIALIZED VIEW</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-reassign-owned.html" title="REASSIGN OWNED" /><link rel="next" href="sql-reindex.html" title="REINDEX" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">REFRESH MATERIALIZED VIEW</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-reassign-owned.html" title="REASSIGN OWNED">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-reindex.html" title="REINDEX">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">REASSIGN OWNED </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> REINDEX</td></tr></table></div><div class="refentry" id="SQL-REFRESHMATERIALIZEDVIEW"><div class="titlepage"></div><a id="id-1.9.3.162.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">REFRESH MATERIALIZED VIEW</span></h2><p>REFRESH MATERIALIZED VIEW — remplacer le contenu d'une vue matérialisée</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
REFRESH MATERIALIZED VIEW [ CONCURRENTLY ] <em class="replaceable"><code>nom</code></em>
    [ WITH [ NO ] DATA ]
  </pre></div><div class="refsect1" id="id-1.9.3.162.5"><h2>Description</h2><p>
   <code class="command">REFRESH MATERIALIZED VIEW</code> remplace le contenu entier d'une
   vue matérialisée. Pour exécuter cette commande, vous devez être le propriétaire
   de la vue matérialisée. L'ancien contenu est supprimé. Si <code class="literal">WITH
    DATA</code> est ajouté, la requête de la vue est exécutée pour fournir les
   nouvelles données et la vue matérialisée est laissé dans un état parcourable.
   Si <code class="literal">WITH NO DATA</code> est indiqué, aucune nouvelle donnée n'est
   générée et la vue matérialisée est laissée dans un état non parcourable.
  </p><p>
   <code class="literal">CONCURRENTLY</code> et <code class="literal">WITH NO DATA</code> ne peuvent
   pas être utilisées ensemble.
  </p></div><div class="refsect1" id="id-1.9.3.162.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">CONCURRENTLY</code></span></dt><dd><p>
      Rafraichit les données de la vue matérialisée sans bloquer les lectures
      de la vue matérialisée. Sans cette option, un rafraichissement des données
      qui affecte un grand nombre de lignes aura tendance à utiliser moins de
      ressources et à se terminer plus rapidement, mais pourrait bloquer les
      autres connexions qui essaieraient de lire la vue matérialisée. Cette
      option pourrait être plus rapide dans les cas où le nombre de lignes mises
      à jour est plus petit.
     </p><p>
      Cette option est seulement autorisée s'il existe au moins un index
      <code class="literal">UNIQUE</code> sur la vue matérialisée utilisant uniquement
      les noms de colonnes et incluant toutes les lignes ; autrement dit,
      cela ne peut pas être un index fonctionnel ou partiel (incluant une clause
      <code class="literal">WHERE</code>).
     </p><p>
      Cette option ne peut pas être utilisée dans la vue matérialisée n'est pas
      déjà peuplée.
     </p><p>
      Même avec cette option, seul un <code class="literal">REFRESH</code> peut être exécuté
      à un instant t sur une vue matérialisé.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Ne renvoie pas d'erreur si la vue matérialisée n'existe pas. Un
      message d'avertissement est renvoyé dans ce cas.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.162.7"><h2>Notes</h2><p>
   S'il existe une clause <code class="literal">ORDER BY</code> dans la requête de
   définition de la vue, le contenu original de la vue matérialisée sera trié de
   cette façon. Cependant, <code class="command">REFRESH MATERIALIZED VIEW</code> ne
   garantit pas de préserver cet ordre.
  </p></div><div class="refsect1" id="id-1.9.3.162.8"><h2>Exemples</h2><p>
   Cette commande remplacera le contenu de la vue matérialisée
   <code class="literal">resume_commandes</code> en utilisant la requête indiquée dans
   la définition de la vue matérialisée et en la laissant dans un état
   parcourable :
   </p><pre class="programlisting">
REFRESH MATERIALIZED VIEW resume_commandes;
   </pre><p>
  </p><p>
   Cette commande libèrera le stockage associé avec la vue matérialisée
   <code class="literal">stats_base_annuel</code> et la laissera dans un état non
   parcourable :
   </p><pre class="programlisting">
REFRESH MATERIALIZED VIEW stats_base_annuel WITH NO DATA;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.162.9"><h2>Compatibilité</h2><p>
   <code class="command">REFRESH MATERIALIZED VIEW</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.162.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-creatematerializedview.html" title="CREATE MATERIALIZED VIEW"><span class="refentrytitle">CREATE MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-altermaterializedview.html" title="ALTER MATERIALIZED VIEW"><span class="refentrytitle">ALTER MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-dropmaterializedview.html" title="DROP MATERIALIZED VIEW"><span class="refentrytitle">DROP MATERIALIZED VIEW</span></a></span></div></div></div></body></html>