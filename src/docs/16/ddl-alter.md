---
title: "5.6. Modification des tables"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Modification des tables</span><div class="supported-versions">Supported Versions: <a href="../18/ddl-alter.html">18</a> / <a href="../17/ddl-alter.html">17</a> / <strong>16</strong> / <a href="../15/ddl-alter.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="ddl-system-columns.html" title="5.5. Colonnes système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 5.5. Colonnes système</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/ddl-alter.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl-priv.html" title="5.7. Droits">5.7. Droits <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 5\.6\. Modification des tables { id="DDL-ALTER" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-ADDING-A-COLUMN">5.6.1. Ajouter une colonne</a></span></dt><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-REMOVING-A-COLUMN">5.6.2. Supprimer une colonne</a></span></dt><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-ADDING-A-CONSTRAINT">5.6.3. Ajouter une contrainte</a></span></dt><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-REMOVING-A-CONSTRAINT">5.6.4. Supprimer une contrainte</a></span></dt><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-COLUMN-DEFAULT">5.6.5. Modifier la valeur par défaut d'une colonne</a></span></dt><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-COLUMN-TYPE">5.6.6. Modifier le type de données d'une colonne</a></span></dt><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-RENAMING-COLUMN">5.6.7. Renommer une colonne</a></span></dt><dt><span class="sect2"><a href="ddl-alter.html#DDL-ALTER-RENAMING-TABLE">5.6.8. Renommer une table</a></span></dt></dl></div><a id="id-1.5.4.8.2" class="indexterm"></a><p>
   Lorsqu'une table est créée et qu'une erreur a été commise ou que les
   besoins de l'application changent, il est alors possible de la supprimer
   et de la récréer. Cela n'est toutefois pas pratique si la table contient
   déjà des données ou qu'elle est référencée par d'autres objets de la base
   de données (une contrainte de clé étrangère, par exemple). C'est pourquoi
   <span class="productname">PostgreSQL</span> offre une série de commandes
   permettant de modifier une table existante. Cela n'a rien à voir avec la
   modification des données contenues dans la table ; il ne s'agit ici
   que de modifier la définition, ou structure, de la table.
  </p><p>
   Il est possible :

   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: disc; "><li class="listitem"><p>d'ajouter des colonnes ;</p></li><li class="listitem"><p>de supprimer des colonnes ;</p></li><li class="listitem"><p>d'ajouter des contraintes ;</p></li><li class="listitem"><p>de supprimer des contraintes ;</p></li><li class="listitem"><p>de modifier des valeurs par défaut ;</p></li><li class="listitem"><p>de modifier les types de données des colonnes ;</p></li><li class="listitem"><p>de renommer des colonnes ;</p></li><li class="listitem"><p>de renommer des tables.</p></li></ul></div><p>

   Toutes ces actions sont réalisées à l'aide de la commande <a class="xref" href="sql-altertable.html" title="ALTER TABLE"><span class="refentrytitle">ALTER TABLE</span></a>, dont la page de référence est bien plus
   détaillée.
  </p></div>

### 5\.6\.1\. Ajouter une colonne { id="DDL-ALTER-ADDING-A-COLUMN" }

<div class="pgContent"><a id="id-1.5.4.8.5.2" class="indexterm"></a><p>
    La commande d'ajout d'une colonne ressemble à :

    </p></div>

```sql
ALTER TABLE produits ADD COLUMN description text;
```

