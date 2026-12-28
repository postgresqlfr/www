---
title: "2.7. Fonctions d'agrégat"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-sql.html">Le langage <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Fonctions d'agrégat</span><div class="supported-versions">Supported Versions: <a href="../18/tutorial-agg.html">18</a> / <a href="../17/tutorial-agg.html">17</a> / <strong>16</strong> / <a href="../15/tutorial-agg.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="tutorial-join.html" title="2.6. Jointures entre les tables"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 2.6. Jointures entre les tables</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/tutorial-agg.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-update.html" title="2.8. Mises à jour">2.8. Mises à jour <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 2\.7\. Fonctions d'agrégat { id="TUTORIAL-AGG" }

<div class="pgContent"><a id="id-1.4.4.8.2" class="indexterm"></a><p>
    Comme la plupart des autres produits de bases de données relationnelles,
    <span class="productname">PostgreSQL</span> supporte les <em class="firstterm">fonctions
    d'agrégat</em>. Une fonction d'agrégat calcule un seul résultat à
    partir de plusieurs lignes en entrée. Par exemple, il y a des agrégats pour
    calculer le nombre (<code class="function">count</code>), la somme
    (<code class="function">sum</code>), la moyenne (<code class="function">avg</code>), le
    maximum (<code class="function">max</code>) et le minimum (<code class="function">min</code>)
    d'un ensemble de lignes.
   </p><p>
    Comme exemple, nous pouvons trouver la température la plus haute parmi les
    températures basses avec :

</p></div>

```sql
SELECT max(t_basse) FROM temps;
```

<div class="pgContent"><p>

</p><pre class="screen"> max
-----
  46
(1 row)</pre><p>
   </p><p>
    <a id="id-1.4.4.8.5.1" class="indexterm"></a>

    Si nous voulons connaître dans quelle ville (ou villes) ces lectures se
    sont produites, nous pouvons essayer :

</p></div>

```sql
SELECT ville FROM temps WHERE t_basse = max(t_basse);
FAUX
```

<div class="pgContent"><p>

    mais cela ne marchera pas puisque l'agrégat <code class="function">max</code> ne
    peut pas être utilisé dans une clause <code class="literal">WHERE</code> (cette
    restriction existe parce que la clause <code class="literal">WHERE</code> détermine
    les lignes qui seront traitées par l'agrégat ; donc les lignes
    doivent être évaluées avant que les fonctions d'agrégat ne calculent
    leur résultat). Cependant, comme cela est souvent le cas, la requête peut
    être répétée pour arriver au résultat attendu, ici en utilisant une
    <em class="firstterm">sous-requête</em> :

</p></div>

```sql
SELECT ville FROM temps
    WHERE t_basse = (SELECT max(t_basse) FROM temps);
```

<div class="pgContent"><p>

</p><pre class="screen">     ville
---------------
 San Francisco
(1 row)</pre><p>

    Ceci est correct, car la sous-requête est un calcul indépendant qui traite
    son propre agrégat séparément à partir de ce qui se passe dans la requête
    externe.
   </p><p>
    <a id="id-1.4.4.8.6.1" class="indexterm"></a>
    <a id="id-1.4.4.8.6.2" class="indexterm"></a>

    Les agrégats sont également très utiles s'ils sont combinés avec les clauses
    <code class="literal">GROUP BY</code>. Par exemple, nous pouvons obtenir le nombre de
    prises de température et la
    température la plus haute parmi les températures basses observées dans
    chaque ville avec :

</p></div>

```sql
SELECT ville, count(*), max(t_basse)
    FROM temps
    GROUP BY ville;
```

<div class="pgContent"><p>

</p><pre class="screen">     ville     | count | max
---------------+-------|-----
 Hayward       |     1 |  37
 San Francisco |     2 |  46
(2 rows)</pre><p>

    ce qui nous donne une ligne par ville dans le résultat. Chaque résultat
    d'agrégat est calculé avec les lignes de la table correspondant à la ville.
    Nous pouvons filtrer ces lignes groupées en utilisant
    <code class="literal">HAVING</code> :

</p></div>

```sql
SELECT ville, count(*), max(t_basse)
    FROM temps
    GROUP BY ville
    HAVING max(t_basse) < 40;
```

<div class="pgContent"><p>

</p><pre class="screen">  ville  | count | max
---------+-------+-----
 Hayward |     1 |  37
