---
title: "ALTER PUBLICATION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER PUBLICATION</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-alterpublication.html">17</a> / <a href="../16/sql-alterpublication.html">16</a> / <a href="../15/sql-alterpublication.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-alterprocedure.html" title="ALTER PROCEDURE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER PROCEDURE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-alterpublication.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterrole.html" title="ALTER ROLE">ALTER ROLE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERPUBLICATION"></a><div class="titlepage"></div><a id="id-1.9.3.25.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER PUBLICATION</span>

<div class="pgContent"><p>ALTER PUBLICATION — change la définition d'une publication</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER PUBLICATION <em class="replaceable"><code>nom</code></em> ADD <em class="replaceable"><code>objet_publication</code></em> [, ...]
ALTER PUBLICATION <em class="replaceable"><code>nom</code></em> SET <em class="replaceable"><code>objet_publication</code></em> [, ...]
ALTER PUBLICATION <em class="replaceable"><code>nom</code></em> DROP <em class="replaceable"><code>objet_supprime_publication</code></em> [, ...]
ALTER PUBLICATION <em class="replaceable"><code>nom</code></em> SET ( <em class="replaceable"><code>paramètre_publication</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )
ALTER PUBLICATION <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER PUBLICATION <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>

<span class="phrase">où <em class="replaceable"><code>objet_publication</code></em> est
parmi :</span>

    TABLE <em class="replaceable"><code>table_et_colonnes</code></em> [, ... ]
    TABLES IN SCHEMA { <em class="replaceable"><code>nom_schéma</code></em> | CURRENT_SCHEMA } [, ... ]

<span class="phrase">et <em class="replaceable"><code>objet_supprime_publication</code></em> fait partie de :</span>

    TABLE [ ONLY ] <em class="replaceable"><code>nom_table</code></em> [ * ] [, ... ]
    TABLES IN SCHEMA { <em class="replaceable"><code>nom_schéma</code></em> | CURRENT_SCHEMA } [, ... ]

<span class="phrase">et <em class="replaceable"><code>table_et_colonnes</code></em> vaut :</span>

    [ ONLY ] <em class="replaceable"><code>nom_table</code></em> [ * ] [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] ) ] [ WHERE ( <em class="replaceable"><code>expression</code></em> ) ]
  </pre></div>

## Description { id="id-1.9.3.25.5" }

<div class="pgContent"><p>
   La commande <code class="command">ALTER PUBLICATION</code> peut modifier les attributs
   d'une publication.
  </p><p>
   Les trois premières variantes modifient les tables/schémas faisant partie de
   la publication. La clause <code class="literal">SET</code> remplacera la liste des
   tables/schémas de la publication avec celle indiquée ; les
   schémas/tables existant qui étaient présents dans la publication seront
   supprimés. Les clauses <code class="literal">ADD</code> et <code class="literal">DROP</code>,
   respectivement, ajouteront et supprimeront une ou plusieurs tables/schémas à
   la publication. Notez qu'ajouter des tables/schémas à une publication où des
   souscriptions ont déjà eu lieu nécessitera un <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-REFRESH-PUBLICATION">
   <code class="literal">ALTER SUBSCRIPTION ... REFRESH PUBLICATION</code></a> du côté
   de l'abonné pour devenir réelle. Notez
   aussi que <code class="literal">DROP TABLES IN SCHEMA</code> ne supprimera aucune table
   du schéma qui a été ajoutée en utilisant <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-FOR-TABLE"><code class="literal">FOR TABLE</code></a> /
   <code class="literal">ADD TABLE</code>.
  </p><p>
   La quatrième variante de cette commande listée dans le synopsis peut changer
   toutes les propriétés de la publication spécifiées dans <a class="xref" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="refentrytitle">CREATE PUBLICATION</span></a>. Les propriétés qui ne sont pas mentionnées
   dans la commande restent à leurs anciennes valeurs.
  </p><p>
   Les variantes suivantes modifient le propriétaire et le nom de la
   publication.
  </p><p>
   Vous devez être le propriétaire de la publication pour utiliser
   <code class="command">ALTER PUBLICATION</code>. Ajouter une table à une publication
   requiert en plus d'être le propriétaire de cette table. Les clauses
   <code class="literal">ADD TABLES IN SCHEMA</code> et <code class="literal">SET TABLES IN
   SCHEMA</code> pour une publication requièrent que l'utilisateur exécutant
   la requête ait l'attribut <code class="literal">SUPERUSER</code>.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et que
   ce rôle possède le droit <code class="literal">CREATE</code> sur la base de données.
   De plus, le nouveau propriétaire d'une publication
   <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-FOR-ALL-TABLES"><code class="literal">FOR ALL TABLES</code></a>
   ou <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-FOR-TABLES-IN-SCHEMA"><code class="literal">FOR TABLES IN SCHEMA</code></a>
   doit être un superutilisateur. Néanmoins, un superutilisateur peut modifier
   le propriétaire d'une publication sans ces restrictions.
  </p><p>
   Ajouter/configurer tout schéma quand la publication quand la publication
   publie aussi une table avec une liste de colonnes et vice-verse n'est pas
   supporté.
  </p></div>

