---
title: "5.11. L'héritage"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">L'héritage</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/ddl-inherit.html">17</a> / <a href="../16/ddl-inherit.html">16</a> / <a href="../15/ddl-inherit.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="ddl-schemas.html" title="5.10. Schémas"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 5.10. Schémas</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/ddl-inherit.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl-partitioning.html" title="5.12. Partitionnement de tables">5.12. Partitionnement de tables <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 5\.11\. L'héritage { id="DDL-INHERIT" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="ddl-inherit.html#DDL-INHERIT-CAVEATS">5.11.1. Restrictions</a></span></dt></dl></div><a id="id-1.5.4.13.2" class="indexterm"></a><a id="id-1.5.4.13.3" class="indexterm"></a><p>
   <span class="productname">PostgreSQL</span> implante l'héritage des tables, qui
   peut s'avérer très utile pour les concepteurs de bases de données.
   (SQL:1999 et les versions suivantes définissent une fonctionnalité
   d'héritage de type qui diffère par de nombreux aspects des fonctionnalités
   décrites ici.)
  </p><p>
   Soit l'exemple d'un modèle de données de villes. Chaque état comporte
   plusieurs villes, mais une seule capitale. Pour récupérer rapidement la
   ville capitale d'un état donné, on peut créer deux tables, une pour les
   capitales et une pour les villes qui ne sont pas des capitales. Mais, que
   se passe-t-il dans le cas où toutes les données d'une ville doivent être
   récupérées, qu'elle soit une capitale ou non ? L'héritage peut aider
   à résoudre ce problème. La table <code class="structname">capitales</code> est
   définie pour hériter de <code class="structname">villes</code> :

   </p></div>

```sql
CREATE TABLE villes (
    nom             text,
    population      float,
    elevation        int     -- (en pied)
);

CREATE TABLE capitales (
    etat           char(2)
) INHERITS (villes);
```

<div class="pgContent"><p>

   Dans ce cas, la table <code class="structname">capitales</code>
   <em class="firstterm">hérite</em> de toutes les colonnes de sa table parente,
   <code class="structname">villes</code>. Les capitales ont aussi une colonne
   supplémentaire, <code class="structfield">etat</code>, qui indique l'état dont
   elles sont capitales.
  </p><p>
   Dans <span class="productname">PostgreSQL</span>, une table peut hériter de zéro
   à plusieurs autres tables et une requête faire référence aux lignes d'une
   table ou à celles d'une table et de ses descendantes. Ce dernier
   comportement est celui par défaut.
  </p><p>
   Par exemple, la requête suivante retourne les noms et élévations de toutes
   les villes, y compris les capitales, situées à une élévation supérieure à
   500 pieds :

</p></div>

```sql
SELECT nom, elevation
FROM villes
WHERE elevation > 500;
```

<div class="pgContent"><p>

   Avec les données du tutoriel de <span class="productname">PostgreSQL</span>
   (voir <a class="xref" href="tutorial-sql-intro.html" title="2.1. Introduction">Section 2.1</a>), ceci renvoie :

   </p><pre class="programlisting">   nom     | elevation
-----------+-----------
 Las Vegas |      2174
 Mariposa  |      1953
 Madison   |       845</pre><p>
  </p><p>

   D'un autre côté, la requête suivante retourne les noms et élévations de
   toutes les villes, qui ne sont pas des capitales, situées à une élévation
   supérieure à 500 pieds :

   </p></div>

```sql
SELECT nom, elevation
FROM ONLY villes
WHERE elevation > 500;

   nom     | elevation
-----------+-----------
 Las Vegas |      2174
 Mariposa  |      1953
```

<div class="pgContent"><p>
  </p><p>
   Le mot-clé <code class="literal">ONLY</code> indique que la requête s'applique
   uniquement aux <code class="structname">villes</code>, et non pas à toutes les
   tables en dessous de <code class="structname">villes</code> dans la hiérarchie de
   l'héritage. Un grand nombre des commandes déjà évoquées  -- 
   <code class="command">SELECT</code>, <code class="command">UPDATE</code> et
   <code class="command">DELETE</code>  --  supportent le mot-clé
   <code class="literal">ONLY</code>.
  </p><p>
   Vous pouvez aussi écrire le nom de la table avec un astérisque
   (<code class="literal">*</code>) à la fin pour indiquer spécifiquement que les
   tables filles sont incluses :

   </p></div>