<div class="pgContent"><p>

    La nouvelle colonne est initialement remplie avec la valeur par défaut
    précisée (NULL en l'absence de clause <code class="literal">DEFAULT</code>).
   </p><div class="tip"><h3 class="title">Astuce</h3><p>
     À partir de <span class="productname">PostgreSQL</span> 11, ajouter une colonne
     avec une valeur par défaut constante ne signifie plus que chaque ligne
     de la table doit être mise à jour quand l'instruction <code class="command">ALTER
     TABLE</code> doit être exécutée. À la place, la valeur par défaut
     sera renvoyée à chaque accès à la ligne et appliquée quand la table est
     réécrite, rendant ainsi la commande <code class="command">ALTER TABLE</code> bien
     plus rapide, même sur des tables volumineuses.
    </p><p>
     Néanmoins, si la valeur par défaut est volatile (par exemple
     <code class="function">clock_timestamp()</code>), chaque ligne devra être mise à
     jour avec la valeur calculée à l'exécution du <code class="command">ALTER
     TABLE</code>. Pour éviter une opération de mise à jour
     potentiellement longue, et en particulier si vous avez de toute façon
     l'intention de remplir la colonne avec des valeurs qui ne sont pas par
     défaut, il pourrait être préférable d'ajouter la colonne sans valeur par
     défaut, d'insérer les valeurs correctes en utilisant l'instruction
     <code class="command">UPDATE</code>, et enfin d'ajouter la valeur par désirée
     comme décrit ci-dessous.
    </p></div><p>
    Des contraintes de colonne peuvent être définies dans la même commande, à
    l'aide de la syntaxe habituelle :

    </p></div>

```sql
ALTER TABLE produits ADD COLUMN description text CHECK (description <> '');
```

<div class="pgContent"><p>

    En fait, toutes les options applicables à la description d'une colonne
    dans <code class="command">CREATE TABLE</code> peuvent être utilisées ici. Il ne
    faut toutefois pas oublier que la valeur par défaut doit satisfaire les
    contraintes données. Dans le cas contraire, <code class="literal">ADD</code>
    échoue. Il est aussi possible d'ajouter les contraintes ultérieurement
    (voir ci-dessous) après avoir rempli la nouvelle colonne correctement.
   </p></div>

### 5\.6\.2\. Supprimer une colonne { id="DDL-ALTER-REMOVING-A-COLUMN" }

<div class="pgContent"><a id="id-1.5.4.8.6.2" class="indexterm"></a><p>
    La commande de suppression d'une colonne ressemble à celle-ci :

    </p></div>

```sql
ALTER TABLE produits DROP COLUMN description;
```

<div class="pgContent"><p>

    Toute donnée dans cette colonne disparaît. Les contraintes de table
    impliquant la colonne sont également supprimées. Néanmoins, si la colonne
    est référencée par une contrainte de clé étrangère d'une autre table,
    <span class="productname">PostgreSQL</span> ne supprime pas silencieusement
    cette contrainte. La suppression de tout ce qui dépend de la colonne peut
    être autorisée en ajoutant <code class="literal">CASCADE</code> :

    </p></div>

```sql
ALTER TABLE produits DROP COLUMN description CASCADE;
```

<div class="pgContent"><p>

    Voir la <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a> pour une description du mécanisme
    général.
   </p><div class="note"><h3 class="title">Note</h3><p>
     <span class="productname">PostgreSQL</span> ne supporte pas les contraintes
     <code class="literal">CHECK</code> qui référencent les données d'autres tables que
     celle contenant la nouvelle ligne ou la ligne mise à jour en cours de
     vérification. Alors qu'une contrainte <code class="literal">CHECK</code> qui viole
     cette règle pourrait apparaitre fonctionner dans des tests simples, il
     est possible que la base de données atteigne un état dans lequel la
     condition de la contrainte est fausse (à cause de changements
     supplémentaires en dehors de la ligne impliquée). Ceci sera la cause
     d'un échec du rechargement de la sauvegarde d'une base. La restauration
     pourrait échouer même quand l'état complet de la base est cohérent avec
     la contrainte, à cause de lignes chargées dans un autre différent qui
     satisferait la contrainte. Si possible, utilisez les contraintes
     <code class="literal">UNIQUE</code>, <code class="literal">EXCLUDE</code>, et
     <code class="literal">FOREIGN KEY</code> pour exprimer des restrictions
     inter-lignes et inter-tables.
    </p><p>
     Si ce que vous désirez est une vérification unique avec certaines lignes
     au moment de l'insertion, plutôt qu'une garantie de cohérence maintenue
     en permanence, un <a class="link" href="triggers.html" title="Chapitre 39. Triggers (triggers)">trigger</a> personnalisé
     peut être utilisé pour l'implémenter. (Cette approche évite le problème
     de sauvegarde/restauration car <span class="application">pg_dump</span> ne
     réinstalle les triggers qu'après chargement des données, donc cette
     vérification ne sera pas effectuée pendant une
     sauvegarde/restauration.)
    </p></div><div class="note"><h3 class="title">Note</h3><p>
     <span class="productname">PostgreSQL</span> suppose que les conditions des
     contraintes <code class="literal">CHECK</code> sont immutables, c'est-à-dire
     qu'elles donneront toujours le même résultat pour la même ligne en
     entrée. Cette supposition est ce qui justifie l'examen des contraintes
     <code class="literal">CHECK</code> uniquement quand les lignes sont insérées ou
     mises à jour, et non pas à d'autres moments. (Cet avertissement sur la
     non référence aux données d'autres tables est en fait un cas particulier
     de cette restriction.)
    </p><p>
     Un exemple d'une façon habituelle de casser cette supposition est de
     référencer une fonction utilisateur dans une expression
     <code class="literal">CHECK</code>, puis de changer le comportement de cette
     fonction. <span class="productname">PostgreSQL</span> n'interdit pas cela,
     mais il ne notera pas qu'il y a des lignes dans la table qui violent
     maintenant la contrainte <code class="literal">CHECK</code>. Ceci sera la cause
     d'un échec de la restauration d'une sauvegarde de cette base. La façon
     recommandée de gérer de tels changements revient à supprimer la
     contrainte (en utilisant <code class="command">ALTER TABLE</code>), d'ajuster la
     définition de la fonction, et d'ajouter de nouveau la contrainte, ce qui
     causera une nouvelle vérification des lignes de la table.
    </p></div></div>

