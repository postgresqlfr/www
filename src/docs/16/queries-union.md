---
title: "7.4. Combiner des requêtes (UNION, INTERSECT, EXCEPT)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="queries.html">Requêtes</a></span> » <span class="breadcrumb-node">Combiner des requêtes (<code class="literal">UNION</code>,
   <code class="literal">INTERSECT</code>, <code class="literal">EXCEPT</code>)</span><div class="supported-versions">Supported Versions: <a href="../18/queries-union.html">18</a> / <a href="../17/queries-union.html">17</a> / <strong>16</strong> / <a href="../15/queries-union.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="queries-select-lists.html" title="7.3. Listes de sélection"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 7.3. Listes de sélection</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="queries.html" title="Chapitre 7. Requêtes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/queries-union.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="queries-order.html" title="7.5. Tri des lignes (ORDER BY)">7.5. Tri des lignes (ORDER BY) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 7\.4\. Combiner des requêtes (<code class="literal">UNION</code>, <code class="literal">INTERSECT</code>, <code class="literal">EXCEPT</code>) { id="QUERIES-UNION" }

<div class="pgContent"><a id="id-1.5.6.8.2" class="indexterm"></a><a id="id-1.5.6.8.3" class="indexterm"></a><a id="id-1.5.6.8.4" class="indexterm"></a><a id="id-1.5.6.8.5" class="indexterm"></a><a id="id-1.5.6.8.6" class="indexterm"></a><a id="id-1.5.6.8.7" class="indexterm"></a><a id="id-1.5.6.8.8" class="indexterm"></a><p>
   Les résultats de deux requêtes peuvent être combinés en utilisant les
   opérations d'ensemble : union, intersection et différence. La syntaxe
   est
</p><pre class="synopsis"><em class="replaceable"><code>requete1</code></em> UNION [<span class="optional">ALL</span>] <em class="replaceable"><code>requete2</code></em>
<em class="replaceable"><code>requete1</code></em> INTERSECT [<span class="optional">ALL</span>] <em class="replaceable"><code>requete2</code></em>
<em class="replaceable"><code>requete1</code></em> EXCEPT [<span class="optional">ALL</span>] <em class="replaceable"><code>requete2</code></em></pre><p>
   où <em class="replaceable"><code>requete1</code></em> et
   <em class="replaceable"><code>requete2</code></em> sont les requêtes pouvant utiliser
   toutes les fonctionnalités discutées ici.
  </p><p>
   <code class="literal">UNION</code> ajoute effectivement le résultat de
   <em class="replaceable"><code>requete2</code></em> au résultat de
   <em class="replaceable"><code>requete1</code></em> (bien qu'il n'y ait pas de garantie
   qu'il s'agisse de l'ordre dans lequel les lignes sont réellement renvoyées). De
   plus, il élimine les lignes dupliquées du résultat, de la même façon que
   <code class="literal">DISTINCT</code>, sauf si <code class="literal">UNION ALL</code> est utilisée.
  </p><p>
   <code class="literal">INTERSECT</code> renvoie toutes les lignes qui sont à la fois dans le
   résultat de <em class="replaceable"><code>requete1</code></em> et dans le résultat de
   <em class="replaceable"><code>requete2</code></em>. Les lignes dupliquées sont éliminées
   sauf si <code class="literal">INTERSECT ALL</code> est utilisé.
  </p><p>
   <code class="literal">EXCEPT</code> renvoie toutes les lignes qui sont dans le résultat de
   <em class="replaceable"><code>requete1</code></em> mais pas dans le résultat de
   <em class="replaceable"><code>requete2</code></em> (ceci est quelquefois appelé la
   <em class="firstterm">différence</em> entre deux requêtes). De nouveau, les lignes
   dupliquées sont éliminées sauf si <code class="literal">EXCEPT ALL</code> est utilisé.
  </p><p>
   Pour calculer l'union, l'intersection ou la différence de deux requêtes, les
   deux requêtes doivent être <span class="quote">« <span class="quote">compatibles pour une union</span> »</span>, ce qui
   signifie qu'elles doivent renvoyer le même nombre de colonnes et que les
   colonnes correspondantes doivent avoir des types de données compatibles,
   comme décrit dans la <a class="xref" href="typeconv-union-case.html" title="10.5. Constructions UNION, CASE et constructions relatives">Section 10.5</a>.
  </p><p>
   Les opérations sur les ensembles peuvent être combinées, par exemple :
</p><pre class="synopsis">
<em class="replaceable"><code>requete1</code></em> UNION <em class="replaceable"><code>requete2</code></em> EXCEPT <em class="replaceable"><code>requete3</code></em>
</pre><p>
   qui est équivalent à :
</p><pre class="synopsis">
(<em class="replaceable"><code>requete1</code></em> UNION <em class="replaceable"><code>requete2</code></em>) EXCEPT <em class="replaceable"><code>requete3</code></em>
</pre><p>
   Comme indiqué ici, vous pouvez utiliser les parenthèses pour contrôler
   l'ordre d'évaluation. Sans les parenthèses, <code class="literal">UNION</code> et
   <code class="literal">EXCEPT</code> font une association de gauche à droite, mais
   <code class="literal">INTERSECT</code> a une priorité plus forte que ces deux
   opérateurs. De ce fait :
</p><pre class="synopsis">
<em class="replaceable"><code>requete1</code></em> UNION <em class="replaceable"><code>requete2</code></em> INTERSECT <em class="replaceable"><code>requete3</code></em>
</pre><p>
   signifie
</p><pre class="synopsis">
<em class="replaceable"><code>requete1</code></em> UNION (<em class="replaceable"><code>requete2</code></em> INTERSECT <em class="replaceable"><code>requete3</code></em>)
</pre><p>
   Vous pouvez aussi entourer une <em class="replaceable"><code>requête</code></em>
   individuelle avec des parenthèses. C'est important si la
   <em class="replaceable"><code>requête</code></em> a besoin d'utiliser une des clauses
   discutées dans les sections suivantes, telles que
   <code class="literal">LIMIT</code>. Sans les parenthèses, vous obtiendrez soit une
   erreur de syntaxe soit une interprétation de cette clausse comme
   s'appliquant à la sortie de l'opération ensembliste plutôt que sur une de
   ses entrées. Par exemple :
</p><pre class="synopsis">
SELECT a FROM b UNION SELECT x FROM y LIMIT 10
</pre><p>
   est acceptée, mais signifie :
</p><pre class="synopsis">
(SELECT a FROM b UNION SELECT x FROM y) LIMIT 10
</pre><p>
   et non pas :
</p><pre class="synopsis">
SELECT a FROM b UNION (SELECT x FROM y LIMIT 10)
</pre><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="queries-select-lists.html" title="7.3. Listes de sélection"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 7.3. Listes de sélection</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="queries.html" title="Chapitre 7. Requêtes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/queries-union.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="queries-order.html" title="7.5. Tri des lignes (ORDER BY)">7.5. Tri des lignes (ORDER BY) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/queries-union.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/queries.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
