<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.36. pg_visibility -- informations et outils sur la carte de visibilité</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="pgtrgm.html" title="F.35. pg_trgm -- support de la similarité de texte en utilisant la correspondance de trigrammes" /><link rel="next" href="pgwalinspect.html" title="F.37. pg_walinspect -- inspection bas niveau des journaux de transactions" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_visibility  --  informations et outils sur la carte de visibilité</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pgtrgm.html" title="F.35. pg_trgm  -- &#10;  support de la similarité de texte en utilisant la correspondance de trigrammes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pgwalinspect.html" title="F.37. pg_walinspect  --  inspection bas niveau des journaux de&#10;  transactions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.35. pg_trgm  -- 
  support de la similarité de texte en utilisant la correspondance de trigrammes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.37. pg_walinspect  --  inspection bas niveau des journaux de
  transactions</td></tr></table></div><div class="sect1" id="PGVISIBILITY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.36. pg_visibility  --  informations et outils sur la carte de visibilité <a href="#PGVISIBILITY" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgvisibility.html#PGVISIBILITY-FUNCS">F.36.1. Fonctions</a></span></dt><dt><span class="sect2"><a href="pgvisibility.html#PGVISIBILITY-AUTHOR">F.36.2. Auteur</a></span></dt></dl></div><a id="id-1.11.7.47.2" class="indexterm"></a><p>
  Le module <code class="filename">pg_visibility</code> fournit la possibilité
  d'examiner la visibility map (VM) et les informations de visibilité au
  niveau bloc d'une table. Il fournit aussi des fonctions permettant de vérifier
  l'intégrité d'une visibility map et de forcer sa reconstruction.
 </p><p>
  Trois bits différents sont utilisés pour enregistrer des informations sur la
  visibilité au niveau des blocs. L'octet totalement-visible (all-visible) de
  la visibility map indique que chaque ligne d'un bloc donné d'une relation
  est visible pour toute transaction courante et future. L'octet totalement-figé (all-
  frozen) de la visibility map indique que chaque ligne du bloc est figée,
  c'est-à-dire qu'aucun vacuum n'aura besoin de modifier le bloc tant qu'une
  ligne n'est pas insérée, mise à jour, supprimée ou verrouillée dans ce bloc.
  Le bit <code class="literal">PD_ALL_VISIBLE</code> dans l'en-tête de page a la même
  signification que l'octet totalement-visible de la visibility map, mais il
  est stocké au sein du bloc plutôt que dans une structure de données séparée.
  Ces deux bits seront normalement identiques, mais le bit de niveau de
  bloc peut parfois rester défini pendant que la visibility map est purgée
  lors de la récupération suite à un crash ; ou ils peuvent être
  différents suite à un changement survenant après que
  <code class="literal">pg_visibility</code> ait examiné la visibility map et avant
  qu'il ait examiné le bloc donné. Tout événement causant une corruption de
  données peut aussi un désaccord sur ces trois bits.
 </p><p>
  Les fonctions qui affichent les informations concernant le bit
  <code class="literal">PD_ALL_VISIBLE</code> sont beaucoup plus coûteuses que
  celles qui consultent uniquement la visibility map. En effet, elles doivent
  lire les blocs de données des relations plutôt que de ne s'intéresser qu'à
  la visibility map (qui est bien plus petite). Les fonctions qui vérifient
  les blocs de données de la relation sont aussi très coûteuses.
 </p><div class="sect2" id="PGVISIBILITY-FUNCS"><div class="titlepage"><div><div><h3 class="title">F.36.1. Fonctions <a href="#PGVISIBILITY-FUNCS" class="id_link">#</a></h3></div></div></div><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="function">pg_visibility_map(relation regclass, blkno bigint, all_visible
      OUT boolean, all_frozen OUT boolean) renvoie un enregistrement
     </code></span></dt><dd><p>
      Renvoie tous les octets complètement visibles et complètement figés de
      la visibility map pour un bloc donné pour une relation donnée.
     </p></dd><dt><span class="term"><code class="function">pg_visibility(relation regclass, blkno bigint, all_visible OUT
      boolean, all_frozen OUT boolean, pd_all_visible OUT boolean) returns setof record</code></span></dt><dd><p>
      Renvoie tous les octets complètement visibles et complètement figés de
      la visibility map pour un bloc donné pour une relation donnée ainsi que
      l'octet <code class="literal">PD_ALL_VISIBLE</code> pour le bloc.
     </p></dd><dt><span class="term"><code class="function">pg_visibility_map(relation regclass, blkno OUT bigint, all_visible OUT boolean, all_frozen OUT boolean) returns setof record</code></span></dt><dd><p>
      Renvoie tous les octets complètement visibles et complètement figés de
      la visibility map pour un bloc donné pour une relation donnée.
     </p></dd><dt><span class="term"><code class="function">pg_visibility(relation regclass, blkno OUT bigint, all_visible OUT boolean, all_frozen OUT boolean, pd_all_visible OUT boolean) returns setof record</code></span></dt><dd><p>
      Renvoie tous les octets complètement visibles et complètement figés de
      la visibility map pour un bloc donné pour une relation donnée, ainsi que
      l'octet <code class="literal">PD_ALL_VISIBLE</code> pour le bloc.
     </p></dd><dt><span class="term"><code class="function">pg_visibility_map_summary(relation regclass, all_visible OUT
      bigint, all_frozen OUT bigint) returns setof record</code></span></dt><dd><p>
      Renvoie le nombre de pages complètement visibles ainsi que le nombre de
      pages complètement figées de la relation, en concordance avec la
      visibility map.
     </p></dd><dt><span class="term"><code class="function">pg_check_frozen(relation regclass, t_ctid OUT tid) returns setof tid</code></span></dt><dd><p>
      Renvoie le TID (identifiant de ligne) des lignes non gelées présentes
      dans les pages marquées complètement figés dans la visibility map. Si
      cette fonction renvoie un ensemble non vide de TID, la visibility map
      est corrompue.
     </p></dd><dt><span class="term"><code class="function">pg_check_visible(relation regclass, t_ctid OUT tid) returns setof tid</code></span></dt><dd><p>
      Renvoie les TID (identifiants de lignes) de tous les enregistrements qui
      ne sont pas all-visible enregistrés dans des pages marquées all-visible
      dans la visibility map. Si cette fonction renvoie un ensemble non vide,
      la visibility map est corrompue.
     </p></dd><dt><span class="term"><code class="function">pg_truncate_visibility_map(relation regclass) returns void</code></span></dt><dd><p>
      Tronque la visibility map de la relation indiquée. Cette fonction est
      utile si vous pensez que la visibility map de cette relation est
      corrompue et que vous souhaitez forcer sa reconstruction. Le premier
      <code class="command">VACUUM</code> exécuté sur cette relation après l'exécution
      de cette fonction parcourera chaque bloc de la relation et reconstruiera
      la visibility map. (Tant que cela ne sera pas fait, les requêtes
      traiteront la visibility map comme ne contenant que des zéros.)
     </p></dd></dl></div><p>
   Par défaut, ces fonctions ne sont exécutables que par des
   superutilisateurs et les rôles disposant des droits du rôle
   <code class="literal">pg_stat_scan_tables</code>, à l'exception de
   <code class="function">pg_truncate_visibility_map(relation regclass)</code> qui ne
   peut être exécutée que par des superutilisateurs.
  </p></div><div class="sect2" id="PGVISIBILITY-AUTHOR"><div class="titlepage"><div><div><h3 class="title">F.36.2. Auteur <a href="#PGVISIBILITY-AUTHOR" class="id_link">#</a></h3></div></div></div><p>
   Robert Haas <code class="email">&lt;<a class="email" href="mailto:rhaas@postgresql.org">rhaas@postgresql.org</a>&gt;</code>
  </p></div></div></div></body></html>