---
title: "6.1. Insérer des données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="dml.html">Manipulation de données</a></span> » <span class="breadcrumb-node">Insérer des données</span><div class="supported-versions">Supported Versions: <a href="../18/dml-insert.html">18</a> / <a href="../17/dml-insert.html">17</a> / <strong>16</strong> / <a href="../15/dml-insert.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="dml.html" title="Chapitre 6. Manipulation de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 6. Manipulation de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="dml.html" title="Chapitre 6. Manipulation de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/dml-insert.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="dml-update.html" title="6.2. Actualiser les données">6.2. Actualiser les données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 6\.1\. Insérer des données { id="DML-INSERT" }

<div class="pgContent"><a id="id-1.5.5.3.2" class="indexterm"></a><a id="id-1.5.5.3.3" class="indexterm"></a><p>
   Quand une table est créée, elle ne contient aucune donnée. La première
   chose à faire, c'est d'y insérer des données. Sans quoi la base de données
   n'est pas d'une grande utilité. Les données sont insérées ligne par
   ligne. Vous pouvez aussi insérer plus d'une ligne en une seule commande,
   mais il n'est pas possible d'insérer une ligne partielle. Même lorsque
   seules les valeurs d'une partie des colonnes sont connues, une ligne
   complète doit être créée.
  </p><p>
   Pour créer une nouvelle ligne, la commande <a class="xref" href="sql-insert.html" title="INSERT"><span class="refentrytitle">INSERT</span></a> est utilisée.
   La commande a besoin du nom de la table et des valeurs des
   colonnes.
  </p><p>
   Soit la table des produits du <a class="xref" href="ddl.html" title="Chapitre 5. Définition des données">Chapitre 5</a> :
   </p></div>

```sql
CREATE TABLE produits (
    no_produit integer,
    nom text,
    prix numeric
);
```

<div class="pgContent"><p>
  </p><p>
   Une commande d'insertion d'une ligne peut être :
</p></div>

```sql
INSERT INTO produits VALUES (1, 'Fromage', 9.99);
```

<div class="pgContent"><p>
  </p><p>
   Les données sont listées dans l'ordre des colonnes
   de la table, séparées par des virgules. Souvent, les
   données sont des libellés (constantes), mais les expressions
   scalaires sont aussi acceptées.
  </p><p>
   La syntaxe précédente oblige à connaître l'ordre des colonnes.
   Pour éviter cela, les colonnes peuvent être explicitement listées.
   Les deux commandes suivantes ont, ainsi, le même effet que la
   précédente :
</p></div>

```sql
INSERT INTO produits (no_produit, nom, prix) VALUES (1, 'Fromage', 9.99);
INSERT INTO produits (nom, prix, no_produit) VALUES ('Fromage', 9.99, 1);
```

<div class="pgContent"><p>
   Beaucoup d'utilisateurs recommandent de toujours lister les noms de colonnes.
  </p><p>
   Si les valeurs de certaines colonnes ne sont pas connues,
   elles peuvent être omises. Dans ce cas, elles sont remplies avec leur
   valeur par défaut. Par exemple :
</p></div>

```sql
INSERT INTO produits (no_produit, nom) VALUES (1, 'Fromage');
INSERT INTO produits VALUES (1, 'Fromage');
```

<div class="pgContent"><p>
   La seconde instruction est une extension
   <span class="productname">PostgreSQL</span>. Elle remplit les colonnes de
   gauche à droite avec toutes les valeurs données, et les autres prennent
   leur valeur par défaut.
  </p><p>
   Il est possible, pour plus de clarté, d'appeler explicitement les valeurs
   par défaut pour des colonnes particulières ou pour la ligne complète.
</p></div>

```sql
INSERT INTO produits (no_produit, nom, prix) VALUES (1, 'Fromage', DEFAULT);
INSERT INTO produits DEFAULT VALUES;
```

<div class="pgContent"><p>
  </p><p>
   Plusieurs lignes peuvent être insérées en une seule commande :
</p></div>

```sql
INSERT INTO produits (no_produit, nom, prix) VALUES
    (1, 'Fromage', 9.99),
    (2, 'Pain', 1.99),
    (3, 'Lait', 2.99);
   
```

<div class="pgContent"><p>
  </p><p>
   Il est aussi possible d'insérer le résultat d'une requête (qui pourrait
   renvoyer aucune ligne, une ligne ou plusieurs lignes) :
   </p></div>

```sql
INSERT INTO produits (no_produit, nom, prix)
  SELECT no_produit, nom, prix FROM nouveaux_produits
    WHERE date_sortie = 'today';
   
```

<div class="pgContent"><p>
   Ceci montre la grande puissance du mécanisme des requêtes SQL (<a class="xref" href="queries.html" title="Chapitre 7. Requêtes">Chapitre 7</a>) sur le traitement des lignes à insérer.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Lors de l'insertion d'une grande quantité de données en même temps,
    il est préférable d'utiliser la commande <a class="xref" href="sql-copy.html" title="COPY"><span class="refentrytitle">COPY</span></a>. Elle
    n'est pas aussi flexible que la commande <a class="xref" href="sql-insert.html" title="INSERT"><span class="refentrytitle">INSERT</span></a>, mais
    elle est plus
    efficace. Se référer à <a class="xref" href="populate.html" title="14.4. Remplir une base de données">Section 14.4</a> pour plus d'informations
    sur l'amélioration des performances lors de gros chargements de données.
   </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="dml.html" title="Chapitre 6. Manipulation de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 6. Manipulation de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="dml.html" title="Chapitre 6. Manipulation de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/dml-insert.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="dml-update.html" title="6.2. Actualiser les données">6.2. Actualiser les données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/dml-insert.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/dml.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