```sql
SELECT name, elevation
FROM cities*
WHERE elevation > 500;
```

<div class="pgContent"><p>

   Écrire l'astérisque (<code class="literal">*</code>) n'est pas nécessaire, puisque ce
   comportement est toujours le comportement par défaut. Toutefois, cette
   syntaxe est toujours supportée pour raison de compatibilité avec les
   anciennes versions où le comportement par défaut pouvait être changé.
  </p><p>

   Dans certains cas, il peut être intéressant de savoir de quelle table
   provient une ligne donnée. Une colonne système appelée
   <code class="structfield">TABLEOID</code>, présente dans chaque table, donne la
   table d'origine :

   </p></div>

```sql
SELECT v.tableoid, v.nom, v.elevation
FROM villes v
WHERE v.elevation > 500;
```

<div class="pgContent"><p>

   qui renvoie :

   </p><pre class="programlisting"> tableoid |   nom     | elevation
----------+-----------+-----------
   139793 | Las Vegas |      2174
   139793 | Mariposa  |      1953
   139798 | Madison   |       845</pre><p>

   (Reproduire cet exemple conduit probablement à des OID numériques
   différents). Une jointure avec <code class="structname">pg_class</code>, permet
   d'obtenir les noms réels des tables :

   </p></div>

```sql
SELECT p.relname, v.nom, v.elevation
FROM villes v, pg_class p
WHERE v.elevation > 500 AND v.tableoid = p.oid;
```

<div class="pgContent"><p>

   ce qui retourne :

   </p><pre class="programlisting"> relname   |   nom     | elevation
-----------+-----------+-----------
 villes    | Las Vegas |      2174
 villes    | Mariposa  |      1953
 capitales | Madison   |       845</pre><p>
  </p><p>
   Une autre manière d'obtenir le même effet est d'utiliser le pseudo-type
   <code class="type">regclass</code> qui affichera l'OID de la table de façon
   symbolique :

   </p></div>

```sql
SELECT v.tableoid::regclass, v.nom, v.elevation
FROM villes v
WHERE v.elevation > 500;
```

<div class="pgContent"><p>
  </p><p>
   L'héritage ne propage pas automatiquement les données des commandes
   <code class="command">INSERT</code> ou <code class="command">COPY</code> aux autres tables de
   la hiérarchie de l'héritage. Dans l'exemple considéré, l'instruction
   <code class="command">INSERT</code> suivante échoue :

   </p></div>

```sql
INSERT INTO villes (nom, population, elevation, etat)
VALUES ('Albany', NULL, NULL, 'NY');
```

