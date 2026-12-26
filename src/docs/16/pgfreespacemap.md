<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.29. pg_freespacemap -- examiner la carte des espaces libres</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="pgcrypto.html" title="F.28. pgcrypto -- fonctions de chiffrement" /><link rel="next" href="pgprewarm.html" title="F.30. pg_prewarm -- précharger les données des relations dans le cache disque de PostgreSQL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_freespacemap  --  examiner la carte des espaces libres</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pgcrypto.html" title="F.28. pgcrypto  --  fonctions de chiffrement">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pgprewarm.html" title="F.30. pg_prewarm  --  précharger les données des relations dans le cache&#10;  disque de PostgreSQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.28. pgcrypto  --  fonctions de chiffrement </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.30. pg_prewarm  --  précharger les données des relations dans le cache
  disque de PostgreSQL</td></tr></table></div><div class="sect1" id="PGFREESPACEMAP"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.29. pg_freespacemap  --  examiner la carte des espaces libres <a href="#PGFREESPACEMAP" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgfreespacemap.html#PGFREESPACEMAP-FUNCS">F.29.1. Fonctions</a></span></dt><dt><span class="sect2"><a href="pgfreespacemap.html#PGFREESPACEMAP-SAMPLE-OUTPUT">F.29.2. Exemple de sortie</a></span></dt><dt><span class="sect2"><a href="pgfreespacemap.html#PGFREESPACEMAP-AUTHOR">F.29.3. Auteur</a></span></dt></dl></div><a id="id-1.11.7.40.2" class="indexterm"></a><p>
  Le module <code class="filename">pg_freespacemap</code> fournit un moyen d'examiner
  la <a class="link" href="storage-fsm.html" title="73.3. Carte des espaces libres">carte des espaces libres</a>
  (<acronym class="acronym">FSM</acronym>).  Il fournit une fonction appelée
  <code class="function">pg_freespace</code>, ou plus précisément deux fonctions qui se
  surchargent. Les fonctions indiquent la valeur enregistrée dans la carte des
  espaces libres pour une page donnée ou pour toutes les pages de la relation.
 </p><p>
  Par défaut l'utilisation est restreinte aux superutilisateurs et aux rôles
  disposant des attributs du rôle <code class="literal">pg_stat_scan_tables</code>.
  L'accès peut être accordé à d'autres en utilisant <code class="command">GRANT</code>.
 </p><div class="sect2" id="PGFREESPACEMAP-FUNCS"><div class="titlepage"><div><div><h3 class="title">F.29.1. Fonctions <a href="#PGFREESPACEMAP-FUNCS" class="id_link">#</a></h3></div></div></div><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="function">pg_freespace(rel regclass IN, blkno bigint IN) returns int2</code>
     <a id="id-1.11.7.40.5.2.1.1.2" class="indexterm"></a>
    </span></dt><dd><p>
      Renvoie la quantité d'espace libre dans la page de la relation, spécifiée
      par <code class="literal">blkno</code>, d'après la <acronym class="acronym">FSM</acronym>.
     </p></dd><dt><span class="term">
     <code class="function">pg_freespace(rel regclass IN, blkno OUT bigint, avail OUT int2)</code>
    </span></dt><dd><p>
      Affiche la quantité d'espace libre sur chaque page de la relation
      suivant la <acronym class="acronym">FSM</acronym>. Un ensemble de lignes du type
      <code class="literal">(blkno bigint, avail int2)</code> est renvoyé, une ligne
      pour chaque page de la relation.
     </p></dd></dl></div><p>
   Les valeurs stockées dans la carte des espaces libres ne sont pas exactes.
   Elles sont arrondies à une précision de 1/256ᵉ du <code class="symbol">BLCKSZ</code>
   (32 octets pour un <code class="symbol">BLCKSZ</code> par défaut), et elles ne sont
   pas parfaitement mises à jour quand des lignes sont insérées et mises à jour.
  </p><p>
   Pour les index, sont tracées les pages entièrement inutilisées, plutôt que
   l'espace vide au sein des pages. En conséquence, les valeurs ne sont pas
   significatives. Elles indiquent simplement si la page est en cours
   d'utilisation ou vide.
  </p></div><div class="sect2" id="PGFREESPACEMAP-SAMPLE-OUTPUT"><div class="titlepage"><div><div><h3 class="title">F.29.2. Exemple de sortie <a href="#PGFREESPACEMAP-SAMPLE-OUTPUT" class="id_link">#</a></h3></div></div></div><pre class="screen">postgres=# SELECT * FROM pg_freespace('foo');
 blkno | avail
-------+-------
     0 |     0
     1 |     0
     2 |     0
     3 |    32
     4 |   704
     5 |   704
     6 |   704
     7 |  1216
     8 |   704
     9 |   704
    10 |   704
    11 |   704
    12 |   704
    13 |   704
    14 |   704
    15 |   704
    16 |   704
    17 |   704
    18 |   704
    19 |  3648
(20 rows)

postgres=# SELECT * FROM pg_freespace('foo', 7);
 pg_freespace
--------------
         1216
(1 row)

  </pre></div><div class="sect2" id="PGFREESPACEMAP-AUTHOR"><div class="titlepage"><div><div><h3 class="title">F.29.3. Auteur <a href="#PGFREESPACEMAP-AUTHOR" class="id_link">#</a></h3></div></div></div><p>
   Version originale par Mark Kirkwood <code class="email">&lt;<a class="email" href="mailto:markir@paradise.net.nz">markir@paradise.net.nz</a>&gt;</code>.
   Réécrit en version 8.4 pour s'adapter à la nouvelle implémentation de la
   <acronym class="acronym">FSM</acronym> par Heikki Linnakangas <code class="email">&lt;<a class="email" href="mailto:heikki@enterprisedb.com">heikki@enterprisedb.com</a>&gt;</code>
  </p></div></div></div></body></html>