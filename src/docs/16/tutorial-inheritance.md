---
title: "3.6. Héritage"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-advanced.html">Fonctionnalités avancées</a></span> » <span class="breadcrumb-node">Héritage</span><div class="supported-versions">Supported Versions: <a href="../18/tutorial-inheritance.html">18</a> / <a href="../17/tutorial-inheritance.html">17</a> / <strong>16</strong> / <a href="../15/tutorial-inheritance.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="tutorial-window.html" title="3.5. Fonctions de fenêtrage"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 3.5. Fonctions de fenêtrage</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-advanced.html" title="Chapitre 3. Fonctionnalités avancées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/tutorial-inheritance.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-conclusion.html" title="3.7. Conclusion">3.7. Conclusion <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 3\.6\. Héritage { id="TUTORIAL-INHERITANCE" }

<div class="pgContent"><a id="id-1.4.5.7.2" class="indexterm"></a><p>
   L'héritage est un concept issu des bases de données orientées objet. Il
   ouvre de nouvelles possibilités intéressantes en conception de bases de
   données.
  </p><p>
   Soit deux tables : une table <code class="classname">villes</code> et une
   table <code class="classname">capitales</code>. Les capitales étant également des
   villes, il est intéressant d'avoir la possibilité d'afficher implicitement
   les capitales lorsque les villes sont listées. Un utilisateur
   particulièrement brillant peut écrire ceci 

   </p></div>

```sql
CREATE TABLE capitales (
  nom        text,
  population real,
  elevation  int,    -- (en pieds)
  etat       char(2)
);

CREATE TABLE non_capitales (
  nom        text,
  population real,
  elevation   int     -- (en pieds)
);

CREATE VIEW villes AS
  SELECT nom, population, elevation FROM capitales
    UNION
  SELECT nom, population, elevation FROM non_capitales;
```

<div class="pgContent"><p>

    Cela fonctionne bien pour les requêtes, mais la mise à jour d'une même
    donnée sur plusieurs lignes devient vite un horrible casse-tête.
   </p><p>
    Une meilleure solution peut être :

</p></div>

```sql
CREATE TABLE villes (
  nom        text,
  population real,
  elevation  int     -- (en pieds)
);

CREATE TABLE capitales (
  etat      char(2) UNIQUE NOT NULL
) INHERITS (villes);
```

<div class="pgContent"><p>
   </p><p>
    Dans ce cas, une ligne de <code class="classname">capitales</code>
    <em class="firstterm">hérite</em> de toutes les colonnes
    (<code class="structfield">nom</code>, <code class="structfield">population</code> et
    <code class="structfield">elevation</code>) de son <em class="firstterm">parent</em>,
    <code class="classname">villes</code>. Le type de la colonne
    <code class="structfield">nom</code> est <code class="type">text</code>, un type natif de
    <span class="productname">PostgreSQL</span> pour les chaînes de caractères à
    longueur variable. La table <code class="classname">capitales</code> a une colonne
    supplémentaire, <code class="structfield">etat</code>, qui affiche l'abréviation
    de l'état. Sous <span class="productname">PostgreSQL</span>, une table peut
    hériter de zéro à plusieurs autres tables.
   </p><p>
    La requête qui suit fournit un exemple d'extraction des noms de toutes les
    villes, en incluant les capitales des états, situées à une elevation de plus
    de 500 pieds :

</p></div>

```sql
SELECT nom, elevation
  FROM villes
  WHERE elevation > 500;
```

<div class="pgContent"><p>

    ce qui renvoie :

</p><pre class="screen">   nom     | elevation
-----------+-----------
 Las Vegas |      2174
 Mariposa  |      1953
 Madison   |       845
(3 rows)</pre><p>
   </p><p>
    À l'inverse, la requête qui suit récupère toutes les villes qui ne sont pas
    des capitales et qui sont situées à une élévation d'au moins 500 pieds :

</p></div>

```sql
SELECT nom, elevation
    FROM ONLY villes
    WHERE elevation > 500;
```

<div class="pgContent"><p>

</p><pre class="screen">   nom     | elevation
-----------+-----------
 Las Vegas |      2174
 Mariposa  |      1953
(2 rows)</pre><p>
   </p><p>
    Ici, <code class="literal">ONLY</code> avant <code class="literal">villes</code> indique que la
    requête ne doit être exécutée que sur la table
    <code class="classname">villes</code>, et non pas sur les tables en dessous de
    <code class="classname">villes</code> dans la hiérarchie des héritages. La plupart
    des commandes déjà évoquées  --  <code class="command">SELECT</code>,
    <code class="command">UPDATE</code> et <code class="command">DELETE</code>  --  supportent
    cette notation (<code class="literal">ONLY</code>).
   </p><div class="note"><h3 class="title">Note</h3><p>
     Bien que l'héritage soit fréquemment utile, il n'a pas été intégré avec
     les contraintes d'unicité et les clés étrangères, ce qui limite son
     utilité. Voir la <a class="xref" href="ddl-inherit.html" title="5.10. L'héritage">Section 5.10</a> pour plus de détails.
    </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="tutorial-window.html" title="3.5. Fonctions de fenêtrage"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 3.5. Fonctions de fenêtrage</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-advanced.html" title="Chapitre 3. Fonctionnalités avancées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/tutorial-inheritance.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-conclusion.html" title="3.7. Conclusion">3.7. Conclusion <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/tutorial-inheritance.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/advanced.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
