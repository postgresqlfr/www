---
title: "39.2. Vues et système de règles"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="rules.html">Système de règles</a></span> » <span class="breadcrumb-node">Vues et système de règles</span><div class="supported-versions">Supported Versions: <a href="../18/rules-views.html">18</a> / <strong>17</strong> / <a href="../16/rules-views.html">16</a> / <a href="../15/rules-views.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="querytree.html" title="39.1. Arbre de requêtes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 39.1. Arbre de requêtes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="rules.html" title="Chapitre 39. Système de règles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/rules-views.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="rules-materializedviews.html" title="39.3. Vues matérialisées">39.3. Vues matérialisées <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 39\.2\. Vues et système de règles { id="RULES-VIEWS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="rules-views.html#RULES-SELECT">39.2.1. Fonctionnement des règles <code class="command">select</code></a></span></dt><dt><span class="sect2"><a href="rules-views.html#RULES-VIEWS-NON-SELECT">39.2.2. Règles de vue dans des instructions autres que <code class="command">select</code></a></span></dt><dt><span class="sect2"><a href="rules-views.html#RULES-VIEWS-POWER">39.2.3. Puissance des vues dans <span class="productname">PostgreSQL</span></a></span></dt><dt><span class="sect2"><a href="rules-views.html#RULES-VIEWS-UPDATE">39.2.4. Mise à jour d'une vue</a></span></dt></dl></div><a id="id-1.8.6.7.2" class="indexterm"></a><a id="id-1.8.6.7.3" class="indexterm"></a><p>
   Avec <span class="productname">PostgreSQL</span>, les vues sont implémentées en
   utilisant le système de règles. Une vue est de manière basique une table
   vide (sans données stockées) avec une règle <code class="literal">ON SELECT DO
   INSTEAD</code>. Par convention, cette règle est nommée
   <code class="literal">_RETURN</code>.
   Donc une vue comme

   </p></div>

```sql
CREATE VIEW ma_vue AS SELECT * FROM ma_table;
   
```

<div class="pgContent"><p>

   est pratiquement identique à

   </p></div>

```sql
CREATE TABLE ma_vue (liste de colonnes identique à celle de ma_table);
CREATE RULE "_RETURN" AS ON SELECT TO ma_vue DO INSTEAD
    SELECT * FROM ma_table;
   
```

<div class="pgContent"><p>

   sauf que vous ne pouvez pas l'écrire ainsi car les tables ne sont pas
   autorisées à avoir des règles <code class="literal">ON SELECT</code>.
  </p><p>
   Une vue peut aussi avoir d'autres types de règles <code class="literal">DO
   INSTEAD</code>, autorisant l'exécution de commandes
   <code class="command">INSERT</code>, <code class="command">UPDATE</code> ou
   <code class="command">DELETE</code> sur la vue malgré qu'elle ne stocke
   pas de données. Ceci est discuté plus bas, dans
   <a class="xref" href="rules-views.html#RULES-VIEWS-UPDATE" title="39.2.4. Mise à jour d'une vue">Section 39.2.4</a>.
  </p></div>

### 39\.2\.1\. Fonctionnement des règles <code class="command">select</code> { id="RULES-SELECT" }

<div class="pgContent"><a id="id-1.8.6.7.6.2" class="indexterm"></a><p>
    Les règles <code class="literal">on select</code> sont appliquées à toutes les requêtes comme
    la dernière étape, même si la commande donnée est un
    <code class="command">insert</code>, <code class="command">update</code> ou
    <code class="command">delete</code>. Et ils ont une sémantique différente à partir
    des règles sur les autres types de commandes dans le fait qu'elles modifient
    l'arbre de requêtes en place au lieu d'en créer un nouveau. Donc, les règles
    <code class="command">select</code> sont décrites avant.
   </p><p>
    Actuellement, il n'existe qu'une action dans une règle <code class="literal">on
     SELECT</code> et elle doit être une action <code class="command">select</code>
    inconditionnelle qui est <code class="literal">instead</code>. Cette restriction était
    requise pour rendre les règles assez sûres pour les ouvrir aux utilisateurs
    ordinaires et cela restreint les règles <code class="literal">on select</code> à agir comme
    des vues.
   </p><p>
    Pour ce chapitre, les exemples sont deux vues jointes réalisant quelques
    calculs et quelques vues supplémentaires les utilisant à leur tour. Une
    des deux premières vues est personnalisée plus tard en ajoutant des règles
    pour des opérations <code class="command">insert</code>, <code class="command">update</code> et
    <code class="command">delete</code> de façon à ce que le résultat final sera une vue
    qui se comporte comme une vraie table avec quelques fonctionnalités
    magiques. Il n'existe pas un tel exemple pour commencer et ceci rend les
    choses plus difficiles à obtenir. Mais il est mieux d'avoir un exemple
    couvrant tous les points discutés étape par étape plutôt que plusieurs
    exemples, rendant la compréhension plus difficile.
   </p><p>
    Les tables réelles dont nous avons besoin dans les deux
    premières descriptions du système de règles sont les suivantes :

    </p></div>

