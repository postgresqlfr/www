---
title: "11.10. Classes et familles d'opérateurs"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Classes et familles d'opérateurs</span><div class="supported-versions">Supported Versions: <a href="../18/indexes-opclass.html">18</a> / <a href="../17/indexes-opclass.html">17</a> / <strong>16</strong> / <a href="../15/indexes-opclass.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="indexes-index-only-scans.html" title="11.9. Parcours d&#x27;index seul et index couvrants"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 11.9. Parcours d&#x27;index seul et index couvrants</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/indexes-opclass.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="indexes-collations.html" title="11.11. Index et collationnements">11.11. Index et collationnements <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 11\.10\. Classes et familles d'opérateurs { id="INDEXES-OPCLASS" }

<div class="pgContent"><a id="id-1.5.10.13.2" class="indexterm"></a><a id="id-1.5.10.13.3" class="indexterm"></a><p>
  Une définition d'index peut indiquer une <em class="firstterm">classe
   d'opérateurs</em> pour chaque colonne de l'index.
  </p><pre class="synopsis">CREATE INDEX <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>table</code></em> (<em class="replaceable"><code>colonne</code></em> <em class="replaceable"><code>classe_operateur</code></em> [ ( <em class="replaceable"><code>options classe opérateur</code></em> ) ] [<span class="optional"><em class="replaceable"><code>options de tri</code></em></span>] [<span class="optional">, ...</span>]);</pre><p>

   La classe d'opérateurs identifie les opérateurs que l'index doit utiliser
   sur cette colonne. Par exemple, un index B-tree sur une colonne de type
   <code class="type">int4</code> utilise la classe <code class="literal">int4_ops</code>.
   Cette classe d'opérateurs comprend des fonctions de comparaison pour les
   valeurs de type <code class="type">int4</code>.
   En pratique, la classe d'opérateurs par défaut pour le type de données de la
   colonne est généralement suffisante. Les classes d'opérateurs sont utiles pour
   certains types de données, pour lesquels il peut y avoir plus d'un
   comportement utile de l'index.
   Par exemple, une donnée de type nombre complexe peut être classée
   par sa valeur absolue, ou par sa partie entière.
   Cela peut s'obtenir en définissant deux classes d'opérateurs pour ce
   type de données et en sélectionnant la bonne classe à la création de l'index.
   La classe d'opérateurs détermine l'ordre de tri basique (qui peut ensuite
   être modifié en ajoutant des options de tri comme
   <code class="literal">COLLATE</code>, <code class="literal">ASC</code>/<code class="literal">DESC</code> et/ou
   <code class="literal">NULLS FIRST</code>/<code class="literal">NULLS LAST</code>).
  </p><p>
   Il y a quelques classes d'opérateurs en plus des classes par défaut :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Les classes d'opérateurs <code class="literal">text_pattern_ops</code>,
      <code class="literal">varchar_pattern_ops</code> et
      <code class="literal">bpchar_pattern_ops</code> supportent les index B-tree sur
      les types <code class="type">text</code>, <code class="type">varchar</code> et <code class="type">char</code>,
      respectivement. À la différence des classes d'opérateurs par défaut,
      les valeurs sont comparées strictement caractère par caractère plutôt
      que suivant les règles de tri spécifiques à la localisation.
      Cela rend ces index utilisables pour des requêtes qui effectuent des
      recherches sur des motifs (<code class="literal">LIKE</code> ou des expressions
      régulières POSIX) quand la base de données n'utilise pas la locale standard
      <span class="quote">« <span class="quote">C</span> »</span>.
      Par exemple, on peut indexer une colonne <code class="type">varchar</code>
      comme ceci :