### 5\.6\.3\. Ajouter une contrainte { id="DDL-ALTER-ADDING-A-CONSTRAINT" }

<div class="pgContent"><a id="id-1.5.4.8.7.2" class="indexterm"></a><p>
    Pour ajouter une contrainte, la syntaxe de contrainte de table est
    utilisée. Par exemple :

    </p></div>

```sql
ALTER TABLE produits ADD CHECK (nom <> '');
ALTER TABLE produits ADD CONSTRAINT autre_nom UNIQUE (no_produit);
ALTER TABLE produits ADD FOREIGN KEY (id_groupe_produit) REFERENCES groupes_produits;
```

<div class="pgContent"><p>

    Pour ajouter une contrainte NOT NULL, qui ne peut pas être écrite sous
    forme d'une contrainte de table, la syntaxe suivante est utilisée :

    </p></div>

```sql
ALTER TABLE produits ALTER COLUMN no_produit SET NOT NULL;
```

<div class="pgContent"><p>
   </p><p>
    La contrainte étant immédiatement vérifiée, les données de la table
    doivent satisfaire la contrainte avant qu'elle ne soit ajoutée.
   </p></div>

### 5\.6\.4\. Supprimer une contrainte { id="DDL-ALTER-REMOVING-A-CONSTRAINT" }

<div class="pgContent"><a id="id-1.5.4.8.8.2" class="indexterm"></a><p>
    Pour supprimer une contrainte, il faut connaître son nom. Si elle a été
    explicitement nommée, il n'y a aucune difficulté. Dans le cas contraire,
    le système a affecté un nom généré qu'il faudra identifier. La commande
    <code class="literal">\d <em class="replaceable"><code>table</code></em></code> de
    <span class="application">psql</span> peut être utile ici ; d'autres
    interfaces offrent aussi la possibilité d'examiner les détails de table.
    La commande est :

    </p></div>

```sql
ALTER TABLE produits DROP CONSTRAINT un_nom;
```

