---
title: "F.8. btree_gist -- classes d'opérateurs GiST pour un comportement de type B-tree"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">btree_gist  --  classes d'opérateurs GiST pour un comportement de type
  B-tree</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/btree-gist.html">17</a> / <a href="../16/btree-gist.html">16</a> / <a href="../15/btree-gist.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="btree-gin.html" title="F.7. btree_gin  --  classes d&#x27;opérateurs GIN avec un comportement de type
  B-tree"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.7. btree_gin  --  classes d&#x27;opérateurs GIN avec un comportement de type
  B-tree</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/btree-gist.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="citext.html" title="F.9. citext  --  un type chaîne de caractères insensible à la casse">F.9. citext  --  un type chaîne de caractères insensible à la casse <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.8\. btree\_gist \-\- classes d'opérateurs GiST pour un comportement de type B\-tree { id="BTREE-GIST" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="btree-gist.html#BTREE-GIST-EXAMPLE-USAGE">F.8.1. Exemple d'utilisation</a></span></dt><dt><span class="sect2"><a href="btree-gist.html#BTREE-GIST-AUTHORS">F.8.2. Auteurs</a></span></dt></dl></div><a id="id-1.11.7.19.2" class="indexterm"></a><p>
  <code class="filename">btree_gist</code> fournit des classes d'opérateurs
  GiST qui codent un comportement équivalent à celui du B-tree pour les
  types de données
  <code class="type">int2</code>, <code class="type">int4</code>, <code class="type">int8</code>, <code class="type">float4</code>,
  <code class="type">float8</code>, <code class="type">numeric</code>, <code class="type">timestamp with time
   zone</code>,
  <code class="type">timestamp without time zone</code>, <code class="type">time with time zone</code>,
  <code class="type">time without time zone</code>, <code class="type">date</code>, <code class="type">interval</code>,
  <code class="type">oid</code>, <code class="type">money</code>, <code class="type">char</code>,
  <code class="type">varchar</code>, <code class="type">text</code>, <code class="type">bytea</code>, <code class="type">bit</code>,
  <code class="type">varbit</code>, <code class="type">macaddr</code>, <code class="type">macaddr8</code>, <code class="type">inet</code>,
  <code class="type">cidr</code>, <code class="type">uuid</code>, <code class="type">bool</code> et tous les types <code class="type">enum</code>.
 </p><p>
  En règle générale, ces classes d'opérateurs ne sont pas plus performantes
  que les méthodes standard d'indexage équivalentes du B-tree. Et il
  leur manque une fonctionnalité majeure : la possibilité d'assurer
  l'unicité. Néanmoins, elles fournissent d'autres fonctionnalités qui ne sont
  pas disponibles avec un index B-tree, comme décrit ci-dessous. De plus, ces
  classes d'opérateurs sont utiles quand un index GiST multi-colonnes est
  nécessaire, quand certaines colonnes sont d'un type de données seulement
  indexable avec GiST. Enfin, ces classes d'opérateurs sont utiles pour tester
  GiST et comme base de développement pour d'autres classes d'opérateurs GiST.
 </p><p>
  En plus des opérateurs de recherche B-tree typiques, <code class="filename">btree_gist</code>
  fournit aussi un support pour <code class="literal">&lt;&gt;</code> (<span class="quote">« <span class="quote">non
   égale</span> »</span>). C'est utile en combinaison avec une
  <a class="link" href="sql-createtable.html#SQL-CREATETABLE-EXCLUDE">contrainte d'exclusion</a>, comme
  décrit ci-dessous.
 </p><p>
  De plus, pour les types de données disposant d'une métrique naturelle pour la
  distance, <code class="filename">btree_gist</code> définit un opérateur de distance,
  <code class="literal">&lt;-&gt;</code>, et fournit un support par index GiST pour les
  recherches du type voisin-le-plus-proche en utilisant cet opérateur. Les
  opérateurs de distance sont fournis pour
  <code class="type">int2</code>, <code class="type">int4</code>, <code class="type">int8</code>, <code class="type">float4</code>,
  <code class="type">float8</code>, <code class="type">timestamp with time zone</code>,
  <code class="type">timestamp without time zone</code>,
  <code class="type">time without time zone</code>, <code class="type">date</code>, <code class="type">interval</code>,
  <code class="type">oid</code> et <code class="type">money</code>.
 </p><p>
  Par défaut, <code class="filename">btree_gist</code> construit les index
  <acronym class="acronym">GiST</acronym> avec la fonction <code class="function">sortsupport</code> dans
  le mode <em class="firstterm">sorted</em>. Habituellement, ceci a pour conséquence
  une construction bien plus rapide de l'index. Cependant, il est possible de
  revenir à la stratégie des buffers en utilisant le paramètre
  <code class="literal">buffering</code> lors de la création de l'index.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p></div>

