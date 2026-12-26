<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>5.5. Colonnes système</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ddl-constraints.html" title="5.4. Contraintes" /><link rel="next" href="ddl-alter.html" title="5.6. Modification des tables" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Colonnes système</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ddl-constraints.html" title="5.4. Contraintes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ddl.html" title="Chapitre 5. Définition des données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ddl-alter.html" title="5.6. Modification des tables">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">5.4. Contraintes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 5.6. Modification des tables</td></tr></table></div><div class="sect1" id="DDL-SYSTEM-COLUMNS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">5.5. Colonnes système <a href="#DDL-SYSTEM-COLUMNS" class="id_link">#</a></h2></div></div></div><p>
   Chaque table contient plusieurs <em class="firstterm">colonnes système</em>
   implicitement définies par le système. De ce fait, leurs noms ne peuvent
   pas être utilisés comme noms de colonnes utilisateur (ces restrictions
   sont distinctes de celles sur l'utilisation de mot-clés ; mettre le
   nom entre guillemets ne permet pas d'échapper à cette règle). Il n'est pas
   vraiment utile de se préoccuper de ces colonnes, mais au minimum de savoir
   qu'elles existent.
  </p><a id="id-1.5.4.7.3" class="indexterm"></a><div class="variablelist"><dl class="variablelist"><dt id="DDL-SYSTEM-COLUMNS-TABLEOID"><span class="term"><code class="structfield">tableoid</code></span> <a href="#DDL-SYSTEM-COLUMNS-TABLEOID" class="id_link">#</a></dt><dd><a id="id-1.5.4.7.4.1.2.1" class="indexterm"></a><p>
      L'OID de la table contenant la ligne. Cette colonne est particulièrement
      utile pour les requêtes qui utilisent des tables partitionnées
      (voir <a class="xref" href="ddl-partitioning.html" title="5.11. Partitionnement de tables">Section 5.11</a>) ou des hiérarchies
      d'héritage (voir <a class="xref" href="ddl-inherit.html" title="5.10. L'héritage">Section 5.10</a>). En effet, il est
      difficile, en son absence, de savoir de quelle table provient une
      ligne. <code class="structfield">tableoid</code> peut être joint à la colonne
      <code class="structfield">oid</code> de <code class="structname">pg_class</code>
      pour obtenir le nom de la table.
     </p></dd><dt id="DDL-SYSTEM-COLUMNS-XMIN"><span class="term"><code class="structfield">xmin</code></span> <a href="#DDL-SYSTEM-COLUMNS-XMIN" class="id_link">#</a></dt><dd><a id="id-1.5.4.7.4.2.2.1" class="indexterm"></a><p>
      L'identifiant (ID) de la transaction qui a inséré cette version de la
      ligne. (Une version de ligne est un état individuel de la ligne ;
      toute mise à jour d'une ligne crée une nouvelle version de ligne pour
      la même ligne logique.)
     </p></dd><dt id="DDL-SYSTEM-COLUMNS-CMIN"><span class="term"><code class="structfield">cmin</code></span> <a href="#DDL-SYSTEM-COLUMNS-CMIN" class="id_link">#</a></dt><dd><a id="id-1.5.4.7.4.3.2.1" class="indexterm"></a><p>
      L'identifiant de commande (à partir de zéro) au sein de la transaction
      d'insertion.
     </p></dd><dt id="DDL-SYSTEM-COLUMNS-XMAX"><span class="term"><code class="structfield">xmax</code></span> <a href="#DDL-SYSTEM-COLUMNS-XMAX" class="id_link">#</a></dt><dd><a id="id-1.5.4.7.4.4.2.1" class="indexterm"></a><p>
      L'identifiant (ID) de la transaction de suppression, ou zéro pour une
      version de ligne non effacée. Il est possible que la colonne ne soit
      pas nulle pour une version de ligne visible ; cela indique
      habituellement que la transaction de suppression n'a pas été effectuée,
      ou qu'une tentative de suppression a été annulée.
     </p></dd><dt id="DDL-SYSTEM-COLUMNS-CMAX"><span class="term"><code class="structfield">cmax</code></span> <a href="#DDL-SYSTEM-COLUMNS-CMAX" class="id_link">#</a></dt><dd><a id="id-1.5.4.7.4.5.2.1" class="indexterm"></a><p>
      L'identifiant de commande au sein de la transaction de suppression, ou
      zéro.
     </p></dd><dt id="DDL-SYSTEM-COLUMNS-CTID"><span class="term"><code class="structfield">ctid</code></span> <a href="#DDL-SYSTEM-COLUMNS-CTID" class="id_link">#</a></dt><dd><a id="id-1.5.4.7.4.6.2.1" class="indexterm"></a><p>
      La localisation physique de la version de ligne au sein de sa table.
      Bien que le <code class="structfield">ctid</code> puisse être utilisé pour
      trouver la version de ligne très rapidement, le
      <code class="structfield">ctid</code> d'une ligne change si la ligne est
      actualisée ou déplacée par un <code class="command">VACUUM FULL</code>.
      <code class="structfield">ctid</code> est donc inutilisable comme identifiant
      de ligne sur le long terme. Il est préférable d'utiliser la clé
      primaire pour identifier les lignes logiques.
     </p></dd></dl></div><p>
   Les identifiants de transaction sont des nombres sur 32 bits. Dans une base
   de données âgée, il est possible que les identifiants de transaction
   bouclent. Cela n'est pas un problème fatal avec des procédures de
   maintenance appropriées ; voir le <a class="xref" href="maintenance.html" title="Chapitre 25. Planifier les tâches de maintenance">Chapitre 25</a> pour
   les détails. Il est, en revanche, imprudent de considérer l'unicité des
   identifiants de transaction sur le long terme (plus d'un milliard de
   transactions).
  </p><p>
   Les identifiants de commande sont aussi des nombres sur 32 bits. Cela crée
   une limite dure de 2<sup>32</sup> (4 milliards) commandes
   <acronym class="acronym">SQL</acronym> au sein d'une unique transaction. En pratique,
   cette limite n'est pas un problème  --  la limite est sur le nombre de
   commandes <acronym class="acronym">SQL</acronym>, pas sur le nombre de lignes traitées. De
   plus, seules les commandes qui modifient réellement le contenu de la base
   de données consomment un identifiant de commande.
  </p></div></div></body></html>