---
title: "2.6. Jointures entre les tables"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-sql.html">Le langage <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Jointures entre les tables</span><div class="supported-versions">Supported Versions: <a href="../18/tutorial-join.html">18</a> / <a href="../17/tutorial-join.html">17</a> / <strong>16</strong> / <a href="../15/tutorial-join.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="tutorial-select.html" title="2.5. Interroger une table"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 2.5. Interroger une table</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/tutorial-join.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-agg.html" title="2.7. Fonctions d&#x27;agrégat">2.7. Fonctions d&#x27;agrégat <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 2\.6\. Jointures entre les tables { id="TUTORIAL-JOIN" }

<div class="pgContent"><a id="id-1.4.4.7.2" class="indexterm"></a><p>
    Jusqu'ici, nos requêtes avaient seulement consulté une table à la fois.
    Les requêtes peuvent accéder à plusieurs tables en même temps ou accéder
    à la même table de façon à ce que plusieurs lignes de la table soient
    traitées en même temps. Les requêtes qui accèdent à plusieurs tables
    (ou plusieurs fois la même table) sont appelées des requêtes de
    <em class="firstterm">jointure</em>. Elles combinent les lignes d'une table
    avec les lignes d'une deuxième table, avec une expression indiquant
    comment réaliser la jointure entre ces lignes. Par exemple, pour renvoyer
    toutes les lignes de la table temps avec l'emplacement de la ville
    associée, la base de données doit comparer la colonne
    <code class="structfield">ville</code> de chaque ligne de la table
    <code class="structname">temps</code> avec la colonne
    <code class="structfield">nom</code> de toutes les lignes de la table
    <code class="structname">villes</code> et que vous choisissiez les paires de
    lignes où ces valeurs correspondent.<a href="#ftn.id-1.4.4.7.3.6" class="footnote"><sup class="footnote" id="id-1.4.4.7.3.6">[4]</sup></a>
    Ceci sera accompli avec la requête suivante :

</p></div>

```sql
SELECT * FROM temps JOIN villes ON ville = nom;
```

<div class="pgContent"><p>

</p><pre class="screen">     ville     | t_basse | t_haute | prcp |    date    |     nom       | emplacement
---------------+---------+---------+------+------------+---------------+-------------
 San Francisco |      46 |      50 | 0.25 | 1994-11-27 | San Francisco | (-194,53)
 San Francisco |      43 |      57 |    0 | 1994-11-29 | San Francisco | (-194,53)
(2 rows)
   </pre><p>

  </p><p>
   Deux remarques à propos du résultat :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Il n'y a pas de lignes pour la ville de Hayward dans le résultat. C'est
      parce qu'il n'y a aucune entrée correspondante dans la table
      <code class="structname">villes</code> pour Hayward, donc la jointure ignore
      les lignes n'ayant pas de correspondance avec la table
      <code class="structname">temps</code>. Nous verrons rapidement comment cela
      peut être résolu.
     </p></li><li class="listitem"><p>
      Il y a deux colonnes contenant le nom des villes. C'est correct, car les
      listes des colonnes des tables <code class="structname">temps</code> et
      <code class="structname">villes</code> sont concaténées. En pratique, ceci est
      indésirable, vous voudrez probablement lister les colonnes explicitement
      plutôt que d'utiliser <code class="literal">*</code> :
      </p><pre class="programlisting">SELECT ville, t_basse, t_haute, prcp, date, emplacement
    FROM temps JOIN villes ON ville = nom;</pre><p>
      </p></li></ul></div><p>
   </p><p>
    Puisque toutes les colonnes ont un nom différent, l'analyseur a
    automatiquement trouvé à quelle table elles appartiennent. Si des noms de
    colonnes sont communs entre les deux tables, vous aurez besoin de
    <em class="firstterm">qualifier</em> les noms des colonnes pour préciser celles
    dont vous parlez. Par exemple :

</p></div>

```sql
SELECT temps.ville, temps.t_basse, temps.t_haute,
       temps.prcp, temps.date, villes.emplacement
    FROM temps JOIN villes ON villes.nom = temps.ville;
```

<div class="pgContent"><p>

    La qualification des noms de colonnes dans une requête de jointure est
    fréquemment considérée comme une bonne pratique. Cela évite l'échec de la
    requête si un nom de colonne dupliqué est ajouté plus tard dans une des
    tables.
   </p><p>
    Les requêtes de jointure vues jusqu'ici peuvent aussi être écrites sous
    cette forme :

</p></div>

```sql
SELECT *
    FROM temps, villes WHERE ville = nom;
```