<div class="pgContent"><p>
   </p><p>
    Comme pour la suppression d'une colonne, <code class="literal">CASCADE</code> peut
    être ajouté pour supprimer une contrainte dont dépendent d'autres objets.
    Une contrainte de clé étrangère, par exemple, dépend d'une contrainte de
    clé primaire ou d'unicité sur la(les) colonne(s) référencée(s).
   </p><p>
    Cela fonctionne de la même manière pour tous les types de contraintes, à
    l'exception des contraintes NOT NULL. Pour supprimer une contrainte NOT
    NULL, on écrit :

    </p></div>

```sql
ALTER TABLE produits ALTER COLUMN no_produit DROP NOT NULL;
```

<div class="pgContent"><p>

    (Les contraintes NOT NULL n'ont pas de noms.)
   </p></div>

### 5\.6\.5\. Modifier la valeur par défaut d'une colonne { id="DDL-ALTER-COLUMN-DEFAULT" }

<div class="pgContent"><a id="id-1.5.4.8.9.2" class="indexterm"></a><p>
    La commande de définition d'une nouvelle valeur par défaut de colonne
    ressemble à celle-ci :

    </p></div>

```sql
ALTER TABLE produits ALTER COLUMN prix SET DEFAULT 7.77;
```

<div class="pgContent"><p>

    Cela n'affecte pas les lignes existantes de la table, mais uniquement la
    valeur par défaut pour les futures commandes <code class="command">INSERT</code>.
   </p><p>
    Pour retirer toute valeur par défaut, on écrit :

    </p></div>

```sql
ALTER TABLE produits ALTER COLUMN prix DROP DEFAULT;
```

<div class="pgContent"><p>

    C'est équivalent à mettre la valeur par défaut à NULL. En conséquence, il
    n'y a pas d'erreur à retirer une valeur par défaut qui n'a pas été
    définie car NULL est la valeur par défaut implicite.
   </p></div>

### 5\.6\.6\. Modifier le type de données d'une colonne { id="DDL-ALTER-COLUMN-TYPE" }

<div class="pgContent"><a id="id-1.5.4.8.10.2" class="indexterm"></a><p>
    La commande de conversion du type de données d'une colonne ressemble à
    celle-ci :

    </p></div>

```sql
ALTER TABLE produits ALTER COLUMN prix TYPE numeric(10,2);
```

<div class="pgContent"><p>

    Elle ne peut réussir que si chaque valeur de la colonne peut être
    convertie dans le nouveau type par une conversion implicite. Si une
    conversion plus complexe est nécessaire, une clause
    <code class="literal">USING</code> peut être ajoutée qui indique comment calculer
    les nouvelles valeurs à partir des anciennes.
   </p><p>
    <span class="productname">PostgreSQL</span> tente de convertir la valeur par
    défaut de la colonne le cas échéant, ainsi que toute contrainte
    impliquant la colonne. Mais ces conversions peuvent échouer ou produire
    des résultats surprenants. Il est souvent préférable de supprimer les
    contraintes de la colonne avant d'en modifier le type, puis d'ajouter
    ensuite les contraintes convenablement modifiées.
   </p></div>

### 5\.6\.7\. Renommer une colonne { id="DDL-ALTER-RENAMING-COLUMN" }

<div class="pgContent"><a id="id-1.5.4.8.11.2" class="indexterm"></a><p>
    Pour renommer une colonne :

    </p></div>

```sql
ALTER TABLE produits RENAME COLUMN no_produit TO numero_produit;
```

<div class="pgContent"><p>
   </p></div>

### 5\.6\.8\. Renommer une table { id="DDL-ALTER-RENAMING-TABLE" }

<div class="pgContent"><a id="id-1.5.4.8.12.2" class="indexterm"></a><p>
    Pour renommer une table :

    </p></div>

```sql
ALTER TABLE produits RENAME TO elements;
```

<div class="pgContent"><p>
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="ddl-system-columns.html" title="5.5. Colonnes système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 5.5. Colonnes système</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/ddl-alter.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl-priv.html" title="5.7. Droits">5.7. Droits <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/ddl-alter.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ddl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