```sql
CREATE TABLE donnees_chaussure (
    nom_chaussure         text,     -- clé primaire
    dispo_chaussure       integer,  -- nombre de pairs disponibles
    couleur_chaussure     text,     -- couleur de lacet préférée
    long_min_chaussure    real,     -- longueur minimum du lacet
    long_max_chaussure    real,     -- longueur maximum du lacet
    unite_long_chaussure  text      -- unité de longueur
);

CREATE TABLE donnees_lacet (
    nom_lacet             text,     -- clé primaire
    dispo_lacet           integer,  -- nombre de pairs disponibles
    couleur_lacet         text,     -- couleur du lacet
    longueur_lacet        real,     -- longueur du lacet
    unite_lacet           text      -- unité de longueur
);

CREATE TABLE unite (
    nom_unite             text,     -- clé primaire
    facteur_unite         real      -- facteur pour le transformer en cm
);
    
```

<div class="pgContent"><p>

    Comme vous pouvez le constater, elles représentent les données d'un magasin
    de chaussures.
   </p><p>
    Les vues sont créées avec :

    </p></div>

```sql
CREATE VIEW chaussure AS
    SELECT sh.nom_chaussure,
           sh.dispo_chaussure,
           sh.couleur_chaussure,
           sh.long_min_chaussure,
           sh.long_min_chaussure * un.facteur_unite AS long_min_chaussure_cm,
           sh.long_max_chaussure,
           sh.long_max_chaussure * un.facteur_unite AS long_max_chaussure_cm,
           sh.unite_long_chaussure
      FROM donnees_chaussure sh, unite un
     WHERE sh.unite_long_chaussure = un.nom_unite;

CREATE VIEW lacet AS
    SELECT s.nom_lacet,
           s.dispo_lacet,
           s.couleur_lacet,
           s.longueur_lacet,
           s.unite_lacet,
           s.longueur_lacet * u.facteur_unite AS longueur_lacet_cm
      FROM donnees_lacet s, unite u
     WHERE s.unite_lacet = u.nom_unite;

CREATE VIEW chaussure_prete AS
    SELECT rsh.nom_chaussure,
           rsh.dispo_chaussure,
           rsl.nom_lacet,
           rsl.dispo_lacet,
           least(rsh.dispo, rsl.dispo_lacet) AS total_avail
      FROM chaussure rsh, lacet rsl
     WHERE rsl.couleur_lacet = rsh.couleur
       AND rsl.longueur_lacet_cm >= rsh.long_min_chaussure_cm
       AND rsl.longueur_lacet_cm <= rsh.long_max_chaussure_cm;
    
```

