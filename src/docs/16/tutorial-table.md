---
title: "2.3. Créer une nouvelle table"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-sql.html">Le langage <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Créer une nouvelle table</span><div class="supported-versions">Supported Versions: <a href="../18/tutorial-table.html">18</a> / <a href="../17/tutorial-table.html">17</a> / <strong>16</strong> / <a href="../15/tutorial-table.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="tutorial-concepts.html" title="2.2. Concepts"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 2.2. Concepts</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/tutorial-table.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-populate.html" title="2.4. Remplir une table avec des lignes">2.4. Remplir une table avec des lignes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 2\.3\. Créer une nouvelle table { id="TUTORIAL-TABLE" }

<div class="pgContent"><a id="id-1.4.4.4.2" class="indexterm"></a><p>
    Vous pouvez créer une nouvelle table en spécifiant le nom de la table,
    suivi du nom de toutes les colonnes et de leur type :

</p></div>

```sql
CREATE TABLE temps (
    ville           varchar(80),
    t_basse         int,           -- température basse
    t_haute         int,           -- température haute
    prcp            real,          -- précipitation
    date            date
);
```

<div class="pgContent"><p>

    Vous pouvez saisir cela dans <code class="command">psql</code> avec les sauts de
    lignes. <code class="command">psql</code> reconnaîtra que la commande n'est pas
    terminée jusqu'à arriver à un point-virgule.
   </p><p>
    Les espaces blancs (c'est-à-dire les espaces, les tabulations et les
    retours à la ligne) peuvent être librement utilisés dans les commandes SQL.
    Cela signifie que vous pouvez saisir la commande ci-dessus alignée
    différemment ou même sur une seule ligne. Deux tirets
    (<span class="quote">« <span class="quote"><code class="literal">--</code></span> »</span>) introduisent des commentaires. Ce
    qui les suit est ignoré jusqu'à la fin de la ligne. SQL est insensible à
    la casse pour les mots-clés et les identifiants, excepté quand les
    identifiants sont entre doubles guillemets pour préserver leur casse (non
    fait ci-dessus).
   </p><p>
    <code class="type">varchar(80)</code> spécifie un type de données pouvant contenir une
    chaîne de caractères arbitraires de 80 caractères au maximum.
    <code class="type">int</code> est le type entier normal. <code class="type">real</code> est un type
    pour les nombres décimaux en simple précision. <code class="type">date</code> devrait
    s'expliquer de lui-même (oui, la colonne de type <code class="type">date</code> est
    aussi nommée <code class="structfield">date</code> ; cela peut être commode
    ou porter à confusion, à vous de choisir).
   </p><p>
    <span class="productname">PostgreSQL</span> prend en charge les types
    <acronym class="acronym">SQL</acronym> standards <code class="type">int</code>, <code class="type">smallint</code>,
    <code class="type">real</code>, <code class="type">double precision</code>,
    <code class="type">char(<em class="replaceable"><code>N</code></em>)</code>,
    <code class="type">varchar(<em class="replaceable"><code>N</code></em>)</code>, <code class="type">date</code>,
    <code class="type">time</code>, <code class="type">timestamp</code> et <code class="type">interval</code>, ainsi
    que d'autres types d'utilité générale et un riche ensemble de types
    géométriques. <span class="productname">PostgreSQL</span> peut être personnalisé
    avec un nombre arbitraire de types de données définis par l'utilisateur. En
    conséquence, les noms des types ne sont pas des mots-clés dans la syntaxe
    sauf lorsqu'il est requis de supporter des cas particuliers dans la norme
    <acronym class="acronym">SQL</acronym>.
   </p><p>
    Le second exemple stockera des villes et leur emplacement géographique
    associé :
</p></div>

```sql
CREATE TABLE villes (
    nom            varchar(80),
    emplacement    point
);
```

<div class="pgContent"><p>
    Le type <code class="type">point</code> est un exemple d'un type de données spécifique à
    <span class="productname">PostgreSQL</span>.
   </p><p>
    <a id="id-1.4.4.4.8.1" class="indexterm"></a>

    Pour finir, vous devez savoir que si vous n'avez plus besoin d'une table ou
    que vous voulez la recréer différemment, vous pouvez la supprimer en
    utilisant la commande suivante :
</p><pre class="synopsis">DROP TABLE <em class="replaceable"><code>nom_table</code></em>;</pre><p>
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="tutorial-concepts.html" title="2.2. Concepts"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 2.2. Concepts</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/tutorial-table.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-populate.html" title="2.4. Remplir une table avec des lignes">2.4. Remplir une table avec des lignes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/tutorial-table.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/query.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
