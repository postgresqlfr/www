---
title: "11.1. Introduction"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Introduction</span><div class="supported-versions">Supported Versions: <a href="../18/index-intro.html">18</a> / <strong>17</strong> / <a href="../16/index-intro.html">16</a> / <a href="../15/index-intro.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 11. Index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/index-intro.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="indexes-types.html" title="11.2. Types d&#x27;index">11.2. Types d&#x27;index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 11\.1\. Introduction { id="INDEX-INTRO" }

<div class="pgContent"><p>
   Soit une table définie ainsi :
   </p></div>

```sql
CREATE TABLE test1 (
    id integer,
    contenu varchar
);
```

<div class="pgContent"><p>
   et une application qui utilise beaucoup de requêtes de la forme :
</p></div>

```sql
SELECT contenu FROM test1 WHERE id = constante;
```

<div class="pgContent"><p>
   Sans préparation, le système doit lire la table
   <code class="structname">test1</code> dans son intégralité, ligne par ligne, pour
   trouver toutes les lignes qui correspondent. S'il y a beaucoup de lignes
   dans <code class="structname">test1</code>, et que seules quelques lignes
   correspondent à la requête (peut-être même zéro ou une seule), alors,
   clairement, la méthode n'est pas efficace. Mais si le système doit
   maintenir un index sur la colonne <code class="structfield">id</code>, alors il
   peut utiliser une manière beaucoup plus efficace pour trouver les lignes
   recherchées. Il se peut qu'il n'ait ainsi qu'à parcourir quelques niveaux
   d'un arbre de recherche.
  </p><p>
   Une approche similaire est utilisée dans la plupart des livres autres que
   ceux de fiction : les termes et concepts fréquemment recherchés par
   les lecteurs sont listés par ordre alphabétique à la fin du livre. Le
   lecteur qui recherche un mot particulier peut facilement parcourir l'index,
   puis aller directement à la page (ou aux pages) indiquée(s). De la même
   façon que l'auteur doit anticiper les sujets que les lecteurs risquent de
   rechercher, il est de la responsabilité du programmeur de prévoir les index
   qui sont utiles.
  </p><p>
   La commande suivante peut être utilisée pour créer un index sur la colonne
   <code class="structfield">id</code> :
</p></div>

```sql
CREATE INDEX test1_id_index ON test1 (id);
```

<div class="pgContent"><p>
   Le nom <code class="structname">test1_id_index</code> peut être choisi
   librement, mais il est conseillé de choisir un nom qui rappelle le but
   de l'index.
  </p><p>
   Pour supprimer l'index, on utilise la commande <code class="command">DROP INDEX</code>.
   Les index peuvent être ajoutés et retirés des tables à tout moment.
  </p><p>
   Une fois un index créé, aucune intervention supplémentaire n'est
   nécessaire :
   le système met à jour l'index lorsque la table est modifiée et utilise
   l'index dans les requêtes lorsqu'il pense que c'est plus efficace qu'une
   lecture complète de la table. Il faut néanmoins lancer la commande
   <code class="command">ANALYZE</code> régulièrement pour permettre à l'optimiseur
   de requêtes de prendre les bonnes décisions.
   Voir le <a class="xref" href="performance-tips.html" title="Chapitre 14. Conseils sur les performances">Chapitre 14</a> pour comprendre quand et
   pourquoi l'optimiseur décide d'utiliser ou de ne
   <span class="emphasis"><em>pas</em></span> utiliser un index.
  </p><p>
   Les index peuvent aussi bénéficier aux commandes
   <code class="command">UPDATE</code> et <code class="command">DELETE</code> à
   conditions de recherche. De plus, les index peuvent être utilisés dans les
   jointures. Ainsi, un index défini sur une colonne qui fait partie d'une
   condition de jointure peut aussi accélérer significativement les requêtes avec
   jointures.
  </p><p>
   En général, les index <span class="productname">PostgreSQL</span> peuvent être
   utilisées pour optimiser les requêtes qui contiennent une ou plusieurs
   clauses <code class="literal">WHERE</code> ou <code class="literal">JOIN</code> de la forme

</p><pre class="synopsis">
<em class="replaceable"><code>colonne-indexee</code></em> <em class="replaceable"><code>operateur-indexable</code></em> <em class="replaceable"><code>valeur-comparaison</code></em>
</pre><p>

   Ici, la <em class="replaceable"><code>colonne-indexee</code></em> est n'importe quel colonne
   ou expression de la définition de l'index.
   L'<em class="replaceable"><code>operateur-indexable</code></em> est un opérateur qui est un
   membre de la <em class="firstterm">classe d'opérateurs</em> de l'index pour la
   colonne indexée. (Plus de détails là-dessus ci-dessous.) et la
   <em class="replaceable"><code>valeur-comparaison</code></em> peut être toute expression qui
   n'est pas volatile et ne fait pas référence à la table de l'index.
  </p><p>
   Dans certains cas, l'optimiseur de requêtes peut extraire une clause
   indexable de cette forme à partir d'une autre construction SQL. Un exemple
   simple qui, si la clause originale est

</p><pre class="synopsis">
<em class="replaceable"><code>valeur-comparaison</code></em> <em class="replaceable"><code>operateur</code></em> <em class="replaceable"><code>colonne-indexee</code></em>
</pre><p>

   alors elle peut être inversée dans une forme indexable si
   l'<em class="replaceable"><code>operateur</code></em> original a un opérateur de commutation
   qui est un membre de la classe d'opérateurs de l'index.
  </p><p>
   Créer un index sur une grosse table peut prendre beaucoup de temps. Par
   défaut, <span class="productname">PostgreSQL</span> autorise la lecture
   (<code class="command">SELECT</code>)
   sur la table pendant la création d'un index sur celle-ci, mais interdit les
   écritures (<code class="command">INSERT</code>, <code class="command">UPDATE</code>,
   <code class="command">DELETE</code>). Elles sont bloquées jusqu'à la fin de la
   construction de l'index. Dans des environnements de production, c'est
   souvent inacceptable. Il est possible d'autoriser les écritures en
   parallèle de la création d'un index, mais quelques précautions sont à
   prendre. Pour plus d'informations, voir <a class="xref" href="sql-createindex.html#SQL-CREATEINDEX-CONCURRENTLY" title="Construire des index en parallèle">Construire des index en parallèle</a>.
  </p><p>
   Après la création d'un index, le système doit le maintenir synchronisé avec
   la table. Cela rend plus lourdes les opérations de manipulation de données.
   Les index peuvent aussi empêcher la création de <a class="link" href="storage-hot.html" title="65.7. Heap-Only Tuples (HOT)">heap-only tuples</a>.  C'est pourquoi les index qui
   sont peu, voire jamais, utilisés doivent être supprimés.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 11. Index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/index-intro.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="indexes-types.html" title="11.2. Types d&#x27;index">11.2. Types d&#x27;index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/index-intro.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li></ul></div></div>