<div class="pgContent"><p>

    La commande <code class="command">create view</code> pour la vue
    <code class="literal">lacet</code> (qui est la plus simple que nous avons) écrira
    une relation <code class="literal">lacet</code> et une entrée dans
    <code class="structname">pg_rewrite</code> indiquant la présence d'une règle de
    réécriture devant être appliquée à chaque fois que la relation
    <code class="literal">lacet</code> est référencée dans une table de la requête.
    La règle n'a aucune qualification de règle (discuté plus tard, avec les
    règles autres que <code class="command">select</code> car les règles <code class="command">select</code> ne
    le sont pas encore) et qu'il s'agit de <code class="literal">instead</code>. Notez que les
    qualifications de règles ne sont pas identiques aux qualifications de
    requêtes. L'action de notre règle a une qualification de requête. L'action
    de la règle a un arbre de requête qui est une copie de l'instruction
    <code class="command">select</code> dans la commande de création de la vue.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Les deux entrées supplémentaires de la table d'échelles pour <code class="literal">new</code>
     et <code class="literal">old</code> que vous pouvez voir
     dans l'entrée de <code class="structname">pg_rewrite</code> ne sont d'aucun intérêt
     pour les règles <code class="command">select</code>.
    </p></div><p>
    Maintenant, nous remplissons <code class="literal">unit</code>,
    <code class="literal">donnees_chaussure</code> et <code class="literal">donnees_lacet</code>,
    puis nous lançons une requête simple sur une vue :

    </p></div>

```sql
INSERT INTO unite VALUES ('cm', 1.0);
INSERT INTO unite VALUES ('m', 100.0);
INSERT INTO unite VALUES ('inch', 2.54);

INSERT INTO donnees_chaussure VALUES ('sh1', 2, 'black', 70.0, 90.0, 'cm');
INSERT INTO donnees_chaussure VALUES ('sh2', 0, 'black', 30.0, 40.0, 'inch');
INSERT INTO donnees_chaussure VALUES ('sh3', 4, 'brown', 50.0, 65.0, 'cm');
INSERT INTO donnees_chaussure VALUES ('sh4', 3, 'brown', 40.0, 50.0, 'inch');

INSERT INTO donnees_lacet VALUES ('sl1', 5, 'black', 80.0, 'cm');
INSERT INTO donnees_lacet VALUES ('sl2', 6, 'black', 100.0, 'cm');
INSERT INTO donnees_lacet VALUES ('sl3', 0, 'black', 35.0 , 'inch');
INSERT INTO donnees_lacet VALUES ('sl4', 8, 'black', 40.0 , 'inch');
INSERT INTO donnees_lacet VALUES ('sl5', 4, 'brown', 1.0 , 'm');
INSERT INTO donnees_lacet VALUES ('sl6', 0, 'brown', 0.9 , 'm');
INSERT INTO donnees_lacet VALUES ('sl7', 7, 'brown', 60 , 'cm');
INSERT INTO donnees_lacet VALUES ('sl8', 1, 'brown', 40 , 'inch');

SELECT * FROM lacet;

 nom_lacet   | dispo_lacet | couleur_lacet | longueur_lacet | unite_lacet | longueur_lacet_cm
-------------+-------------+---------------+----------------+-------------+------------------
 sl1         |           5 | black         |             80 | cm          |               80
 sl2         |           6 | black         |            100 | cm          |              100
 sl7         |           7 | brown         |             60 | cm          |               60
 sl3         |           0 | black         |             35 | inch        |             88.9
 sl4         |           8 | black         |             40 | inch        |            101.6
 sl8         |           1 | brown         |             40 | inch        |            101.6
 sl5         |           4 | brown         |              1 | m           |              100
 sl6         |           0 | brown         |            0.9 | m           |               90
(8 rows)
    
```

<div class="pgContent"><p>
   </p><p>
    C'est la requête <code class="command">select</code> la plus simple que vous pouvez
    lancer sur nos vues, donc nous prenons cette opportunité d'expliquer les
    bases des règles de vues. <code class="literal">select * from lacet</code> a été
    interprété par l'analyseur et a produit l'arbre de requête :

    </p></div>

```sql
SELECT lacet.nom_lacet, lacet.dispo_lacet,
       lacet.couleur_lacet, lacet.longueur_lacet,
       lacet.unite_lacet, lacet.longueur_lacet_cm
  FROM lacet lacet;
    
```