## Paramètres { id="id-1.9.3.25.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>name</code></em></span></dt><dd><p>
      Le nom d'une publication existante dont la définition doit être modifiée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Nom d'une table existante. Si <code class="literal">ONLY</code> est spécifié avant
      le nom de la table, seule cette table est affectée. Si
      <code class="literal">ONLY</code> n'est pas spécifié, la table et toutes les tables
      descendantes (s'il y en a) sont affectées. <code class="literal">*</code> peut être
      spécifié de manière facultative après le nom de la table pour indiquer
      explicitement que les tables descendantes doivent être inclues.
     </p><p>
      En supplément, une liste de colonnes peut être indiquée. Voir <a class="xref" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="refentrytitle">CREATE PUBLICATION</span></a> pour les détails. Notez qu'une
      souscription ayant plusieurs publications pour lesquelles la même table a
      été publié avec des listes de colonnes différentes n'est pas supporté.
      Voir <a class="xref" href="logical-replication-col-lists.html#LOGICAL-REPLICATION-COL-LIST-COMBINING" title="Attention : Combiner des listes de plusieurs publications">Attention : Combiner des listes de plusieurs publications</a> pour des
      détails sur des problèmes potentiels lors de la modification des listes de
      colonnes.
     </p><p>
      Si la clause optionnelle <code class="literal">WHERE</code> est indiquée, les lignes
      pour lesquelles <em class="replaceable"><code>expression</code></em>
      est évaluée à false ou NULL ne seront pas publiées. Notez que des
      parenthèses sont requises autour de l'expression. <em class="replaceable"><code>expression</code></em> est évalué avec le rôle utilisé
      pour la connexion de réplication.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_schéma</code></em></span></dt><dd><p>
      Nom d'un schéma existant.
     </p></dd><dt><span class="term"><code class="literal">SET ( <em class="replaceable"><code>param_publication</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )</code></span></dt><dd><p>
      Cette clause change les paramètres de la publication positionnés à
      l'origine par <a class="xref" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="refentrytitle">CREATE PUBLICATION</span></a>. Consulter cette
      page pour plus d'information.
     </p><div class="caution"><h3 class="title">Attention</h3><p>
       Modifier le paramètre <code class="literal">publish_via_partition_root</code> peut
       amener à des pertes ou duplications de données sur l'abonné parce que
       cela change l'identité et le schéma des tables publiées. Note que ceci
       arrive seulement quand une partition racine est indiquée comme cible de
       réplication.
      </p><p>
       Ce problème peut être évité en évitant de modifier les partitions enfants
       après la commande <code class="command">ALTER PUBLICATION ... SET</code> jusqu'à
       l'exécution de la commande <a class="link" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION"><code class="command">ALTER SUBSCRIPTION ... REFRESH
       PUBLICATION</code></a> et seulement en rafraichissant avec l'option
       <code class="literal">copy_data = off</code>.
      </p></div></dd><dt><span class="term"><em class="replaceable"><code>nouveau_proprietaire</code></em></span></dt><dd><p>
      Le nom d'utilisateur du nouveau propriétaire de la publication.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la publication.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.25.7" }

<div class="pgContent"><p>
   Changer la publication pour ne publier que les suppressions et les mises à
   jour :
   </p></div>

```sql
ALTER PUBLICATION noinsert SET (publish = 'update, delete');
   
```

<div class="pgContent"><p>
  </p><p>
   Ajouter des tables à la publication :
   </p></div>

```sql
ALTER PUBLICATION mypublication ADD TABLE users (user_id, firstname), departments;
```

<div class="pgContent"><p>
   Modifier l'ensemble de colonnes publiées pour une table :
</p></div>

```sql
ALTER PUBLICATION mypublication SET TABLE users (user_id, firstname, lastname), TABLE departments;
```

<div class="pgContent"><p>
   Ajouter les schémas <code class="structname">marketing</code> et
   <code class="structname">sales</code> à la publication
   <code class="structname">sales_publication</code> :
</p></div>

```sql
ALTER PUBLICATION sales_publication ADD TABLES IN SCHEMA marketing, sales;
```

<div class="pgContent"><p>
  </p><p>
   Ajouter les tables <code class="structname">users</code>,
   <code class="structname">departments</code> et le schéma
   <code class="structname">production</code> à la publication
   <code class="structname">production_publication</code> :
</p></div>

```sql
ALTER PUBLICATION production_publication ADD TABLE users, departments, TABLES IN SCHEMA production;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilé { id="id-1.9.3.25.8" }

<div class="pgContent"><p>
   <code class="command">ALTER PUBLICATION</code> est une extension
   <span class="productname">PostgreSQL</span> au standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.25.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="refentrytitle">CREATE PUBLICATION</span></a>, <a class="xref" href="sql-droppublication.html" title="DROP PUBLICATION"><span class="refentrytitle">DROP PUBLICATION</span></a>, <a class="xref" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><span class="refentrytitle">CREATE SUBSCRIPTION</span></a>, <a class="xref" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION"><span class="refentrytitle">ALTER SUBSCRIPTION</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-alterprocedure.html" title="ALTER PROCEDURE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER PROCEDURE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-alterpublication.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterrole.html" title="ALTER ROLE">ALTER ROLE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-alterpublication.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_publication.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