<div class="pgContent"><p>

    Cette syntaxe date d'avant la syntaxe
    <code class="literal">JOIN</code>/<code class="literal">ON</code>, qui a été introduite dans
    SQL-92. Les tables sont simplement listées dans la clause
    <code class="literal">FROM</code>, et l'expression de comparaison est ajoutée dans
    la clause <code class="literal">WHERE</code>. Les résultats de l'ancienne syntaxe
    implicite et de la nouvelle syntaxe explicite
    <code class="literal">JOIN</code>/<code class="literal">ON</code> sont identiques. Cependant,
    pour celui qui lit la requête, la syntaxe explicite est plus facile à
    comprendre : la condition de jointure est introduite par son propre
    mot clé alors qu'auparavant, la condition était mélangée dans la clause
    <code class="literal">WHERE</code> avec les autres conditions.
   </p><a id="id-1.4.4.7.7" class="indexterm"></a><p>
    Maintenant, nous allons essayer de comprendre comment nous pouvons avoir
    les entrées de Hayward. Nous voulons que la requête parcoure la table
    <code class="structname">temps</code> et que, pour chaque ligne, elle trouve la
    (ou les) ligne(s) de <code class="structname">villes</code> correspondante(s). Si
    aucune ligne correspondante n'est trouvée, nous voulons que les valeurs des
    colonnes de la table <code class="structname">villes</code> soient remplacées par
    des <span class="quote">« <span class="quote">valeurs vides</span> »</span>. Ce genre de requêtes est appelé
    <em class="firstterm">jointure externe</em> (outer join). (Les jointures que
    nous avons vues jusqu'ici sont des <em class="firstterm">jointures internes</em>
     --  inner joins).
    La commande ressemble à cela :

</p></div>

```sql
SELECT *
    FROM temps LEFT OUTER JOIN villes ON temps.ville = villes.nom;
```

<div class="pgContent"><p>

</p><pre class="screen">
     ville     | t_basse | t_haute | prcp |    date    |     nom       | emplacement
---------------+---------+---------+------+------------+---------------+-------------
 Hayward       |      37 |      54 |      | 1994-11-29 |               |
 San Francisco |      46 |      50 | 0.25 | 1994-11-27 | San Francisco | (-194,53)
 San Francisco |      43 |      57 |    0 | 1994-11-29 | San Francisco | (-194,53)
(3 rows)</pre><p>

    Cette requête est appelée une <em class="firstterm">jointure externe à
    gauche</em> (left outer join) parce que la table mentionnée à la
    gauche de l'opérateur de jointure aura au moins une fois ses lignes dans
    le résultat, tandis que la table sur la droite aura seulement les lignes qui
    correspondent à des lignes de la table de gauche. Lors de l'affichage d'une
    ligne de la table de gauche pour laquelle il n'y a pas de correspondance
    dans la table de droite, des valeurs vides (appelées NULL) sont utilisées
    pour les colonnes de la table de droite.
   </p><p><strong>Exercice : </strong>
     Il existe aussi des jointures externes à droite et des jointures externes
     complètes. Essayez de trouver ce qu'elles font.
    </p><a id="id-1.4.4.7.10" class="indexterm"></a><a id="id-1.4.4.7.11" class="indexterm"></a><p>
    Nous pouvons également joindre une table avec elle-même. Ceci est appelé
    une <em class="firstterm">jointure réflexive</em>. Comme exemple, supposons
    que nous voulions trouver toutes les entrées de temps qui sont dans un
    intervalle de températures d'autres entrées de temps. Nous avons donc besoin
    de comparer les colonnes <code class="structfield">t_basse</code> et
    <code class="structfield">t_haute</code> de chaque ligne de
    <code class="structname">temps</code> aux colonnes
    <code class="structfield">t_basse</code> et
    <code class="structfield">t_haute</code> de toutes les autres lignes de
    <code class="structname">temps</code>. Nous pouvons faire cela avec la requête
    suivante :

</p></div>

```sql
SELECT T1.ville, T1.t_basse AS bas, T1.t_haute AS haut,
    T2.ville, T2.t_basse AS bas, T2.t_haute AS haus
    FROM temps T1 JOIN temps T2
    ON T1.t_basse < T2.t_basse AND T1.t_haute > T2.t_haute;
```

<div class="pgContent"><p>

</p><pre class="screen">
     ville      | bas | haut |     ville     | bas | haut
----------------+-----+------+---------------+-----+------
  San Francisco |  43 |   57 | San Francisco |  46 |   50
  Hayward       |  37 |   54 | San Francisco |  46 |   50
(2 rows)</pre><p>

    Dans cet exemple, nous avons renommé la table temps en <code class="literal">T1</code>
    et en <code class="literal">T2</code> pour être capables de distinguer respectivement
    le côté gauche et le côté droit de la jointure. Vous pouvez aussi utiliser
    ce genre d'alias dans d'autres requêtes pour économiser de la frappe,
    c'est-à-dire :
</p></div>

```sql
SELECT *
    FROM temps t JOIN villes v ON t.ville = v.nom;
```

<div class="pgContent"><p>
    Vous rencontrerez ce genre d'abréviation assez fréquemment.
   </p><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.id-1.4.4.7.3.6" class="footnote"><p><a href="#id-1.4.4.7.3.6" class="para"><sup class="para">[4] </sup></a>
      Ceci est uniquement un modèle conceptuel. La jointure est habituellement
      exécutée d'une manière plus efficace que la comparaison de chaque paire
      de lignes, mais c'est invisible pour l'utilisateur.
     </p></div></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="tutorial-select.html" title="2.5. Interroger une table"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 2.5. Interroger une table</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/tutorial-join.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-agg.html" title="2.7. Fonctions d&#x27;agrégat">2.7. Fonctions d&#x27;agrégat <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/tutorial-join.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/query.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
