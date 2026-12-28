---
title: "2.5. Interroger une table"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-sql.html">Le langage <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Interroger une table</span><div class="supported-versions">Supported Versions: <a href="../18/tutorial-select.html">18</a> / <a href="../17/tutorial-select.html">17</a> / <strong>16</strong> / <a href="../15/tutorial-select.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="tutorial-populate.html" title="2.4. Remplir une table avec des lignes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 2.4. Remplir une table avec des lignes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/tutorial-select.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-join.html" title="2.6. Jointures entre les tables">2.6. Jointures entre les tables <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 2\.5\. Interroger une table { id="TUTORIAL-SELECT" }

<div class="pgContent"><p>
    <a id="id-1.4.4.6.2.1" class="indexterm"></a>
    <a id="id-1.4.4.6.2.2" class="indexterm"></a>

    Pour retrouver les données d'une table, elle est
    <em class="firstterm">interrogée</em>. Une instruction <acronym class="acronym">SQL</acronym>
    <code class="command">SELECT</code> est utilisée pour faire cela. L'instruction est
    divisée en liste de sélection (la partie qui liste les colonnes à
    retourner), une liste de tables (la partie qui liste les tables à partir
    desquelles les données seront retrouvées) et une qualification optionnelle
    (la partie qui spécifie les restrictions). Par exemple, pour retrouver
    toutes les lignes de la table <code class="structname">temps</code>,
    saisissez :
</p></div>

```sql
SELECT * FROM temps;
```

<div class="pgContent"><p>
    Ici, <code class="literal">*</code> est un raccourci pour <span class="quote">« <span class="quote">toutes les
    colonnes</span> »</span>.
    <a href="#ftn.id-1.4.4.6.2.10" class="footnote"><sup class="footnote" id="id-1.4.4.6.2.10">[2]</sup></a>
    Donc, le même résultat pourrait être obtenu avec :
</p></div>

```sql
SELECT ville, t_basse, t_haute, prcp, date FROM temps;
```

<div class="pgContent"><p>

    Le résultat devrait être ceci :

</p><pre class="screen">     ville     | t_basse | t_haute | prcp |    date
---------------+---------+---------+------+------------
 San Francisco |      46 |   50    | 0.25 | 1994-11-27
 San Francisco |      43 |   57    |    0 | 1994-11-29
 Hayward       |      37 |   54    |      | 1994-11-29
(3 rows)</pre><p>
   </p><p>
    Vous pouvez écrire des expressions, pas seulement des références à de
    simples colonnes, dans la liste de sélection. Par exemple, vous pouvez
    faire :
</p></div>

```sql
SELECT ville, (t_haute+t_basse)/2 AS temp_moy, date FROM temps;
```

<div class="pgContent"><p>
    Cela devrait donner :
</p><pre class="screen">     ville     | temp_moy |    date
---------------+----------+------------
 San Francisco |       48 | 1994-11-27
 San Francisco |       50 | 1994-11-29
 Hayward       |       45 | 1994-11-29
(3 rows)</pre><p>
    Notez comment la clause <code class="literal">AS</code> est utilisée pour renommer
    la sortie d'une colonne (cette clause <code class="literal">AS</code> est
    optionnelle).
   </p><p>
    Une requête peut être <span class="quote">« <span class="quote">qualifiée</span> »</span> en ajoutant une clause
    <code class="literal">WHERE</code> qui spécifie les lignes souhaitées. La clause
    <code class="literal">WHERE</code> contient une expression booléenne et seules les
    lignes pour lesquelles l'expression booléenne est vraie sont renvoyées. Les
    opérateurs booléens habituels (<code class="literal">AND</code>,
    <code class="literal">OR</code> et <code class="literal">NOT</code>) sont autorisés dans la
    qualification. Par exemple, ce qui suit recherche le temps à San Francisco
    les jours pluvieux :

</p></div>

```sql
SELECT * FROM temps
    WHERE ville = 'San Francisco' AND prcp > 0.0;
```

<div class="pgContent"><p>
    Résultat :
</p><pre class="screen">     ville     | t_basse | t_haute | prcp |    date
---------------+---------+---------+------+------------
 San Francisco |      46 |      50 | 0.25 | 1994-11-27
(1 row)</pre><p>
   </p><p>
    <a id="id-1.4.4.6.5.1" class="indexterm"></a>

    Vous pouvez demander à ce que les résultats d'une requête soient renvoyés
    dans un ordre trié :

</p></div>

```sql
SELECT * FROM temps
ORDER BY ville;
```

<div class="pgContent"><p>

</p><pre class="screen"> ville        | t_basse | t_haute | prcp |    date
--------------+---------+---------+------+------------
Hayward       |      37 |      54 |      | 1994-11-29
San Francisco |      43 |      57 |    0 | 1994-11-29
San Francisco |      46 |      50 | 0.25 | 1994-11-27</pre><p>

    Dans cet exemple, l'ordre de tri n'est pas spécifié complètement, donc vous
    pouvez obtenir les lignes San Francisco dans n'importe quel ordre. Mais,
    vous auriez toujours obtenu les résultats affichés ci-dessus si vous aviez
    fait :

</p></div>

```sql
SELECT * FROM temps
ORDER BY ville, t_basse;
```

<div class="pgContent"><p>
</p><p>
    <a id="id-1.4.4.6.6.1" class="indexterm"></a>
    <a id="id-1.4.4.6.6.2" class="indexterm"></a>

    Vous pouvez demander que les lignes dupliquées soient supprimées du
    résultat d'une requête :

</p></div>

```sql
SELECT DISTINCT ville
    FROM temps;
```

<div class="pgContent"><p>

</p><pre class="screen">     ville
---------------
 Hayward
 San Francisco
(2 rows)</pre><p>

    De nouveau, l'ordre des lignes résultat pourrait varier. Vous pouvez vous
    assurer des résultats cohérents en utilisant <code class="literal">DISTINCT</code>
    et <code class="literal">ORDER BY</code> ensemble :
    <a href="#ftn.id-1.4.4.6.6.7" class="footnote"><sup class="footnote" id="id-1.4.4.6.6.7">[3]</sup></a>

</p></div>

```sql
SELECT DISTINCT ville
FROM temps
ORDER BY ville;
```

<div class="pgContent"><p>
   </p><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.id-1.4.4.6.2.10" class="footnote"><p><a href="#id-1.4.4.6.2.10" class="para"><sup class="para">[2] </sup></a>
      Alors que <code class="literal">SELECT *</code> est utile pour des requêtes rapides,
      c'est généralement considéré comme un mauvais style dans un code en
      production, car l'ajout d'une colonne dans la table changerait les
      résultats.
     </p></div><div id="ftn.id-1.4.4.6.6.7" class="footnote"><p><a href="#id-1.4.4.6.6.7" class="para"><sup class="para">[3] </sup></a>
      Dans certains systèmes de bases de données, ceci incluant les anciennes
      versions de <span class="productname">PostgreSQL</span>, l'implémentation de
      <code class="literal">DISTINCT</code> ordonne automatiquement les lignes. Du coup,
      <code class="literal">ORDER BY</code> n'est pas nécessaire. Mais, ceci n'est pas
      requis par le standard SQL et <span class="productname">PostgreSQL</span> ne
      vous garantit pas actuellement que <code class="literal">DISTINCT</code> ordonne
      les lignes.
     </p></div></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="tutorial-populate.html" title="2.4. Remplir une table avec des lignes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 2.4. Remplir une table avec des lignes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/tutorial-select.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-join.html" title="2.6. Jointures entre les tables">2.6. Jointures entre les tables <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/tutorial-select.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/query.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