<div class="pgContent"><p>

   On pourrait espérer que les données soient d'une manière ou d'une autre
   acheminées vers la table <code class="structname">capitales</code>, mais ce n'est
   pas le cas : <code class="command">INSERT</code> insère toujours dans la table
   indiquée. Dans certains cas, il est possible de rediriger l'insertion en
   utilisant une règle (voir <a class="xref" href="rules.html" title="Chapitre 39. Système de règles">Chapitre 39</a>). Néanmoins, cela n'est
   d'aucune aide dans le cas ci-dessus, car la table
   <code class="structname">villes</code> ne contient pas la colonne
   <code class="structfield">etat</code>. La commande est donc rejetée avant que la
   règle ne puisse être appliquée.
  </p><p>
   Toutes les contraintes de vérification et toutes les contraintes
   <code class="literal">NOT NULL</code> sur une table parent sont automatiquement
   héritées par les tables enfants, sauf si elles sont spécifiées
   explicitement avec des clauses <code class="literal">NO INHERIT</code>. Les autres
   types de contraintes (unicité, clé primaire, clé étrangère) ne sont pas
   hérités.
  </p><p>
   Une table peut hériter de plusieurs tables, auquel cas elle possède l'union
   des colonnes définies par les tables mères. Toute colonne déclarée dans la
   définition de la table enfant est ajoutée à cette dernière. Si le même nom
   de colonne apparaît dans plusieurs tables mères, ou à la fois dans une
   table mère et dans la définition de la table enfant, alors ces colonnes
   sont <span class="quote">« <span class="quote">assemblées</span> »</span> pour qu'il n'en existe qu'une dans la table
   enfant. Pour être assemblées, les colonnes doivent avoir le même type de
   données, sinon une erreur est levée. Les contraintes de vérification et
   les contraintes non NULL héritables sont assemblées de façon similaire. De
   ce fait, par exemple, une colonne assemblée sera marquée non NULL si une
   des définitions de colonne d'où elle provient est marquée non NULL. Les
   contraintes de vérification sont assemblées si elles ont le même nom, et
   l'assemblage échouera si leurs conditions sont différentes.
  </p><p>
   L'héritage de table est établi à la création de la table enfant, à l'aide
   de la clause <code class="literal">INHERITS</code> de l'instruction <a class="link" href="sql-createtable.html" title="CREATE TABLE"><code class="command">CREATE TABLE</code></a>.
   Alternativement, il est possible d'ajouter à une table, définie de façon
   compatible, une nouvelle relation de parenté à l'aide de la clause
   <code class="literal">INHERIT</code> de <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE</code></a>. Pour cela,
   la nouvelle table enfant doit déjà inclure des colonnes de mêmes nom et de
   même type que les colonnes de la table parent. Elle doit aussi contenir
   des contraintes de vérification de mêmes nom et expression que celles de
   la table parent.
  </p><p>
   De la même façon, un lien d'héritage peut être supprimé d'un enfant à
   l'aide de la variante <code class="literal">NO INHERIT</code> d'<code class="command">ALTER
   TABLE</code>. Ajouter et supprimer dynamiquement des liens d'héritage
   de cette façon est utile quand cette relation d'héritage est utilisée pour
   le partitionnement des tables (voir <a class="xref" href="ddl-partitioning.html" title="5.12. Partitionnement de tables">Section 5.12</a>).
  </p><p>
   Un moyen pratique de créer une table compatible en vue d'en faire
   ultérieurement une table enfant est d'utiliser la clause
   <code class="literal">LIKE</code> dans <code class="command">CREATE TABLE</code>. Ceci crée
   une nouvelle table avec les mêmes colonnes que la table source. S'il
   existe des contraintes <code class="literal">CHECK</code> définies sur la table
   source, l'option <code class="literal">INCLUDING CONSTRAINTS</code> de
   <code class="literal">LIKE</code> doit être indiquée, car le nouvel enfant doit
   avoir des contraintes qui correspondent à celles du parent pour être
   considéré compatible.
  </p><p>
   Une table mère ne peut pas être supprimée tant qu'elle a des enfants. De
   même, les colonnes ou les contraintes de vérification des tables enfants
   ne peuvent être supprimées ou modifiées si elles sont héritées. La
   suppression d'une table et de tous ses descendants peut être aisément
   obtenue en supprimant la table mère avec l'option
   <code class="literal">CASCADE</code> (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
  </p><p>
   <code class="command">ALTER TABLE</code> propage toute modification dans les
   définitions des colonnes et contraintes de vérification à travers la
   hiérarchie d'héritage. Là encore, supprimer des colonnes qui dépendent
   d'autres tables mères n'est possible qu'avec l'option
   <code class="literal">CASCADE</code>. <code class="command">ALTER TABLE</code> suit les mêmes
   règles d'assemblage de colonnes dupliquées et de rejet que l'instruction
   <code class="command">CREATE TABLE</code>.
  </p><p>
   Les requêtes sur tables héritées réalisent des vérifications de droit sur
   la table parent seulement. De ce fait, par exemple, donner le droit
   <code class="literal">UPDATE</code> sur la table <code class="structname">villes</code>
   implique que les droits de mise à jour des lignes dans la table
   <code class="structname">capitales</code> soient elles aussi vérifiées quand
   elles sont accédées via la table <code class="structname">villes</code>. Ceci
   préserve l'apparence que les données proviennent (aussi) de la table
   parent. Mais la table <code class="structname">capitales</code> ne pouvait pas
   être mise à jour directement sans droit supplémentaire. De façon
   similaire, les politiques de sécurité au niveau ligne de la table parent
   (voir <a class="xref" href="ddl-rowsecurity.html" title="5.9. Politiques de sécurité niveau ligne">Section 5.9</a>) sont appliquées aux lignes
   provenant des tables filles avec une requête héritée. Les politiques de
   tables enfant sont appliquées seulement quand la table enfant est
   explicitement nommée dans la requête. Dans ce cas, toute politique
   attachée à ses parents est ignorée.
  </p><p>
   Les tables distantes (voir <a class="xref" href="ddl-foreign-data.html" title="5.13. Données distantes">Section 5.13</a>) peuvent
   aussi participer aux hiérarchies d'héritage, soit comme table parent, soit
   comme table enfant, comme les tables standards peuvent l'être. Si une
   table distante fait partie d'une hiérarchie d'héritage, toutes les
   opérations non supportées par la table étrangère ne sont pas non plus
   supportées sur l'ensemble de la hiérarchie.
  </p></div>

### 5\.11\.1\. Restrictions { id="DDL-INHERIT-CAVEATS" }

<div class="pgContent"><p>
    Notez que toutes les commandes SQL fonctionnent avec les héritages. Les
    commandes utilisées pour récupérer des données, pour modifier des données
    ou pour modifier le schéma (autrement dit <code class="literal">SELECT</code>,
    <code class="literal">UPDATE</code>, <code class="literal">DELETE</code>, la plupart des
    variantes de <code class="literal">ALTER TABLE</code>, mais pas
    <code class="literal">INSERT</code> ou <code class="literal">ALTER TABLE ... RENAME</code>)
    incluent par défaut les tables filles et supportent la notation
    <code class="literal">ONLY</code> pour les exclure.
    The majority of commands that do database maintenance and tuning
    (e.g., <code class="literal">REINDEX</code>) only work on individual, physical
    tables and do not support recursing over inheritance hierarchies.
    However, both <code class="literal">VACUUM</code> and <code class="literal">ANALYZE</code>
    commands default to including child tables and the <code class="literal">ONLY</code>
    notation is supported to allow them to be excluded.  The respective
    behavior of each individual command is documented in its reference page
    (<a class="xref" href="sql-commands.html" title="Commandes SQL">Commandes SQL</a>).
   </p><p>
    Il existe une réelle limitation à la fonctionnalité d'héritage : les
    index (dont les contraintes d'unicité) et les contraintes de clés
    étrangères ne s'appliquent qu'aux tables mères, pas à leurs héritiers.
    Cela est valable pour le côté référençant et le côté référencé d'une
    contrainte de clé étrangère. Ce qui donne, dans les termes de l'exemple
    ci-dessus :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       si <code class="structname">villes</code>.<code class="structfield">nom</code> est
       déclarée <code class="literal">UNIQUE</code> ou clé primaire
       (<code class="literal">PRIMARY KEY</code>), cela n'empêche pas la table
       <code class="structname">capitales</code> de posséder des lignes avec des
       noms dupliqués dans <code class="structname">villes</code>. Et ces lignes
       dupliquées s'affichent par défaut dans les requêtes sur
       <code class="structname">villes</code>. En fait, par défaut,
       <code class="structname">capitales</code> n'a pas de contrainte d'unicité du
       tout et, du coup, peut contenir plusieurs lignes avec le même nom. Une
       contrainte d'unicité peut être ajoutée à
       <code class="structname">capitales</code>, mais cela n'empêche pas la
       duplication avec <code class="structname">villes</code> ;
      </p></li><li class="listitem"><p>
       de façon similaire, si
       <code class="structname">villes</code>.<code class="structfield">nom</code> fait
       référence (<code class="literal">REFERENCES</code>) à une autre table, cette
       contrainte n'est pas automatiquement propagée à
       <code class="structname">capitales</code>. Il est facile de contourner ce cas
       de figure en ajoutant manuellement la même contrainte
       <code class="literal">REFERENCES</code> à
       <code class="structname">capitales</code> ;
      </p></li><li class="listitem"><p>
       si une autre table indique <code class="literal">REFERENCES villes
       (nom)</code>, cela l'autorise à contenir les noms des villes, mais
       pas les noms des capitales. Il n'existe pas de contournement efficace
       de ce cas.
      </p></li></ul></div><p>

    Certaines fonctionnalité non implémentées pour l'héritage le sont pour le
    partitionnement déclaratif. Réfléchissez soigneusement avant de décider
    de l'utilité de l'ancien partitionnement par héritage pour votre
    application.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="ddl-schemas.html" title="5.10. Schémas"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 5.10. Schémas</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/ddl-inherit.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl-partitioning.html" title="5.12. Partitionnement de tables">5.12. Partitionnement de tables <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/ddl-inherit.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ddl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
