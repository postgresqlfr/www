<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.7. bloom -- méthode d'accès aux index pour des filtres bloom</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="basic-archive.html" title="F.6. basic_archive -- module d'exemple pour l'archivage des journaux de transactions" /><link rel="next" href="btree-gin.html" title="F.8. btree_gin -- classes d'opérateurs GIN avec un comportement de type B-tree" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">bloom  --  méthode d'accès aux index pour des filtres bloom</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="basic-archive.html" title="F.6. basic_archive  --  module d'exemple pour l'archivage des journaux&#10;  de transactions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="btree-gin.html" title="F.8. btree_gin  --  classes d'opérateurs GIN avec un comportement de type&#10;  B-tree">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.6. basic_archive  --  module d'exemple pour l'archivage des journaux
  de transactions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.8. btree_gin  --  classes d'opérateurs GIN avec un comportement de type
  B-tree</td></tr></table></div><div class="sect1" id="BLOOM"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.7. bloom  --  méthode d'accès aux index pour des filtres bloom <a href="#BLOOM" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="bloom.html#BLOOM-PARAMETERS">F.7.1. Paramètres</a></span></dt><dt><span class="sect2"><a href="bloom.html#BLOOM-EXAMPLES">F.7.2. Exemples</a></span></dt><dt><span class="sect2"><a href="bloom.html#BLOOM-OPERATOR-CLASS-INTERFACE">F.7.3. Interface de la classe d'opérateurs</a></span></dt><dt><span class="sect2"><a href="bloom.html#BLOOM-LIMITATIONS">F.7.4. Limitations</a></span></dt><dt><span class="sect2"><a href="bloom.html#BLOOM-AUTHORS">F.7.5. Auteurs</a></span></dt></dl></div><a id="id-1.11.7.18.2" class="indexterm"></a><p>
  <code class="literal">bloom</code> fournit une méthode d'accès aux index basée sur les
  <a class="ulink" href="https://en.wikipedia.org/wiki/Bloom_filter" target="_top">filtres Bloom</a>.
 </p><p>
  Un filtre Bloom est une structure de données efficace en termes d'espace
  disque, utilisée pour tester si un élément fait partie d'un ensemble. Dans
  le cas d'une méthode d'accès aux index, il permet une exclusion rapide des
  lignes ne correspondant pas à la recherche via des signatures dont la taille
  est déterminée lors de la création de l'index.
 </p><p>
  Une signature est une représentation avec perte des attributs indexés et, de ce
  fait, est susceptible de renvoyer des faux positifs ; c'est-à-dire qu'il peut
  indiquer à tort qu'un élément fait partie d'un ensemble. De ce fait,
  les résultats d'une recherche doivent toujours être
  vérifiés en utilisant les valeurs réelles des attributs de la ligne
  dans la table. Des signatures plus larges réduisent les risques de faux
  positifs et réduisent donc le nombre de visites inutiles à la table.
  Bien sûr, l'index est plus volumineux et donc plus lent à parcourir.
 </p><p>
  Ce type d'index est principalement utile quand une table a de nombreux
  attributs et que les requêtes en testent des combinaisons arbitraires.
  Un index B-tree traditionnel est plus rapide qu'un index bloom mais
  il en faut généralement plusieurs pour supporter toutes les requêtes que
  gèrerait un seul index bloom. Notez que les index bloom ne supportent que les
  recherches par égalité, là où les index B-tree peuvent aussi
  réaliser des recherches d'inégalité et d'intervalles.
 </p><div class="sect2" id="BLOOM-PARAMETERS"><div class="titlepage"><div><div><h3 class="title">F.7.1. Paramètres <a href="#BLOOM-PARAMETERS" class="id_link">#</a></h3></div></div></div><p>
   Un index <code class="literal">bloom</code> accepte les paramètres suivants dans
   sa clause <code class="literal">WITH</code> :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">length</code></span></dt><dd><p>
      Longueur de chaque signature (enregistrement dans l'index) en bits,
      arrondi au multiple de <code class="literal">16</code> le plus proche. La
      valeur par défaut est de  <code class="literal">80</code> et le maximum est
      <code class="literal">4096</code>.
     </p></dd></dl></div><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">col1  --  col32</code></span></dt><dd><p>
      Nombre de bits générés pour chaque colonne d'index. Le nom de chaque
      paramètre fait référence au numéro de la colonne d'index qu'il contrôle.
      La valeur par défaut est <code class="literal">2</code> bits et le maximum
      <code class="literal">4095</code>. Les paramètres pour les colonnes d'index non
      utilisées sont ignorés.
     </p></dd></dl></div></div><div class="sect2" id="BLOOM-EXAMPLES"><div class="titlepage"><div><div><h3 class="title">F.7.2. Exemples <a href="#BLOOM-EXAMPLES" class="id_link">#</a></h3></div></div></div><p>
   Voici un exemple de création d'un index bloom :
  </p><pre class="programlisting">
CREATE INDEX bloomidx ON tbloom USING bloom (i1,i2,i3)
       WITH (length=80, col1=2, col2=2, col3=4);
  </pre><p>
   L'index est créé avec une longueur de signature de 80 bits, avec les
   attributs i1 et i2 correspondant à 2 bits, et l'attribut i3 à
   4 bits. Nous pourrions avoir omis les informations
   <code class="literal">length</code>, <code class="literal">col1</code>, et
   <code class="literal">col2</code> car elles ont les valeurs par défaut.
  </p><p>
   Voici un exemple plus complet de définition et d'utilisation d'un index
   bloom, ainsi qu'une comparaison avec les index B-tree équivalents. L'index
   bloom est considérablement plus petit que l'index B-tree et offre de
   meilleures performances.
  </p><pre class="programlisting">
=# CREATE TABLE tbloom AS
   SELECT
     (random() * 1000000)::int as i1,
     (random() * 1000000)::int as i2,
     (random() * 1000000)::int as i3,
     (random() * 1000000)::int as i4,
     (random() * 1000000)::int as i5,
     (random() * 1000000)::int as i6
   FROM
  generate_series(1,10000000);
SELECT 10000000
  </pre><p>
   Un parcours séquentiel sur cette grande table prend beaucoup de temps :
   </p><pre class="programlisting">
=# EXPLAIN ANALYZE SELECT * FROM tbloom WHERE i2 = 898732 AND i5 = 123451;
                                              QUERY PLAN
------------------------------------------------------------------------------------------------------
 Seq Scan on tbloom  (cost=0.00..213744.00 rows=250 width=24) (actual time=357.059..357.059 rows=0 loops=1)
   Filter: ((i2 = 898732) AND (i5 = 123451))
   Rows Removed by Filter: 10000000
 Planning Time: 0.346 ms
 Execution Time: 357.076 ms
(5 rows)
   </pre><p>
  </p><p>
   Même avec l'index B-tree défini, le résultat sera toujours un parcours
   séquentiel :
   </p><pre class="programlisting">
=# CREATE INDEX btreeidx ON tbloom (i1, i2, i3, i4, i5, i6);
CREATE INDEX
=# SELECT pg_size_pretty(pg_relation_size('btreeidx'));
 pg_size_pretty
----------------
 386 MB
(1 row)
=# EXPLAIN ANALYZE SELECT * FROM tbloom WHERE i2 = 898732 AND i5 = 123451;
                                              QUERY PLAN
------------------------------------------------------------------------------------------------------
 Seq Scan on tbloom  (cost=0.00..213744.00 rows=2 width=24) (actual time=351.016..351.017 rows=0 loops=1)
   Filter: ((i2 = 898732) AND (i5 = 123451))
   Rows Removed by Filter: 10000000
 Planning time: 0.138 ms
 Execution Time: 351.035 ms
   </pre><p>
  </p><p>
   Avoir un index bloom défini sur la table est préférable à un B-tree pour
   gérer ce type de recherche :
   </p><pre class="programlisting">
=# CREATE INDEX bloomidx ON tbloom USING bloom (i1, i2, i3, i4, i5, i6);
CREATE INDEX
=# SELECT pg_size_pretty(pg_relation_size('bloomidx'));
 pg_size_pretty
----------------
 153 MB
(1 row)
=# EXPLAIN ANALYZE SELECT * FROM tbloom WHERE i2 = 898732 AND i5 = 123451;
                                                     QUERY PLAN
---------------------------------------------------------------------------------------------------------------------
 Bitmap Heap Scan on tbloom  (cost=1792.00..1799.69 rows=2 width=24) (actual time=22.605..22.606 rows=0 loops=1)
   Recheck Cond: ((i2 = 898732) AND (i5 = 123451))
   Rows Removed by Index Recheck: 2300
   Heap Blocks: exact=2256
   -&gt;  Bitmap Index Scan on bloomidx  (cost=0.00..178436.00 rows=1 width=0) (actual time=20.005..20.005 rows=2300 loops=1)
         Index Cond: ((i2 = 898732) AND (i5 = 123451))
 Planning time: 0.099 ms
 Execution Time: 22.632 ms
(8 rows)
   </pre><p>
  </p><p>
   Le problème principal avec la recherche B-tree est que B-tree
   est inefficace quand les critères de recherche ne portent pas
   sur la ou les premières colonne(s) de l'index. Une meilleure stratégie avec les B-tree
   est de créer un index séparé pour chaque colonne. À ce moment-là,
   l'optimiseur pourra choisir quelque chose comme :
   </p><pre class="programlisting">
=# CREATE INDEX btreeidx1 ON tbloom (i1);
CREATE INDEX
=# CREATE INDEX btreeidx2 ON tbloom (i2);
CREATE INDEX
=# CREATE INDEX btreeidx3 ON tbloom (i3);
CREATE INDEX
=# CREATE INDEX btreeidx4 ON tbloom (i4);
CREATE INDEX
=# CREATE INDEX btreeidx5 ON tbloom (i5);
CREATE INDEX
=# CREATE INDEX btreeidx6 ON tbloom (i6);
CREATE INDEX
=# EXPLAIN ANALYZE SELECT * FROM tbloom WHERE i2 = 898732 AND i5 = 123451;
                                                        QUERY PLAN
---------------------------------------------------------------------------------------------------------------------------
 Bitmap Heap Scan on tbloom  (cost=9.29..13.30 rows=1 width=24) (actual time=0.032..0.033 rows=0 loops=1)
   Recheck Cond: ((i5 = 123451) AND (i2 = 898732))
   -&gt;  BitmapAnd  (cost=9.29..9.29 rows=1 width=0) (actual time=0.047..0.047 rows=0 loops=1)
         -&gt;  Bitmap Index Scan on btreeidx5  (cost=0.00..4.52 rows=11 width=0) (actual time=0.026..0.026 rows=7 loops=1)
              Index Cond: (i5 = 123451)
         -&gt;  Bitmap Index Scan on btreeidx2  (cost=0.00..4.52 rows=11 width=0) (actual time=0.007..0.007 rows=8 loops=1)
              Index Cond: (i2 = 898732)
 Planning Time: 0.264 ms
 Execution Time: 0.047 ms
(9 rows)
   </pre><p>
   Bien que cette requête soit bien plus rapide qu'avec n’importe lequel des
   index à une colonne,
   nous payons une pénalité en taille d'index. Chacun des
   index btree mono-colonne occupe 88,5 Mo, soit un espace total de plus de
   531 Mo, autrement dit trois fois la place utilisée par l'index bloom.
  </p></div><div class="sect2" id="BLOOM-OPERATOR-CLASS-INTERFACE"><div class="titlepage"><div><div><h3 class="title">F.7.3. Interface de la classe d'opérateurs <a href="#BLOOM-OPERATOR-CLASS-INTERFACE" class="id_link">#</a></h3></div></div></div><p>
   Une classe d'opérateurs pour les index bloom ne requiert qu'une fonction de
   hachage pour le type de données indexé et un opérateur d'égalité pour la
   recherche. Cet exemple définit la classe d'opérateurs pour
   le type de données <code class="type">text</code> :
  </p><pre class="programlisting">
CREATE OPERATOR CLASS text_ops
DEFAULT FOR TYPE text USING bloom AS
    OPERATOR    1   =(text, text),
    FUNCTION    1   hashtext(text);
  </pre></div><div class="sect2" id="BLOOM-LIMITATIONS"><div class="titlepage"><div><div><h3 class="title">F.7.4. Limitations <a href="#BLOOM-LIMITATIONS" class="id_link">#</a></h3></div></div></div><p>

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Seules les classes d'opérateurs pour <code class="type">int4</code> et
      <code class="type">text</code> sont incluses avec le module.
     </p></li><li class="listitem"><p>
      Seul l'opérateur <code class="literal">=</code> est supporté pour la recherche. Mais il est
      possible d'ajouter le support des tableaux avec les opérations union et intersection
      dans le futur.
     </p></li><li class="listitem"><p>
      La méthode d'accès <code class="literal">bloom</code> ne permet pas d'avoir des
      index <code class="literal">UNIQUE</code>.
     </p></li><li class="listitem"><p>
      La méthode d'accès <code class="literal">bloom</code> ne permet pas de rechercher
      des valeurs <code class="literal">NULL</code>.
     </p></li><li class="listitem"><p>
      La méthode d'accès <code class="literal">bloom</code> n'accepte pas les index
      <code class="literal">UNIQUE</code>.
     </p></li><li class="listitem"><p>
      La méthode d'accès <code class="literal">bloom</code> ne supporte pas la
      recherche des valeurs <code class="literal">NULL</code>.
     </p></li></ul></div><p>
  </p></div><div class="sect2" id="BLOOM-AUTHORS"><div class="titlepage"><div><div><h3 class="title">F.7.5. Auteurs <a href="#BLOOM-AUTHORS" class="id_link">#</a></h3></div></div></div><p>
   Teodor Sigaev <code class="email">&lt;<a class="email" href="mailto:teodor@postgrespro.ru">teodor@postgrespro.ru</a>&gt;</code>,
   Postgres Professional, Moscou, Russie
  </p><p>
   Alexander Korotkov <code class="email">&lt;<a class="email" href="mailto:a.korotkov@postgrespro.ru">a.korotkov@postgrespro.ru</a>&gt;</code>,
   Postgres Professional, Moscou, Russie
  </p><p>
   Oleg Bartunov <code class="email">&lt;<a class="email" href="mailto:obartunov@postgrespro.ru">obartunov@postgrespro.ru</a>&gt;</code>,
   Postgres Professional, Moscou, Russie
  </p></div></div></div></body></html>