</p><pre class="programlisting">CREATE INDEX test_index ON test_table (col varchar_pattern_ops);</pre><p>
      Il faut créer un index avec la classe d'opérateurs par
      défaut pour que les requêtes qui utilisent une comparaison <code class="literal">&lt;</code>,
      <code class="literal">&lt;=</code>, <code class="literal">&gt;</code> ou <code class="literal">&gt;=</code>
      ordinaire utilisent un index. De telles requêtes ne peuvent pas utiliser
      les classes d'opérateurs
      <code class="literal"><em class="replaceable"><code>xxx</code></em>_pattern_ops</code>.
      Néanmoins, des comparaisons d'égalité ordinaires peuvent utiliser ces
      classes d'opérateurs. Il est possible de créer plusieurs index sur la
      même colonne avec différentes classes d'opérateurs.
      Si la locale C est utilisée, les classes
      d'opérateurs <code class="literal"><em class="replaceable"><code>xxx</code></em>_pattern_ops</code>
      ne sont pas nécessaires, car un index avec une classe d'opérateurs
      par défaut est utilisable pour
      les requêtes de correspondance de modèles dans la locale C.
     </p></li></ul></div><p>
  </p><p>
    Les requêtes suivantes montrent les classes d'opérateurs prédéfinies :

</p></div>

```sql
SELECT am.amname AS index_method,
       opc.opcname AS opclass_name,
       opc.opcintype::regtype AS indexed_type,
       opc.opcdefault AS is_default
    FROM pg_am am, pg_opclass opc
    WHERE opc.opcmethod = am.oid
    ORDER BY index_method, opclass_name;
```

<div class="pgContent"><p>

  </p><p>
   Une classe d'opérateurs n'est qu'un sous-ensemble d'une structure plus
   large appelée <em class="firstterm">famille d'opérateurs</em>. Dans les cas où
   plusieurs types de données ont des comportements similaires, il est
   fréquemment utile de définir des opérateurs identiques pour plusieurs types de
   données et d'autoriser leur utilisation avec des index. Pour cela, les
   classes d'opérateurs de chacun de ces types doivent être groupés dans la
   même famille d'opérateurs. Les opérateurs intertypes sont membres de la
   famille, mais ne sont pas associés avec une seule classe de la famille.
  </p><p>
    Cette version étendue de la requête précédente montre la famille d'opérateurs
    à laquelle appartient chaque classe d'opérateurs :
</p></div>

```sql
SELECT am.amname AS index_method,
       opc.opcname AS opclass_name,
       opf.opfname AS opfamily_name,
       opc.opcintype::regtype AS indexed_type,
       opc.opcdefault AS is_default
    FROM pg_am am, pg_opclass opc, pg_opfamily opf
    WHERE opc.opcmethod = am.oid AND
          opc.opcfamily = opf.oid
    ORDER BY index_method, opclass_name;
  
```

<div class="pgContent"><p>
 </p><p>
  Cette requête affiche toutes les familles d'opérateurs définies et tous les
  opérateurs inclus dans chaque famille :
  </p></div>

```sql
SELECT am.amname AS index_method,
       opf.opfname AS opfamily_name,
       amop.amopopr::regoperator AS opfamily_operator
    FROM pg_am am, pg_opfamily opf, pg_amop amop
    WHERE opf.opfmethod = am.oid AND
          amop.amopfamily = opf.oid
    ORDER BY index_method, opfamily_name, opfamily_operator;
  
```

<div class="pgContent"><p>
 </p><div class="tip"><h3 class="title">Astuce</h3><p>
   <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a> dispose des méta-commandes
   <code class="command">\dAc</code>, <code class="command">\dAf</code> et
   <code class="command">\dAo</code>, qui fournissent des versions un peu plus
   sophistiquées de ces requêtes.
  </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="indexes-index-only-scans.html" title="11.9. Parcours d&#x27;index seul et index couvrants"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 11.9. Parcours d&#x27;index seul et index couvrants</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/indexes-opclass.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="indexes-collations.html" title="11.11. Index et collationnements">11.11. Index et collationnements <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/indexes-opclass.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/indices.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
