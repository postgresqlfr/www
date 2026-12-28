---
title: "11.2. Types d'index"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Types d'index</span><div class="supported-versions">Supported Versions: <a href="../18/indexes-types.html">18</a> / <a href="../17/indexes-types.html">17</a> / <strong>16</strong> / <a href="../15/indexes-types.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="index-intro.html" title="11.1. Introduction"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 11.1. Introduction</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/indexes-types.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="indexes-multicolumn.html" title="11.3. Index multicolonnes">11.3. Index multicolonnes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 11\.2\. Types d'index { id="INDEXES-TYPES" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="indexes-types.html#INDEXES-TYPES-BTREE">11.2.1. B-Tree</a></span></dt><dt><span class="sect2"><a href="indexes-types.html#INDEXES-TYPES-HASH">11.2.2. Hash</a></span></dt><dt><span class="sect2"><a href="indexes-types.html#INDEXES-TYPE-GIST">11.2.3. GiST</a></span></dt><dt><span class="sect2"><a href="indexes-types.html#INDEXES-TYPE-SPGIST">11.2.4. SP-GiST</a></span></dt><dt><span class="sect2"><a href="indexes-types.html#INDEXES-TYPES-GIN">11.2.5. GIN</a></span></dt><dt><span class="sect2"><a href="indexes-types.html#INDEXES-TYPES-BRIN">11.2.6. BRIN</a></span></dt></dl></div><p>
    <span class="productname">PostgreSQL</span> propose plusieurs types
    d'index : B-tree, Hash, GiST, SP-GiST, GIN, BRIN et l'extension <a class="link" href="bloom.html" title="F.7. bloom -- méthode d'accès aux index pour des filtres bloom">bloom</a>. Chaque type
    d'index utilise un algorithme différent qui convient à un type
    particulier de clauses indexables. Par défaut, la commande <a class="link" href="sql-createindex.html" title="CREATE INDEX"><code class="command">CREATE INDEX</code></a> crée un
    index B-tree, ce qui convient dans la plupart des situations. Les autres
    types d'index sont sélectionnés en écrivant le mot clé
    <code class="literal">USING</code> suivi du nom du type d'index. Par exemple, pour
    créer un index hash :
</p></div>

```sql
CREATE INDEX name ON table USING HASH (column);
```

<div class="pgContent"><p>
   </p></div>

### 11\.2\.1\. B\-Tree { id="INDEXES-TYPES-BTREE" }

<div class="pgContent"><a id="id-1.5.10.5.3.2" class="indexterm"></a><a id="id-1.5.10.5.3.3" class="indexterm"></a><p>
   Les index B-tree savent traiter les requêtes d'égalité et par
   tranches sur des données qu'il est possible de trier. En particulier,
   l'optimiseur de requêtes de <span class="productname">PostgreSQL</span>
   considère l'utilisation d'un index B-tree lorsqu'une colonne indexée est
   utilisée dans une comparaison qui utilise un de ces opérateurs :

</p><pre class="synopsis">
&lt;   &lt;=   =   &gt;=   &gt;
</pre><p>

   Les constructions équivalentes à des combinaisons de ces opérateurs, comme
   <code class="literal">BETWEEN</code> et <code class="literal">IN</code>, peuvent aussi être
   implémentées avec une recherche par index B-tree. Une condition
   <code class="literal">IS NULL</code> ou <code class="literal">IS NOT NULL</code> sur une colonne
   indexée peut aussi être utilisée avec un index B-tree.
  </p><p>
   L'optimiseur peut aussi utiliser un index B-tree pour des requêtes
   qui utilisent les opérateurs de recherche de motif <code class="literal">LIKE</code>
   et <code class="literal">~</code> <span class="emphasis"><em>si</em></span> le motif est une constante et
   se trouve au début de la chaîne à rechercher  --  par exemple,
   <code class="literal">col LIKE 'foo%'</code> ou <code class="literal">col ~ '^foo'</code>, mais
   pas <code class="literal">col LIKE '%bar'</code>. Toutefois, si la base de données
   n'utilise pas la locale C, il est nécessaire de créer l'index avec
   une classe d'opérateurs spéciale pour supporter l'indexation à correspondance
   de modèles. Voir la <a class="xref" href="indexes-opclass.html" title="11.10. Classes et familles d'opérateurs">Section 11.10</a> ci-dessous. Il est
   aussi possible d'utiliser des index B-tree pour <code class="literal">ILIKE</code> et
   <code class="literal">~*</code>, mais seulement si le modèle débute par des caractères
   non alphabétiques, c'est-à-dire des caractères non affectés par les
   conversions majuscules/minuscules.
  </p><p>
   Les index B-tree peuvent aussi être utilisés pour récupérer des données
   triées. Ce n'est pas toujours aussi rapide qu'un simple parcours séquentiel
   suivi d'un tri, mais c'est souvent utile.
  </p></div>

### 11\.2\.2\. Hash { id="INDEXES-TYPES-HASH" }

<div class="pgContent"><a id="id-1.5.10.5.4.2" class="indexterm"></a><a id="id-1.5.10.5.4.3" class="indexterm"></a><p>
    Les index Hash enregistrent un code de hachage sur 32 bits dérivé de la
    valeur d'une colonne indexée. De ce fait, de tels index peuvent seulement
    gérer des comparaisons simples d'égalité. Le planificateur de requêtes
    considère l'utilisation d'un index hash quand une colonne indexée est
    impliquée dans une comparaison avec l'opérateur d'égalité :
    </p><pre class="synopsis">=</pre><p>
   </p></div>

### 11\.2\.3\. GiST { id="INDEXES-TYPE-GIST" }

<div class="pgContent"><a id="id-1.5.10.5.5.2" class="indexterm"></a><a id="id-1.5.10.5.5.3" class="indexterm"></a><p>
   Les index GiST ne constituent pas un unique type d'index, mais plutôt une infrastructure
   à l'intérieur de laquelle plusieurs stratégies d'indexage peuvent être implémentées.
   De cette façon, les opérateurs particuliers avec lesquels un index GiST peut
   être utilisé varient en fonction de la stratégie d'indexage (la <em class="firstterm">classe
    d'opérateur</em>). Par exemple, la distribution standard de
   <span class="productname">PostgreSQL</span> inclut des classes d'opérateurs GiST
   pour plusieurs types de données géométriques à deux dimensions, qui supportent
   des requêtes indexées utilisant ces opérateurs :

</p><pre class="synopsis">
&lt;&lt;   &amp;&lt;   &amp;&gt;   &gt;&gt;   &lt;&lt;|   &amp;&lt;|   |&amp;&gt;   |&gt;&gt;   @&gt;   &lt;@   ~=   &amp;&amp;
</pre><p>

   Voir la <a class="xref" href="functions-geometry.html" title="9.11. Fonctions et opérateurs de géométrie">Section 9.11</a> pour connaître la
   signification de ces opérateurs.
   Les classes d'opérateurs GiST incluses dans la distribution standard sont
   documentées dans <a class="xref" href="gist-builtin-opclasses.html#GIST-BUILTIN-OPCLASSES-TABLE" title="Tableau 68.1. Classes d'opérateur GiST internes">Tableau 68.1</a>.
   Beaucoup de classes d'opérateurs GiST sont disponibles dans l'ensemble
   des <code class="literal">contrib</code> ou comme projet séparé. Pour plus
   d'informations, voir <a class="xref" href="gist.html" title="Chapitre 68. Index GiST">Chapitre 68</a>.
  </p><p>
   Les index GiST sont aussi capables d'optimiser des recherches du type
   <span class="quote">« <span class="quote">voisin-le-plus-proche</span> »</span>
   (<span class="foreignphrase"><em class="foreignphrase">nearest-neighbor</em></span>), comme :
   </p></div>

```sql
SELECT * FROM places ORDER BY location <-> point '(101,456)' LIMIT 10;

   
```

<div class="pgContent"><p>
   qui trouve les dix places les plus proches d'une cible donnée. Cette
   fonctionnalité dépend de nouveau de la classe d'opérateurs utilisée.
   Dans <a class="xref" href="gist-builtin-opclasses.html#GIST-BUILTIN-OPCLASSES-TABLE" title="Tableau 68.1. Classes d'opérateur GiST internes">Tableau 68.1</a>, les opérateurs pouvant
   être utilisés de cette façon sont listés dans la colonne <span class="quote">« <span class="quote">Opérateurs
    de tri</span> »</span>.
  </p></div>

### 11\.2\.4\. SP\-GiST { id="INDEXES-TYPE-SPGIST" }

<div class="pgContent"><a id="id-1.5.10.5.6.2" class="indexterm"></a><a id="id-1.5.10.5.6.3" class="indexterm"></a><p>
   Les index SP-GiST, tout comme les index GiST, offrent une infrastructure
   qui supporte différents types de recherches. SP-GiST permet l'implémentation
   d'une grande étendue de structures de données non balancées, stockées sur
   disque comme les <span class="foreignphrase"><em class="foreignphrase">quadtrees</em></span>, les arbres k-d, et
   les arbres <span class="foreignphrase"><em class="foreignphrase">radix</em></span>.
   <span class="productname">PostgreSQL</span> inclut les classes
   d'opérateurs SP-GiST pour les points à deux dimensions, qui supportent les
   requêtes indexées en utilisant les opérateurs suivants :

</p><pre class="synopsis">
&lt;&lt;   &gt;&gt;   ~=   &lt;@   &lt;&lt;|   |&gt;&gt;
</pre><p>

   (Voir <a class="xref" href="functions-geometry.html" title="9.11. Fonctions et opérateurs de géométrie">Section 9.11</a> pour la signification de ces
   opérateurs.)
   Les classes d'opérateurs SP-GiST incluses dans la distribution standard sont
   documentées dans <a class="xref" href="spgist-builtin-opclasses.html#SPGIST-BUILTIN-OPCLASSES-TABLE" title="Tableau 69.1. Classes d'opérateur SP-GiST internes">Tableau 69.1</a>.
   Pour plus d'informations, voir <a class="xref" href="spgist.html" title="Chapitre 69. Index SP-GiST">Chapitre 69</a>.
  </p><p>
   Comme GiST, SP-GiST supporte les recherches de type
   <span class="quote">« <span class="quote">voisin-le-plus-proche</span> »</span>. Pour les classes d'opérateurs SP-GiST
   qui supportent le tri par distance, l'opérateur correspondant est spécifié
   dans la colonne <span class="quote">« <span class="quote">Opérateurs d'ordre</span> »</span> dans
   <a class="xref" href="spgist-builtin-opclasses.html#SPGIST-BUILTIN-OPCLASSES-TABLE" title="Tableau 69.1. Classes d'opérateur SP-GiST internes">Tableau 69.1</a>.
  </p></div>

### 11\.2\.5\. GIN { id="INDEXES-TYPES-GIN" }

<div class="pgContent"><a id="id-1.5.10.5.7.2" class="indexterm"></a><a id="id-1.5.10.5.7.3" class="indexterm"></a><p>
   Les index GIN sont des <span class="quote">« <span class="quote">index inversés</span> »</span> qui sont appropriés
   quand les valeurs à index contiennent plusieurs valeurs composantes, comme
   les tableaux. Un index inversé contient une entrée séparée pour
   chaque valeur composante, et peut gérer efficacement les requêtes testant
   la présence de valeurs composantes spécifiques.
  </p><p>
   Comme GiST et SP-GiST, GIN supporte
   différentes stratégies d'indexation utilisateur. Les
   opérateurs particuliers avec lesquels un index GIN peut être utilisé varient
   selon la stratégie d'indexation. Par exemple, la distribution standard de
   <span class="productname">PostgreSQL</span> inclut une classe d'opérateurs GIN pour
   des tableaux à une dimension qui supportent les requêtes indexées utilisant
   ces opérateurs :

</p><pre class="synopsis">
&lt;@   @&gt;   =   &amp;&amp;
</pre><p>

   Voir <a class="xref" href="functions-array.html" title="9.19. Fonctions et opérateurs tableau">Section 9.19</a> pour la signification de ces
   opérateurs.
   Les classes d'opérateurs GIN incluses dans la distribution standard sont
   documentées dans <a class="xref" href="gin-builtin-opclasses.html#GIN-BUILTIN-OPCLASSES-TABLE" title="Tableau 70.1. Classes d'opérateur GIN natives">Tableau 70.1</a>.
   Beaucoup d'autres classes d'opérateurs GIN sont disponibles dans les modules
   <code class="literal">contrib</code> ou dans des projets séparés. Pour plus d'informations,
   voir <a class="xref" href="gin.html" title="Chapitre 70. Index GIN">Chapitre 70</a>.
  </p></div>

### 11\.2\.6\. BRIN { id="INDEXES-TYPES-BRIN" }

<div class="pgContent"><a id="id-1.5.10.5.8.2" class="indexterm"></a><a id="id-1.5.10.5.8.3" class="indexterm"></a><p>
   Les index BRIN (raccourci pour <span class="foreignphrase"><em class="foreignphrase">Block Range
   INdexes</em></span>) stockent des résumés sur les valeurs enregistrées
   dans des blocs physiques successifs de la table. De ce fait, ils sont plus
   efficaces pour les colonnes dont les valeurs sont corrélées avec l'ordre
   physique des lignes dans la table. Comme GiST, SP-GiST et GIN, BRIN
   supporte plusieurs stratégies d'indexation, et les opérateurs compatibles
   avec un index BRIN varient suivant la stratégie d'indexation. Pour les
   types de données qui ont un ordre de tri linéaire, la donnée indexée
   correspond aux valeurs minimale et maximale des valeurs de la colonne pour
   chaque ensemble de blocs. Cela supporte les requêtes indexées utilisant
   ces opérateurs :

</p><pre class="synopsis">
&lt;   &lt;=   =   &gt;=   &gt;
</pre><p>

   Les classes d'opérateurs BRIN incluses dans la distribution standard sont
   documentées dans <a class="xref" href="brin-builtin-opclasses.html#BRIN-BUILTIN-OPCLASSES-TABLE" title="Tableau 71.1. Classe d'opérateur BRIN intégrée">Tableau 71.1</a>. Pour plus
   d'informations, voir <a class="xref" href="brin.html" title="Chapitre 71. Index BRIN">Chapitre 71</a>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="index-intro.html" title="11.1. Introduction"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 11.1. Introduction</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/indexes-types.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="indexes-multicolumn.html" title="11.3. Index multicolonnes">11.3. Index multicolonnes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/indexes-types.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/indices.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