<div class="pgContent"><p>

    et ceci est transmis au système de règles. Ce système traverse la table
    d'échelle et vérifie s'il existe des règles pour chaque relation. Lors du
    traitement d'une entrée de la table d'échelles pour
    <code class="literal">lacet</code> (la seule jusqu'à maintenant), il trouve la
    règle <code class="literal">_return</code> avec l'arbre de requête :

    </p></div>

```sql
SELECT s.nom_lacet, s.dispo_lacet,
       s.couleur_lacet, s.longueur_lacet, s.unite_lacet,
       s.longueur_lacet * u.facteur_unite AS longueur_lacet_cm
  FROM lacet old, lacet new,
       donnees_lacet s, unit u
 WHERE s.unite_lacet = u.nom_unite;
    
```

<div class="pgContent"><p>
   </p><p>
    Pour étendre la vue, la réécriture crée simplement une entrée de la table
    d'échelle de sous-requête contenant l'arbre de requête de l'action de la règle
    et substitue cette entrée avec l'original référencé dans la vue. L'arbre
    d'échelle résultant de la réécriture est pratiquement identique à celui que
    vous avez saisi :

    </p></div>

```sql
SELECT lacet.nom_lacet, lacet.dispo_lacet,
       lacet.couleur_lacet, lacet.longueur_lacet,
       lacet.unite_lacet, lacet.longueur_lacet_cm
  FROM (SELECT s.nom_lacet,
               s.dispo_lacet,
               s.couleur_lacet,
               s.longueur_lacet,
               s.unite_lacet,
               s.longueur_lacet * u.facteur_unite AS longueur_lacet_cm
          FROM donnees_lacet s, unit u
         WHERE s.unite_lacet = u.nom_unite) lacet;
    
```

<div class="pgContent"><p>

    Néanmoins, il y a une différence : la table d'échelles de la
    sous-requête a deux entrées supplémentaires, <code class="literal">lacet old</code> et
    <code class="literal">lacet new</code>. Ces entrées ne participent pas directement dans
    la requête car elles ne sont pas référencées par l'arbre de jointure de la
    sous-requête ou par la liste cible. La réécriture les utilise pour
    enregistrer l'information de vérification des droits d'accès qui étaient
    présents à l'origine dans l'entrée de table d'échelles référencée par la
    vue. De cette façon, l'exécution vérifiera toujours que l'utilisateur a les
    bons droits pour accéder à la vue même s'il n'y a pas d'utilisation directe
    de la vue dans la requête réécrite.
   </p><p>
    C'était la première règle appliquée. Le système de règles continuera de
    vérifier les entrées restantes de la table d'échelles dans la requête
    principale (dans cet exemple, il n'en existe pas plus), et il vérifiera
    récursivement les entrées de la table d'échelles dans la sous-requête ajoutée
    pour voir si une d'elle référence les vues. (Mais il n'étendra ni
    <code class="literal">old</code> ni <code class="literal">new</code>  --  sinon nous aurions une récursion
    infinie !) Dans cet exemple, il n'existe pas de règles de réécriture
    pour <code class="literal">donnees_lacet</code> ou <code class="literal">unit</code>, donc la réécriture est
    terminée et ce qui est ci-dessus est le résultat final donné au
    planificateur.
   </p><p>
    Maintenant, nous voulons écrire une requête qui trouve les chaussures
    en magasin dont nous avons les lacets correspondants
    (couleur et longueur) et pour lesquels le nombre total de pairs
    correspondants exactement est supérieur ou égal à deux.

    </p></div>

```sql
SELECT * FROM chaussure_prete WHERE total_avail >= 2;

 nom_chaussure | dispo | nom_lacet | dispo_lacet | total_avail
---------------+-------+-----------+-------------+-------------
 sh1           |     2 | sl1       |           5 |           2
 sh3           |     4 | sl7       |           7 |           4
(2 rows)
    
```

<div class="pgContent"><p>
   </p><p>
    Cette fois, la sortie de l'analyseur est l'arbre de requête :

    </p></div>

```sql
SELECT chaussure_prete.nom_chaussure, chaussure_prete.dispo,
       chaussure_prete.nom_lacet, chaussure_prete.dispo_lacet,
       chaussure_prete.total_avail
  FROM chaussure_prete chaussure_prete
 WHERE chaussure_prete.total_avail >= 2;
    
```

<div class="pgContent"><p>

    La première règle appliquée sera celle de la vue
    <code class="literal">chaussure_prete</code> et cela résultera en cet arbre de
    requête :

    </p></div>

```sql
SELECT chaussure_prete.nom_chaussure, chaussure_prete.dispo,
       chaussure_prete.nom_lacet, chaussure_prete.dispo_lacet,
       chaussure_prete.total_avail
  FROM (SELECT rsh.nom_chaussure,
               rsh.dispo,
               rsl.nom_lacet,
               rsl.dispo_lacet,
               least(rsh.dispo, rsl.dispo_lacet) AS total_avail
          FROM chaussure rsh, lacet rsl
         WHERE rsl.couleur_lacet = rsh.couleur
          AND rsl.longueur_lacet_cm >= rsh.long_min_chaussure_cm
          AND rsl.longueur_lacet_cm <= rsh.long_max_chaussure_cm) chaussure_prete
 WHERE chaussure_prete.total_avail >= 2;
    
```

<div class="pgContent"><p>

    De façon similaire, les règles pour <code class="literal">chaussure</code> et
    <code class="literal">lacet</code> sont substituées dans la table d'échelles de
    la sous-requête, amenant à l'arbre de requête final à trois niveaux :

    </p></div>

```sql
SELECT chaussure_prete.nom_chaussure, chaussure_prete.dispo,
       chaussure_prete.nom_lacet, chaussure_prete.dispo_lacet,
       chaussure_prete.total_avail
  FROM (SELECT rsh.nom_chaussure,
               rsh.dispo,
               rsl.nom_lacet,
               rsl.dispo_lacet,
               least(rsh.dispo, rsl.dispo_lacet) AS total_avail
          FROM (SELECT sh.nom_chaussure,
                       sh.dispo,
                       sh.couleur,
                       sh.long_min_chaussure,
                       sh.long_min_chaussure * un.facteur_unite AS long_min_chaussure_cm,
                       sh.long_max_chaussure,
                       sh.long_max_chaussure * un.facteur_unite AS long_max_chaussure_cm,
                       sh.unite_long_chaussure
                  FROM donnees_chaussure sh, unit un
                 WHERE sh.unite_long_chaussure = un.nom_unite) rsh,
               (SELECT s.nom_lacet,
                       s.dispo_lacet,
                       s.couleur_lacet,
                       s.longueur_lacet,
                       s.unite_lacet,
                       s.longueur_lacet * u.facteur_unite AS longueur_lacet_cm
                  FROM donnees_lacet s, unit u
                 WHERE s.unite_lacet = u.nom_unite) rsl
         WHERE rsl.couleur_lacet = rsh.couleur
           AND rsl.longueur_lacet_cm >= rsh.long_min_chaussure_cm
           AND rsl.longueur_lacet_cm <= rsh.long_max_chaussure_cm) chaussure_prete
 WHERE chaussure_prete.total_avail >= 2;
    
```

<div class="pgContent"><p>
   </p><p>
    Ceci pourrait sembler inefficace mais le planificateur rassemblera ceci en
    un arbre de requête à un seul niveau en <span class="quote">« <span class="quote">remontant</span> »</span> les
    sous-requêtes, puis il planifiera les jointures comme si nous les avions
    écrites manuellement. Donc remonter l'arbre de requête est une
    optimisation dont le système de réécriture n'a pas à se soucier lui-même.
   </p></div>

### 39\.2\.2\. Règles de vue dans des instructions autres que <code class="command">select</code> { id="RULES-VIEWS-NON-SELECT" }

<div class="pgContent"><p>
    Deux détails de l'arbre de requête n'ont pas été abordés dans la
    description des règles de vue ci-dessus. Ce sont le type de commande et la
    relation résultante. En fait, le type de commande n'est pas nécessaire
    pour les règles de la vue mais la relation résultante pourrait affecter
    la façon dont la requête sera réécrite car une attention particulière doit
    être prise si la relation résultante est une vue.
   </p><p>
    Il existe seulement quelques différences entre un arbre de requête pour un
    <code class="command">select</code> et un pour une autre commande. de façon évidente,
    ils ont un type de commande différent et pour une commande autre qu'
    un <code class="command">select</code>, la relation résultante pointe vers l'entrée de
    table d'échelles où le résultat devrait arriver. Tout le reste est absolument
    identique. Donc, avec deux tables <code class="literal">t1</code> et <code class="literal">t2</code> avec les
    colonnes <code class="literal">a</code> et <code class="literal">b</code>, les arbres de requêtes pour les
    deux commandes :

    </p></div>

```sql
SELECT t2.b FROM t1, t2 WHERE t1.a = t2.a;

UPDATE t1 SET b = t2.b FROM t2 WHERE t1.a = t2.a;
    
```

<div class="pgContent"><p>

    sont pratiquement identiques. En particulier :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Les tables d'échelle contiennent des entrées pour les tables
       <code class="literal">t1</code> et <code class="literal">t2</code>.
      </p></li><li class="listitem"><p>
       Les listes cibles contiennent une variable pointant vers la colonne
       <code class="literal">b</code> de l'entrée de la table d'échelles pour la table
       <code class="literal">t2</code>.
      </p></li><li class="listitem"><p>
       Les expressions de qualification comparent les colonnes
       <code class="literal">a</code> des deux entrées de table d'échelles pour une égalité.
      </p></li><li class="listitem"><p>
       Les arbres de jointure affichent une jointure simple entre
       <code class="literal">t1</code> et <code class="literal">t2</code>.
      </p></li></ul></div><p>
   </p><p>
    La conséquence est que les deux arbres de requête résultent en des plans
    d'exécution similaires : ce sont tous les deux des jointures sur les
    deux tables. Pour l'<code class="command">update</code>, les colonnes manquantes
    de <code class="literal">t1</code> sont ajoutées à la liste cible par le planificateur et
    l'arbre de requête final sera lu de cette façon :

    </p></div>

```sql
UPDATE t1 SET a = t1.a, b = t2.b FROM t2 WHERE t1.a = t2.a;
    
```

<div class="pgContent"><p>

    et, du coup, l'exécuteur lancé sur la jointure produira exactement le même
    résultat qu'un :

    </p></div>

```sql
SELECT t1.a, t2.b FROM t1, t2 WHERE t1.a = t2.a;
    
```

<div class="pgContent"><p>

    Mais il existe un petit problème dans <code class="command">UPDATE</code> : la
    partie du plan d'exécution qui fait la jointure ne prête pas attention à
    l'intérêt des résultats de la jointure. Il produit un ensemble de lignes.
    Le fait qu'il y a une commande <code class="command">SELECT</code> et une commande
    <code class="command">UPDATE</code> est géré plus haut dans l'exécuteur où cette
    partie sait qu'il s'agit d'une commande <code class="command">UPDATE</code>, et elle
    sait que ce résultat va aller dans la table <code class="literal">t1</code>. Mais
    lesquels de ces lignes vont être remplacées par la nouvelle ligne ?
   </p><p>
    Pour résoudre ce problème, une autre entrée est ajoutée dans la liste
    cible de l'<code class="command">update</code> (et aussi dans les instructions
    <code class="command">delete</code>) : l'identifiant actuel du tuple
    (<acronym class="acronym">ctid</acronym>, acronyme de <span class="foreignphrase"><em class="foreignphrase">current tuple
     ID</em></span>).<a id="id-1.8.6.7.7.5.5" class="indexterm"></a> cette colonne système
    contient le numéro de bloc du fichier et la position dans le bloc pour
    cette ligne. Connaissant la table, le <acronym class="acronym">ctid</acronym> peut être utilisé
    pour récupérer la ligne originale de <code class="literal">t1</code> à mettre à jour. Après
    avoir ajouté le <acronym class="acronym">ctid</acronym> dans la liste cible, la requête ressemble à
    ceci :

    </p></div>