### F\.8\.1\. Exemple d'utilisation { id="BTREE-GIST-EXAMPLE-USAGE" }

<div class="pgContent"><p>
   Exemple simple d'utilisation de <code class="literal">btree_gist</code> au lieu
   d'un index <code class="literal">btree</code> :
  </p></div>

```sql
CREATE TABLE test (a int4);
-- création de l'index
CREATE INDEX testidx ON test USING GIST (a);
-- requête
SELECT * FROM test WHERE a < 10;
-- recherche du plus proche voisin: trouver les dix entrées les plus
-- proches de "42"
SELECT *, a &lt;-&gt; 42 AS dist FROM test ORDER BY a &lt;-&gt; 42 LIMIT 10;
```

<div class="pgContent"><p>
   Utiliser une <a class="link" href="sql-createtable.html#SQL-CREATETABLE-EXCLUDE">contrainte
   d'exclusion</a> pour imposer qu'une cage dans un zoo
   ne contienne qu'un seul type d'animal :
  </p><pre class="programlisting">
=&amp;gt; CREATE TABLE zoo (
  cage   INTEGER,
  animal TEXT,
  EXCLUDE USING GIST (cage WITH =, animal WITH &amp;lt;&amp;gt;)
);

=&amp;gt; INSERT INTO zoo VALUES(123, 'zebra');
INSERT 0 1
=&amp;gt; INSERT INTO zoo VALUES(123, 'zebra');
INSERT 0 1
=&amp;gt; INSERT INTO zoo VALUES(123, 'lion');
ERROR:  conflicting key value violates exclusion constraint "zoo_cage_animal_excl"
DETAIL:  Key (cage, animal)=(123, lion) conflicts with existing key (cage, animal)=(123, zebra).
=&amp;gt; INSERT INTO zoo VALUES(124, 'lion');
INSERT 0 1
</pre></div>

### F\.8\.2\. Auteurs { id="BTREE-GIST-AUTHORS" }

<div class="pgContent"><p>
   Teodor Sigaev (<code class="email">&lt;<a class="email" href="mailto:teodor@stack.net">teodor@stack.net</a>&gt;</code>), Oleg Bartunov
   (<code class="email">&lt;<a class="email" href="mailto:oleg@sai.msu.su">oleg@sai.msu.su</a>&gt;</code>), Janko Richter
   (<code class="email">&lt;<a class="email" href="mailto:jankorichter@yahoo.de">jankorichter@yahoo.de</a>&gt;</code>) et Paul Jungwirth
   (<code class="email">&lt;<a class="email" href="mailto:pj@illuminatedcomputing.com">pj@illuminatedcomputing.com</a>&gt;</code>). Voir le <a class="ulink" href="http://www.sai.msu.su/~megera/postgres/gist" target="_top">site sur GiST</a>
   pour plus d'informations.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="btree-gin.html" title="F.7. btree_gin  --  classes d&#x27;opérateurs GIN avec un comportement de type
  B-tree"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.7. btree_gin  --  classes d&#x27;opérateurs GIN avec un comportement de type
  B-tree</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/btree-gist.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="citext.html" title="F.9. citext  --  un type chaîne de caractères insensible à la casse">F.9. citext  --  un type chaîne de caractères insensible à la casse <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/btree-gist.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/btree-gist.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
