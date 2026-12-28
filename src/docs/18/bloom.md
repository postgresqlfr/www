---
title: "F.6. bloom -- méthode d'accès aux index pour des filtres bloom"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">bloom  --  méthode d'accès aux index pour des filtres bloom</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/bloom.html">17</a> / <a href="../16/bloom.html">16</a> / <a href="../15/bloom.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="basic-archive.html" title="F.5. basic_archive  --  module d&#x27;exemple pour l&#x27;archivage des journaux
  de transactions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.5. basic_archive  --  module d&#x27;exemple pour l&#x27;archivage des journaux
  de transactions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/bloom.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="btree-gin.html" title="F.7. btree_gin  --  classes d&#x27;opérateurs GIN avec un comportement de type
  B-tree">F.7. btree_gin  --  classes d&#x27;opérateurs GIN avec un comportement de type
  B-tree <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.6\. bloom \-\- méthode d'accès aux index pour des filtres bloom { id="BLOOM" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="bloom.html#BLOOM-PARAMETERS">F.6.1. Paramètres</a></span></dt><dt><span class="sect2"><a href="bloom.html#BLOOM-EXAMPLES">F.6.2. Exemples</a></span></dt><dt><span class="sect2"><a href="bloom.html#BLOOM-OPERATOR-CLASS-INTERFACE">F.6.3. Interface de la classe d'opérateurs</a></span></dt><dt><span class="sect2"><a href="bloom.html#BLOOM-LIMITATIONS">F.6.4. Limitations</a></span></dt><dt><span class="sect2"><a href="bloom.html#BLOOM-AUTHORS">F.6.5. Auteurs</a></span></dt></dl></div><a id="id-1.11.7.17.2" class="indexterm"></a><p>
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
 </p></div>

### F\.6\.1\. Paramètres { id="BLOOM-PARAMETERS" }

<div class="pgContent"><p>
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
     </p></dd></dl></div></div>

### F\.6\.2\. Exemples { id="BLOOM-EXAMPLES" }

<div class="pgContent"><p>
   Voici un exemple de création d'un index bloom :
  </p></div>

```sql
CREATE INDEX bloomidx ON tbloom USING bloom (i1,i2,i3)
       WITH (length=80, col1=2, col2=2, col3=4);
  
```

<div class="pgContent"><p>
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
 Seq Scan on tbloom  (cost=0.00..213744.00 rows=250 width=24) (actual time=357.059..357.059 rows=0.00 loops=1)
   Filter: ((i2 = 898732) AND (i5 = 123451))
   Rows Removed by Filter: 10000000
   Buffers: shared hit=63744
 Planning Time: 0.346 ms
 Execution Time: 357.076 ms
(6 rows)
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
 Seq Scan on tbloom  (cost=0.00..213744.00 rows=2 width=24) (actual time=351.016..351.017 rows=0.00 loops=1)
   Filter: ((i2 = 898732) AND (i5 = 123451))
   Rows Removed by Filter: 10000000
   Buffers: shared hit=63744
 Planning time: 0.138 ms
 Execution Time: 351.035 ms
(6 rows)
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
 Bitmap Heap Scan on tbloom  (cost=1792.00..1799.69 rows=2 width=24) (actual time=22.605..22.606 rows=0.00 loops=1)
   Recheck Cond: ((i2 = 898732) AND (i5 = 123451))
   Rows Removed by Index Recheck: 2300
   Heap Blocks: exact=2256
   Buffers: shared hit=21864
   -&gt;  Bitmap Index Scan on bloomidx  (cost=0.00..178436.00 rows=1 width=0) (actual time=20.005..20.005 rows=2300.00 loops=1)
         Index Cond: ((i2 = 898732) AND (i5 = 123451))
         Index Searches: 1
         Buffers: shared hit=19608
 Planning time: 0.099 ms
 Execution Time: 22.632 ms
(11 rows)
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
 Bitmap Heap Scan on tbloom  (cost=9.29..13.30 rows=1 width=24) (actual time=0.032..0.033 rows=0.00 loops=1)
   Recheck Cond: ((i5 = 123451) AND (i2 = 898732))
   Buffers: shared read=6
   -&gt;  BitmapAnd  (cost=9.29..9.29 rows=1 width=0) (actual time=0.047..0.047 rows=0.00 loops=1)
         Buffers: shared hit=6
         -&gt;  Bitmap Index Scan on btreeidx5  (cost=0.00..4.52 rows=11 width=0) (actual time=0.026..0.026 rows=7.00 loops=1)
              Index Cond: (i5 = 123451)
               Index Searches: 1
               Buffers: shared hit=3
         -&gt;  Bitmap Index Scan on btreeidx2  (cost=0.00..4.52 rows=11 width=0) (actual time=0.007..0.007 rows=8.00 loops=1)
               Index Cond: (i2 = 898732)
               Index Searches: 1
               Buffers: shared hit=3
 Planning Time: 0.264 ms
 Execution Time: 0.047 ms
(15 rows)
   </pre><p>
   Bien que cette requête soit bien plus rapide qu'avec n’importe lequel des
   index à une colonne,
   nous payons une pénalité en taille d'index. Chacun des
   index btree mono-colonne occupe 88,5 Mo, soit un espace total de plus de
   531 Mo, autrement dit trois fois la place utilisée par l'index bloom.
  </p></div>

### F\.6\.3\. Interface de la classe d'opérateurs { id="BLOOM-OPERATOR-CLASS-INTERFACE" }

<div class="pgContent"><p>
   Une classe d'opérateurs pour les index bloom ne requiert qu'une fonction de
   hachage pour le type de données indexé et un opérateur d'égalité pour la
   recherche. Cet exemple définit la classe d'opérateurs pour
   le type de données <code class="type">text</code> :
  </p></div>

```sql
CREATE OPERATOR CLASS text_ops
DEFAULT FOR TYPE text USING bloom AS
    OPERATOR    1   =(text, text),
    FUNCTION    1   hashtext(text);
  
```

### F\.6\.4\. Limitations { id="BLOOM-LIMITATIONS" }

<div class="pgContent"><p>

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
  </p></div>

### F\.6\.5\. Auteurs { id="BLOOM-AUTHORS" }

<div class="pgContent"><p>
   Teodor Sigaev <code class="email">&lt;<a class="email" href="mailto:teodor@postgrespro.ru">teodor@postgrespro.ru</a>&gt;</code>,
   Postgres Professional, Moscou, Russie
  </p><p>
   Alexander Korotkov <code class="email">&lt;<a class="email" href="mailto:a.korotkov@postgrespro.ru">a.korotkov@postgrespro.ru</a>&gt;</code>,
   Postgres Professional, Moscou, Russie
  </p><p>
   Oleg Bartunov <code class="email">&lt;<a class="email" href="mailto:obartunov@postgrespro.ru">obartunov@postgrespro.ru</a>&gt;</code>,
   Postgres Professional, Moscou, Russie
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="basic-archive.html" title="F.5. basic_archive  --  module d&#x27;exemple pour l&#x27;archivage des journaux
  de transactions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.5. basic_archive  --  module d&#x27;exemple pour l&#x27;archivage des journaux
  de transactions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/bloom.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="btree-gin.html" title="F.7. btree_gin  --  classes d&#x27;opérateurs GIN avec un comportement de type
  B-tree">F.7. btree_gin  --  classes d&#x27;opérateurs GIN avec un comportement de type
  B-tree <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/bloom.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/bloom.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