```sql
SELECT t1.a, t2.b, t1.ctid FROM t1, t2 WHERE t1.a = t2.a;
    
```

<div class="pgContent"><p>

    Maintenant, un autre détail de <span class="productname">PostgreSQL</span> entre
    en jeu. Les anciennes lignes de la table ne sont pas surchargées et cela
    explique pourquoi <code class="command">rollback</code> est rapide. Avec un
    <code class="command">update</code>, la nouvelle ligne résultat est insérée dans la
    table (après avoir enlevé le <acronym class="acronym">ctid</acronym>) et, dans le nouvel en-tête de
    ligne de l'ancienne ligne, vers où pointe le <acronym class="acronym">ctid</acronym>, les entrées
    <code class="literal">cmax</code> et <code class="literal">xmax</code> sont configurées par le compteur de
    commande actuel et par l'identifiant de transaction actuel. Du coup,
    l'ancienne ligne est cachée et, après validation de la transaction, le
    nettoyeur (vacuum) peut éventuellement la supprimer.
   </p><p>
    Connaissant tout ceci, nous pouvons simplement appliquer les règles de vues
    de la même façon que toute autre commande. Il n'y a pas de différence.
   </p></div>

### 39\.2\.3\. Puissance des vues dans <span class="productname">PostgreSQL</span> { id="RULES-VIEWS-POWER" }

