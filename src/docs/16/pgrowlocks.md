<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.31. pgrowlocks -- afficher des informations sur le verrouillage d'une table</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="pgprewarm.html" title="F.30. pg_prewarm -- précharger les données des relations dans le cache disque de PostgreSQL" /><link rel="next" href="pgstatstatements.html" title="F.32. pg_stat_statements -- récupérer les statistiques de planification et d'exécution de requêtes SQL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">pgrowlocks  --  afficher des informations sur le verrouillage
  d'une table</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pgprewarm.html" title="F.30. pg_prewarm  --  précharger les données des relations dans le cache&#10;  disque de PostgreSQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pgstatstatements.html" title="F.32. pg_stat_statements  --  récupérer les statistiques de planification&#10;  et d'exécution de requêtes SQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.30. pg_prewarm  --  précharger les données des relations dans le cache
  disque de PostgreSQL </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.32. pg_stat_statements  --  récupérer les statistiques de planification
  et d'exécution de requêtes SQL</td></tr></table></div><div class="sect1" id="PGROWLOCKS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.31. pgrowlocks  --  afficher des informations sur le verrouillage
  d'une table <a href="#PGROWLOCKS" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgrowlocks.html#PGROWLOCKS-OVERVIEW">F.31.1. Aperçu</a></span></dt><dt><span class="sect2"><a href="pgrowlocks.html#PGROWLOCKS-SAMPLE-OUTPUT">F.31.2. Exemple d'affichage</a></span></dt><dt><span class="sect2"><a href="pgrowlocks.html#PGROWLOCKS-AUTHOR">F.31.3. Auteur</a></span></dt></dl></div><a id="id-1.11.7.42.2" class="indexterm"></a><p>
  Le module <code class="filename">pgrowlocks</code> fournit une fonction pour afficher
  les informations de verrouillage de lignes pour une table spécifiée.
 </p><p>
  Par défaut, l'utilisation est restreinte aux superutilisateurs, aux rôles
  disposant des droits du rôle <code class="literal">pg_stat_scan_tables</code>, ainsi que
  les utilisateurs avec le droit <code class="literal">SELECT</code> sur la table.
 </p><div class="sect2" id="PGROWLOCKS-OVERVIEW"><div class="titlepage"><div><div><h3 class="title">F.31.1. Aperçu <a href="#PGROWLOCKS-OVERVIEW" class="id_link">#</a></h3></div></div></div><a id="id-1.11.7.42.5.2" class="indexterm"></a><pre class="synopsis">
pgrowlocks(text) returns setof record
  </pre><p>
   Le paramètre est le nom d'une table. Le résultat est un ensemble
   d'enregistrements, avec une ligne pour chaque ligne verrouillée dans la
   table. Les colonnes en sortie sont affichées dans <a class="xref" href="pgrowlocks.html#PGROWLOCKS-COLUMNS" title="Tableau F.21. Colonnes de pgrowlocks">Tableau F.21</a>.
  </p><div class="table" id="PGROWLOCKS-COLUMNS"><p class="title"><strong>Tableau F.21. Colonnes de <code class="function">pgrowlocks</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pgrowlocks" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Nom</th><th>Type</th><th>Description</th></tr></thead><tbody><tr><td><code class="structfield">locked_row</code></td><td><code class="type">tid</code></td><td>ID de ligne (TID) d'une ligne verrouillée</td></tr><tr><td><code class="structfield">locker</code></td><td><code class="type">xid</code></td><td>ID de transaction de la pose du verrou, ou ID multixact dans le
       cas d'une multi-transaction ; voir <a class="xref" href="transaction-id.html" title="74.1. Transactions et identifiants">Section 74.1</a></td></tr><tr><td><code class="structfield">multi</code></td><td><code class="type">boolean</code></td><td>True si le verrou est détenu par une multi-transaction</td></tr><tr><td><code class="structfield">xids</code></td><td><code class="type">xid[]</code></td><td>ID de transaction détenant les verrous (plus d'une en cas de
       multi-transaction)</td></tr><tr><td><code class="structfield">modes</code></td><td><code class="type">text[]</code></td><td>Mode de verrouillage des verrous (plus d'un dans le cas d'une
       multi-transaction), un tableau de <code class="literal">Key Share</code>,
       <code class="literal">Share</code>, <code class="literal">For No Key Update</code>,
       <code class="literal">No Key Update</code>, <code class="literal">For Update</code>,
       <code class="literal">Update</code>.</td></tr><tr><td><code class="structfield">pids</code></td><td><code class="type">integer[]</code></td><td>ID de processus des serveurs ayant posé les verrous (plus d'une
       en cas de multi-transaction)</td></tr></tbody></table></div></div><br class="table-break" /><p>
   <code class="function">pgrowlocks</code> prend un verrou
   <code class="literal">AccessShareLock</code> pour la table cible et lit chaque ligne
   une par une pour récupérer les informations de verrouillage de lignes.
   Ce n'est pas très rapide pour une grosse table. Notez que :
  </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
     Si un verrou de type <code class="literal">ACCESS EXCLUSIVE</code> est posé sur la
     table, <code class="function">pgrowlocks</code> sera bloqué.
    </p></li><li class="listitem"><p>
     <code class="function">pgrowlocks</code> ne garantit pas de produire une image
     cohérente. Il est possible qu'un nouveau verrou de ligne soit pris ou
     qu'un ancien verrou soit libéré pendant son exécution.
    </p></li></ol></div><p>
   <code class="function">pgrowlocks</code> ne montre pas le contenu des lignes
   verrouillées. Si vous voulez jeter un œil au contenu de la ligne en même
   temps, vous pouvez le faire ainsi :

   </p><pre class="programlisting">
SELECT * FROM accounts AS a, pgrowlocks('accounts') AS p
  WHERE p.locked_row = a.ctid;
   </pre><p>

   Mais soyez conscient qu'une telle requête sera particulièrement inefficace.
  </p></div><div class="sect2" id="PGROWLOCKS-SAMPLE-OUTPUT"><div class="titlepage"><div><div><h3 class="title">F.31.2. Exemple d'affichage <a href="#PGROWLOCKS-SAMPLE-OUTPUT" class="id_link">#</a></h3></div></div></div><pre class="screen">
=# SELECT * FROM pgrowlocks('t1');
 locked_row | locker | multi | xids  |     modes      |  pids
------------+--------+-------+-------+----------------+--------
 (0,1)      |    609 | f     | {609} | {"For Share"}  | {3161}
 (0,2)      |    609 | f     | {609} | {"For Share"}  | {3161}
 (0,3)      |    607 | f     | {607} | {"For Update"} | {3107}
 (0,4)      |    607 | f     | {607} | {"For Update"} | {3107}
(4 rows)
  </pre></div><div class="sect2" id="PGROWLOCKS-AUTHOR"><div class="titlepage"><div><div><h3 class="title">F.31.3. Auteur <a href="#PGROWLOCKS-AUTHOR" class="id_link">#</a></h3></div></div></div><p>
   Tatsuo Ishii
  </p></div></div></div></body></html>