---
title: "F.29. pg_freespacemap"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_freespacemap</span><div class="supported-versions">Supported Versions: <a href="../18/pgfreespacemap.html">18</a> / <a href="../17/pgfreespacemap.html">17</a> / <a href="../16/pgfreespacemap.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pgcrypto.html" title="F.28. pgcrypto">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pgprewarm.html" title="F.30. pg_prewarm">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.28. pgcrypto </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> F.30. pg_prewarm</td></tr></table></div></div>

## F\.29\. pg\_freespacemap { id="PGFREESPACEMAP" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgfreespacemap.html#id-1.11.7.39.5">F.29.1. Fonctions</a></span></dt><dt><span class="sect2"><a href="pgfreespacemap.html#id-1.11.7.39.6">F.29.2. Exemple de sortie</a></span></dt><dt><span class="sect2"><a href="pgfreespacemap.html#id-1.11.7.39.7">F.29.3. Auteur</a></span></dt></dl></div><a id="id-1.11.7.39.2" class="indexterm"></a><p>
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
 </p></div>

### F\.29\.1\. Fonctions { id="id-1.11.7.39.5" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term">
     <code class="function">pg_freespace(rel regclass IN, blkno bigint IN) returns int2</code>
     <a id="id-1.11.7.39.5.2.1.1.2" class="indexterm"></a>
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
  </p></div>

### F\.29\.2\. Exemple de sortie { id="id-1.11.7.39.6" }

<div class="pgContent"><pre class="screen">postgres=# SELECT * FROM pg_freespace('foo');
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

  </pre></div>

### F\.29\.3\. Auteur { id="id-1.11.7.39.7" }

<div class="pgContent"><p>
   Version originale par Mark Kirkwood <code class="email">&lt;<a class="email" href="mailto:markir@paradise.net.nz">markir@paradise.net.nz</a>&gt;</code>.
   Réécrit en version 8.4 pour s'adapter à la nouvelle implémentation de la
   <acronym class="acronym">FSM</acronym> par Heikki Linnakangas <code class="email">&lt;<a class="email" href="mailto:heikki@enterprisedb.com">heikki@enterprisedb.com</a>&gt;</code>
  </p></div>