<div class="pgContent"><p>
    L'exemple ci-dessus démontre l'incorporation des définitions de
    vues par le système de règles dans l'arbre de requête original. Dans le
    deuxième exemple, un simple <code class="command">select</code> d'une vue a créé un
    arbre de requête final qui est une jointure de quatre tables
    (<code class="literal">unit</code> a été utilisé deux fois avec des noms différents).
   </p><p>
    Le bénéfice de l'implémentation des vues avec le système de règles est que
    le planificateur a toute l'information sur les tables à parcourir et sur
    les relations entre ces tables et les qualifications restrictives à partir
    des vues et les qualifications à partir de la requête originale dans un
    seul arbre de requête. Et c'est toujours la situation quand la requête
    originale est déjà une jointure sur des vues. Le planificateur doit décider
    du meilleur chemin pour exécuter la requête et plus le planificateur a
    d'informations, meilleure sera la décision. Le système de règles implémenté
    dans <span class="productname">PostgreSQL</span> s'en assure, c'est toute
    l'information disponible sur la requête à ce moment.
   </p></div>

### 39\.2\.4\. Mise à jour d'une vue { id="RULES-VIEWS-UPDATE" }

<div class="pgContent"><p>
    Qu'arrive-t'il si une vue est nommée comme la relation cible d'un
    <code class="command">INSERT</code>, <code class="command">UPDATE</code>,
    <code class="command">DELETE</code> ou <code class="command">MERGE</code> ? Faire
    simplement les substitutions
    décrites ci-dessus donnerait un arbre de requêtes dont le résultat
    pointerait vers une entrée de la table en sous-requête. Cela ne
    fonctionnera pas. Néanmoins, il existe différents moyens permettant à
    <span class="productname">PostgreSQL</span> de supporter la mise à jour d'une
    vue. Dans l'ordre de complexité pour l'expérience utilisateur :
    substituer automatiquement la table sous-jacente par la vue, exécuter un
    trigger utilisateur, ou réécrire la requête par une règle utilisateur.
    Ces options sont discutées ci-dessous.
   </p><p>
    Si la sous-requête fait une sélection à partir d'une relation simple et
    qu'elle est suffisamment simple, le processus de réécriture peut
    automatiquement remplacer la sous-requête avec la relation sous-jacente
    pour que l'<code class="command">INSERT</code>, l'<code class="command">UPDATE</code>,
    le <code class="command">DELETE</code> ou le <code class="command">MERGE</code> soit appliqué
    correctement sur la relation
    de base. Les vues qui sont <span class="quote">« <span class="quote">suffisamment simples</span> »</span> pour cela
    sont appelées des vues <em class="firstterm">automatiquement modifiables</em>.
    Pour des informations détaillées sur ce type de vue, voir
    <a class="xref" href="sql-createview.html" title="CREATE VIEW"><span class="refentrytitle">CREATE VIEW</span></a>.
   </p><p>
    Sinon, l'opération peut être gérée par un trigger <code class="literal">INSTEAD
    OF</code>, créé par l'utilisateur, sur la vue (see <a class="xref" href="sql-createtrigger.html" title="CREATE TRIGGER"><span class="refentrytitle">CREATE TRIGGER</span></a>).
    La réécriture fonctionne légèrement différemment dans ce cas. Pour
    <code class="command">INSERT</code>, la réécriture ne fait rien du tout avec la vue,
    la laissant comme relation résultante de la requête. Pour
    <code class="command">UPDATE</code>, <code class="command">DELETE</code> et
    <code class="command">MERGE</code>, il est toujours nécessaire d'étendre la requête
    de la vue pour récupérer les <span class="quote">« <span class="quote">anciennes</span> »</span> lignes que la commande
    va essayer de mettre à jour, supprimer ou fusionner. Donc la vue est étendue comme
    d'habitude mais une autre entrée de table non étendue est ajoutée à la
    requête pour représenter la vue en tant que relation résultante.
   </p><p>
    Le problème qui survient maintenant est d'identifier les lignes à mettre à
    jour dans la vue. Rappelez-vous que, quand la relation résultante est une
    table, une entrée <acronym class="acronym">CTID</acronym> spéciale est ajoutée à la liste
    cible pour identifier les emplacements physiques des lignes à mettre à jour.
    Ceci ne fonctionne pas si la relation résultante est une vue car une vue
    n'a pas de <acronym class="acronym">CTID</acronym>, car ses lignes n'ont pas d'emplacements
    physiques réels. À la place, pour une opération <code class="command">UPDATE</code>,
    <code class="command">DELETE</code> ou <code class="command">MERGE</code>, une entrée <code class="literal">wholerow</code> (ligne
    complète) spéciale est ajoutée à la liste cible, qui s'étend pour inclure
    toutes les colonnes d'une vue. L'exécuteur utilise cette valeur pour
    fournir l'<span class="quote">« <span class="quote">ancienne</span> »</span> ligne au trigger <code class="literal">INSTEAD
     OF</code>. C'est au trigger de savoir ce que la mise à jour est supposée
    faire sur les valeurs des anciennes et nouvelles lignes.
   </p><p>
    Une autre possibilité est que l'utilisateur définisse des vues
    <code class="literal">INSTEAD</code> qui indiquent les actions à substituer pour les
    commandes <code class="command">INSERT</code>, <code class="command">UPDATE</code> et
    <code class="command">DELETE</code> sur une vue. Ces règles vont réécrire la commande,
    typiquement en une commande qui met à jour une ou plusieurs tables, plutôt
    que des vues. C'est le thème de <a class="xref" href="rules-update.html" title="39.4. Règles sur insert, update et delete">Section 39.4</a>. Notez
    que ceci ne fonctionnera pas avec <code class="command">MERGE</code>, qui
    actuellement ne supporte pas les règles autres que
    <code class="command">SELECT</code> sur la relation cible.
   </p><p>
    Notez que les règles sont évaluées en premier, réécrivant la requête
    originale avant qu'elle ne soit optimisée et exécutée. Du coup, si une vue
    a des triggers <code class="literal">INSTEAD OF</code> en plus de règles sur
    <code class="command">INSERT</code>, <code class="command">UPDATE</code> ou
    <code class="command">DELETE</code>, alors les règles seront évaluées en premier et,
    suivant le résultat, les triggers pourraient être utilisés.
   </p><p>
    La réécriture automatique d'une requête <code class="command">INSERT</code>,
    <code class="command">UPDATE</code>, <code class="command">DELETE</code> ou <code class="command">MERGE</code>
    sur une vue simple
    est toujours essayée en dernier. Du coup, si une vue a des règles ou des
    triggers, ces derniers surchargeront le comportement par défaut des vues
    automatiquement modifiables.
   </p><p>
    S'il n'y a pas de règles <code class="literal">INSTEAD</code> ou de triggers
    <code class="literal">INSTEAD OF</code> sur la vue et que le processus de
    réécriture ne peut pas réécrire automatiquement la requête sous la forme
    d'une mise à jour de la relation sous-jacente, une erreur sera renvoyée
    car l'exécuteur ne peut pas modifier une vue.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="querytree.html" title="39.1. Arbre de requêtes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 39.1. Arbre de requêtes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="rules.html" title="Chapitre 39. Système de règles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/rules-views.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="rules-materializedviews.html" title="39.3. Vues matérialisées">39.3. Vues matérialisées <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/rules-views.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/rules.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