(1 row)</pre><p>

    ce qui nous donne le même résultat uniquement pour les villes qui ont
    toutes leurs valeurs de  <code class="structfield">t_basse</code> en dessous de
    40. Pour finir, si nous nous préoccupons seulement des villes dont le nom
    commence par <span class="quote">« <span class="quote"><code class="literal">S</code></span> »</span>, nous pouvons faire :

</p><pre class="programlisting">SELECT ville, count(*), max(t_basse)
    FROM temps
    WHERE ville LIKE 'S%' -- <span id="co.tutorial-agg-like"></span>(1)
    GROUP BY ville;</pre><p>

</p><pre class="screen">
     city      | count | max
---------------+-------+-----
 San Francisco |     2 |  46
(1 row)
</pre><p>
   </p><div class="calloutlist"><table border="0" summary="Callout list"><tr><td width="5%" valign="top" align="left"><p><a href="#co.tutorial-agg-like">(1)</a> </p></td><td valign="top" align="left"><p>
      L'opérateur <code class="literal">LIKE</code> fait la correspondance avec un
      motif ; cela est expliqué dans la <a class="xref" href="functions-matching.html" title="9.7. Correspondance de motif">Section 9.7</a>.
     </p></td></tr></table></div><p>
   </p><p>
    Il est important de comprendre l'interaction entre les agrégats et les
    clauses <acronym class="acronym">SQL</acronym> <code class="literal">WHERE</code> et
    <code class="literal">HAVING</code>. La différence fondamentale entre
    <code class="literal">WHERE</code> et <code class="literal">HAVING</code> est que
    <code class="literal">WHERE</code> sélectionne les lignes en entrée avant que les
    groupes et les agrégats ne soient traités (donc, cette clause contrôle les
    lignes qui se retrouvent dans le calcul de l'agrégat), tandis que
    <code class="literal">HAVING</code> sélectionne les lignes groupées après que les
    groupes et les agrégats ont été traités. Donc, la clause
    <code class="literal">WHERE</code> ne doit pas contenir de fonctions d'agrégat ;
    cela n'a aucun sens d'essayer d'utiliser un agrégat pour déterminer les
    lignes en entrée des agrégats. D'un autre côté, la clause
    <code class="literal">HAVING</code> contient toujours des fonctions d'agrégat (pour
    être précis, vous êtes autorisés à écrire une clause
    <code class="literal">HAVING</code> qui n'utilise pas d'agrégat, mais c'est rarement
    utilisé. La même condition pourra être utilisée plus efficacement par un
    <code class="literal">WHERE</code>).
   </p><p>
    Dans l'exemple précédent, nous pouvons appliquer la restriction sur le nom
    de la ville dans la clause <code class="literal">WHERE</code> puisque cela ne
    nécessite aucun agrégat. C'est plus efficace que d'ajouter la restriction
    dans <code class="literal">HAVING</code> parce que nous évitons le groupement et les
    calculs d'agrégat pour toutes les lignes qui ont échoué lors du contrôle
    fait par <code class="literal">WHERE</code>.
   </p><p>
    Une autre façon de sélectionner les lignes qui vont dans le calcul d'un
    agrégat est d'utiliser la clause <code class="literal">FILTER</code>, qui est une
    option par agrégat :

</p></div>

```sql
SELECT ville, count(*) FILTER (WHERE t_basse < 45), max(t_basse)
    FROM temps
    GROUP BY ville;
```

<div class="pgContent"><p>

</p><pre class="screen">
     city      | count | max
---------------+-------+-----
 Hayward       |     1 |  37
 San Francisco |     1 |  46
(2 rows)
</pre><p>

    <code class="literal">FILTER</code> ressemble beaucoup à <code class="literal">WHERE</code>,
    sauf qu'elle supprime les lignes uniquement sur l'entrée de la fonction
    d'agrégat à laquelle elle est attachée. Dans cet exemple, l'agrégat
    <code class="literal">count</code> compte seulement les lignes pour lesquelles la
    colonne <code class="literal">t_basse</code> a une valeur inférieure à 45 alors que
    l'agrégat <code class="literal">max</code> est toujours appliqué à toutes les lignes,
    donc il trouve toujours la valeur 46.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="tutorial-join.html" title="2.6. Jointures entre les tables"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 2.6. Jointures entre les tables</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/tutorial-agg.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-update.html" title="2.8. Mises à jour">2.8. Mises à jour <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/tutorial-agg.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/query.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
