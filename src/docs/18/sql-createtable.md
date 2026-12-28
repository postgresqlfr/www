---
title: "CREATE TABLE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE TABLE</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-createtable.html">17</a> / <a href="../16/sql-createtable.html">16</a> / <a href="../15/sql-createtable.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE SUBSCRIPTION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-createtable.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createtableas.html" title="CREATE TABLE AS">CREATE TABLE AS <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATETABLE"></a><div class="titlepage"></div><a id="id-1.9.3.85.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE TABLE</span>

<div class="pgContent"><p>CREATE TABLE — Définir une nouvelle table</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE [ [ GLOBAL | LOCAL ] { TEMPORARY | TEMP } | UNLOGGED ] TABLE [ IF NOT EXISTS ] <em class="replaceable"><code>nom_table</code></em> ( [
  { <em class="replaceable"><code>nom_colonne</code></em> <em class="replaceable"><code>type_donnees</code></em> [ STORAGE { PLAIN | EXTERNAL | EXTENDED | MAIN | DEFAULT } ] [ COMPRESSION <em class="replaceable"><code>méthode_compression</code></em> ] [ COLLATE <em class="replaceable"><code>collation</code></em> ] [ <em class="replaceable"><code>contrainte_colonne</code></em> [ ... ] ]
    | <em class="replaceable"><code>contrainte_table</code></em>
    | LIKE <em class="replaceable"><code>table_source</code></em> [ <em class="replaceable"><code>option_like</code></em> ... ] }
    [, ... ]
] )
[ INHERITS ( <em class="replaceable"><code>table_parent</code></em> [, ... ] ) ]
[ PARTITION BY { RANGE | LIST | HASH } ( { <em class="replaceable"><code>nom_colonne</code></em> | ( <em class="replaceable"><code>expression</code></em> ) } [ COLLATE <em class="replaceable"><code>collation</code></em> ] [ <em class="replaceable"><code>opclass</code></em> ] [, ... ] ) ]
[ USING <em class="replaceable"><code>methode</code></em> ]
[ WITH ( <em class="replaceable"><code>parametre_stockage</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] ) | WITHOUT OIDS ]
[ ON COMMIT { PRESERVE ROWS | DELETE ROWS | DROP } ]
[ TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em> ]

CREATE [ [ GLOBAL | LOCAL ] { TEMPORARY | TEMP } | UNLOGGED ] TABLE <em class="replaceable"><code>nom_table</code></em>
    OF <em class="replaceable"><code>nom_type</code></em> [ (
  { <em class="replaceable"><code>nom_colonne</code></em> [ WITH OPTIONS ] [ <em class="replaceable"><code>contrainte_colonne</code></em> [ ... ] ]
    | <em class="replaceable"><code>contrainte_table</code></em> }
    [, ... ]
) ]
[ PARTITION BY { RANGE | LIST | HASH } ( { <em class="replaceable"><code>nom_colonne</code></em> | ( <em class="replaceable"><code>expression</code></em> ) } [ COLLATE <em class="replaceable"><code>collation</code></em> ] [ <em class="replaceable"><code>opclass</code></em> ] [, ... ] ) ]
[ USING <em class="replaceable"><code>methode</code></em> ]
[ WITH ( <em class="replaceable"><code>storage_parameter</code></em> [= <em class="replaceable"><code>value</code></em>] [, ... ] ) | WITHOUT OIDS ]
[ ON COMMIT { PRESERVE ROWS | DELETE ROWS | DROP } ]
[ TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em> ]

CREATE [ [ GLOBAL | LOCAL ] { TEMPORARY | TEMP } | UNLOGGED ] TABLE [ IF NOT EXISTS ] <em class="replaceable"><code>table_name</code></em>
    PARTITION OF <em class="replaceable"><code>parent_table</code></em> [ (
  { <em class="replaceable"><code>nom_colonne</code></em> [ WITH OPTIONS ] [ <em class="replaceable"><code>contrainte_colonne</code></em> [ ... ] ]
    | <em class="replaceable"><code>table_constraint</code></em> }
    [, ... ]
) ] { FOR VALUES <em class="replaceable"><code>spec_limites_partition</code></em> | DEFAULT }
[ PARTITION BY { RANGE | LIST } ( { <em class="replaceable"><code>nom_colonne</code></em> | ( <em class="replaceable"><code>expression</code></em> ) } [ COLLATE <em class="replaceable"><code>collation</code></em> ] [ <em class="replaceable"><code>opclass</code></em> ] [, ... ] ) ]
[ USING <em class="replaceable"><code>methode</code></em> ]
[ WITH ( <em class="replaceable"><code>parametre_stockage</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] ) | WITHOUT OIDS ]
[ ON COMMIT { PRESERVE ROWS | DELETE ROWS | DROP } ]
[ TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em> ]

<span class="phrase">où <em class="replaceable"><code>contrainte_colonne</code></em>
peut être :</span>

[ CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> ]
{ NOT NULL [ NO INHERIT ]  |
  NULL |
  CHECK ( <em class="replaceable"><code>expression</code></em> ) [ NO INHERIT ] |
  DEFAULT <em class="replaceable"><code>expression_par_défaut</code></em> |
  GENERATED ALWAYS AS ( <em class="replaceable"><code>expr_generation</code></em> ) [ STORED | VIRTUAL ] |
  GENERATED { ALWAYS | BY DEFAULT } AS IDENTITY [ ( <em class="replaceable"><code>options_sequence</code></em> ) ] |
  UNIQUE [ NULLS [ NOT ] DISTINCT ] <em class="replaceable"><code>paramètres_index</code></em> |
  PRIMARY KEY <em class="replaceable"><code>parametres_index</code></em> |
  EXCLUDE [ USING <em class="replaceable"><code>methode_index</code></em> ] ( <em class="replaceable"><code>élément_exclude</code></em> WITH <em class="replaceable"><code>opérateur</code></em> [, ... ] ) <em class="replaceable"><code>paramètres_index</code></em> [ WHERE ( <em class="replaceable"><code>prédicat</code></em> ) ] |
  REFERENCES <em class="replaceable"><code>table_reference</code></em> [ ( <em class="replaceable"><code>colonne_reference</code></em> ) ] [ MATCH FULL
| MATCH PARTIAL | MATCH SIMPLE ]
    [ ON DELETE <em class="replaceable"><code>action_referentielle</code></em> ] [ ON UPDATE <em class="replaceable"><code>action_referentielle</code></em> ] }
[ DEFERRABLE | NOT DEFERRABLE ] [ INITIALLY DEFERRED | INITIALLY IMMEDIATE ] [ ENFORCED | NOT ENFORCED ]

<span class="phrase">et <em class="replaceable"><code>option_like</code></em> peut
valoir :</span>

{ INCLUDING | EXCLUDING } { COMMENTS | COMPRESSION | CONSTRAINTS | DEFAULTS | GENERATED | IDENTITY | INDEXES | STATISTICS | STORAGE | ALL }

<span class="phrase">and <em class="replaceable"><code>spec_limites_partition</code></em> is:</span>

IN ( <em class="replaceable"><code>expr_limite_partition</code></em> [, ...] ) |
FROM ( { <em class="replaceable"><code>expr_limite_partition</code></em> | MINVALUE | MAXVALUE } [, ...] )
  TO ( { <em class="replaceable"><code>expr_limite_partition</code></em> | MINVALUE | MAXVALUE } [, ...] ) |
WITH ( MODULUS <em class="replaceable"><code>litéral_numérique</code></em>, REMAINDER <em class="replaceable"><code>litéral_numérique</code></em> )

<span class="phrase">et <em class="replaceable"><code>contrainte_table</code></em> :</span>

[ CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> ]
{ CHECK ( <em class="replaceable"><code>expression</code></em> ) [ NO INHERIT ] |
  NOT NULL <em class="replaceable"><code>nom_colonne</code></em> [ NO INHERIT ] |
  UNIQUE [ NULLS [ NOT ] DISTINCT ] ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] [, <em class="replaceable"><code>nom_colonne</code></em> WITHOUT OVERLAPS ] ) <em class="replaceable"><code>index_parameters</code></em> |
  PRIMARY KEY ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] [, <em class="replaceable"><code>nom_colonne</code></em> WITHOUT OVERLAPS ] ) <em class="replaceable"><code>index_parameters</code></em> |
  EXCLUDE [ USING <em class="replaceable"><code>méthode_index</code></em> ] ( <em class="replaceable"><code>élément_exclude</code></em> WITH <em class="replaceable"><code>opérateur</code></em> [, ... ] ) <em class="replaceable"><code>paramètres_index</code></em> [ WHERE ( <em class="replaceable"><code>prédicate</code></em> ) ] |
  FOREIGN KEY ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] [, PERIOD <em class="replaceable"><code>nom_colonne</code></em> ] ) REFERENCES <em class="replaceable"><code>tableref</code></em> [ ( <em class="replaceable"><code>colonneref</code></em> [, ... ] [, PERIOD <em class="replaceable"><code>colonneref</code></em> ] ) ]
<em class="replaceable"><code>colonne_reference</code></em> [, ... ] ) ]
    [ MATCH FULL | MATCH PARTIAL | MATCH SIMPLE ] [ ON DELETE <em class="replaceable"><code>action_referentielle</code></em> ] [ ON UPDATE <em class="replaceable"><code>action_referentielle</code></em> ] }
[ DEFERRABLE | NOT DEFERRABLE ] [ INITIALLY DEFERRED | INITIALLY IMMEDIATE ] [ ENFORCED | NOT ENFORCED ]

Les <em class="replaceable"><code>paramètres_index</code></em> dans les
contraintes <code class="literal">UNIQUE</code>, <code class="literal">PRIMARY KEY</code> et
<code class="literal">EXCLUDE</code> sont :

[ INCLUDE ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] ) ]
[ WITH ( <em class="replaceable"><code>paramètre_stockage</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] ) ]
[ USING INDEX TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em> ]

<span class="phrase"><em class="replaceable"><code>élément_exclude</code></em> dans une
contrainte <code class="literal">EXCLUDE</code> peut valoir :</span>

{ <em class="replaceable"><code>nom_colonne</code></em> | ( <em class="replaceable"><code>expression</code></em> ) } [ COLLATE <em class="replaceable"><code>collation</code></em> ] [ <em class="replaceable"><code>opclass</code></em> [ ( <em class="replaceable"><code>parametre_opclass</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] ) ] ] [ ASC | DESC ] [ NULLS { FIRST | LAST } ]

<span class="phrase"><em class="replaceable"><code>referential_action</code></em>dans une contrainte <code class="literal">FOREIGN KEY</code>/<code class="literal">REFERENCES</code> vaut :</span>

{ NO ACTION | RESTRICT | CASCADE | SET NULL [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] ) ] | SET DEFAULT [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] ) ] }
  </pre></div>

## Description { id="SQL-CREATETABLE-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">CREATE TABLE</code> crée une nouvelle table initialement vide
   dans la base de données courante. La table appartient à
   l'utilisateur qui exécute cette commande.
  </p><p>
   Si un nom de schéma est donné (par exemple, <code class="literal">CREATE TABLE monschema.matable ...</code>),
   alors la table est créée dans le schéma spécifié.
   Dans le cas contraire, elle est créée dans le schéma courant. Les tables temporaires existent
   dans un schéma spécial, il n'est donc pas nécessaire de fournir un nom de schéma
   lors de la création d'une table temporaire. Le nom de la table doit être distinct
   du nom des autres relations (table, séquence, index, vue, vue matérialisée ou table distante)
   dans le même schéma.
  </p><p>
   <code class="command">CREATE TABLE</code> crée aussi automatiquement un type de
   données qui représente le type composé correspondant à une ligne de la
   table. Ainsi, les tables doivent avoir un nom distinct de tout type de
   données du même schéma.
  </p><p>
   Les clauses de contrainte optionnelles précisent les contraintes (ou
   tests) que les nouvelles lignes ou les lignes mises à jour doivent satisfaire
   pour qu'une opération d'insertion ou de mise à jour réussisse. Une contrainte
   est un objet SQL qui aide à définir l'ensemble des valeurs valides de
   différentes façons.
  </p><p>
   Il existe deux façons de définir des contraintes : celles
   de table et celles de colonnes. Une contrainte de colonne fait partie
   de la définition de la colonne. Une définition de contrainte
   de tables n'est pas liée à une colonne particulière et peut englober plusieurs
   colonnes. Chaque contrainte de colonne peut être écrite comme une
   contrainte de table ; une contrainte de colonne n'est qu'un outil
   de notation utilisé lorsque la contrainte n'affecte qu'une colonne.
  </p><p>
   Pour pouvoir créer une table, vous devez avoir le droit
   <code class="literal">USAGE</code> sur les types de chaque colonne ou sur le type
   indiqué dans la clause <code class="literal">OF</code>.
  </p></div>

## Paramètres { id="id-1.9.3.85.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="SQL-CREATETABLE-TEMPORARY"><span class="term"><code class="literal">TEMPORARY</code> ou <code class="literal">TEMP</code></span> <a href="#SQL-CREATETABLE-TEMPORARY" class="id_link">#</a></dt><dd><p>
      La table est temporaire. Les tables temporaires sont automatiquement
      supprimées à la fin d'une session ou, optionnellement, à la fin de la
      transaction en cours (voir <code class="command">ON COMMIT</code> ci-dessous). Le
      paramètre search_path par défaut inclut tout d'abord le schéma
      temporaire et donc les tables permanentes existantes nommées de façon
      identiques ne sont pas choisies pour les nouveaux plans tant que la
      table temporaire existe sauf s'il y est fait référence par leur nom
      qualifié du schéma. Tous les index créés sur une table temporaire sont
      automatiquement temporaires.
     </p><p>
      Le <a class="link" href="routine-vacuuming.html#AUTOVACUUM" title="24.1.6. Le démon auto-vacuum">démon autovacuum</a> ne peut pas
      accéder et, du coup, ne peut pas exécuter un VACUUM ou un ANALYZE sur
      les tables temporaires. Pour cette raison, les opérations VACUUM et
      ANALYZE doivent être traitées via des commandes SQL de session. Par
      exemple, si une table temporaire doit être utilisée dans des requêtes
      complexes, il est raisonnable d'exécuter <code class="command">ANALYZE</code> sur
      la table temporaire après qu'elle ait été peuplée.
     </p><p>
      On peut éventuellement écrire <code class="literal">GLOBAL</code> ou <code class="literal">LOCAL</code>
      avant <code class="literal">TEMPORARY</code> ou <code class="literal">TEMP</code>. Cela
      ne fait pas de différence dans <span class="productname">PostgreSQL</span> (cf.
      Cela ne fait actuellement pas de différence dans <span class="productname">PostgreSQL</span>
      et est obsolète ; voir <a class="xref" href="sql-createtable.html#SQL-CREATETABLE-COMPATIBILITY" title="Compatibilité">Compatibilité</a>).
     </p></dd><dt id="SQL-CREATETABLE-UNLOGGED"><span class="term"><code class="literal">UNLOGGED</code></span> <a href="#SQL-CREATETABLE-UNLOGGED" class="id_link">#</a></dt><dd><p>
      Si spécifié, la table est créée en tant que table non tracée. Les données
      écrites dans ce type de table ne sont pas écrites dans les journaux de
      transactions (voir <a class="xref" href="wal.html" title="Chapitre 28. Fiabilité et journaux de transaction">Chapitre 28</a>), ce qui les rend
      considérablement plus rapides que les tables ordinaires. Néanmoins,
      elles ne sont pas sûres en cas d'arrêt brutal : une table non tracée
      est automatiquement vidée après un arrêt brutal. Le contenu d'une table
      non tracée n'est pas répliqué vers les serveurs en attente. Tout index
      créé sur une table non tracée est aussi automatiquement non tracé.
     </p><p>
      Si c'est indiqué, toute séquence créée avec une table non journalisée
      (pour une colonne d'identité ou pour une colonne de type <code class="literal">serial</code>)
      est aussi créée en tant que non journalisée.
     </p><p>
      This form is not supported for partitioned tables.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-IF-NOT-EXISTS"><span class="term"><code class="literal">IF NOT EXISTS</code></span> <a href="#SQL-CREATETABLE-PARMS-IF-NOT-EXISTS" class="id_link">#</a></dt><dd><p>
      N'affiche pas d'erreur si une relation de même nom existe déjà. Un
      message de niveau notice est retourné dans ce cas. Notez qu'il n'existe
      aucune garantie que la relation existante ressemble à celle qui devait
      être créée..
     </p></dd><dt id="SQL-CREATETABLE-PARMS-TABLE-NAME"><span class="term"><em class="replaceable"><code>nom_table</code></em></span> <a href="#SQL-CREATETABLE-PARMS-TABLE-NAME" class="id_link">#</a></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de la table à créer.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-TYPE-NAME"><span class="term"><code class="literal">OF <em class="replaceable"><code>nom_type</code></em></code></span> <a href="#SQL-CREATETABLE-PARMS-TYPE-NAME" class="id_link">#</a></dt><dd><p>
      Creates a <em class="firstterm">typed table</em>, which takes its
      structure from the specified stand-alone composite type (that is,
      one created using <a class="xref" href="sql-createtype.html" title="CREATE TYPE"><span class="refentrytitle">CREATE TYPE</span></a>) though it still
      produces a new composite type as well.  The table will have a
      dependency on the referenced type, meaning that cascaded alter and
      drop actions on that type will propagate to the table.
     </p><p>
      A typed table always has the same column names and data types as the
      type it is derived from, so you cannot specify additional columns.
      But the <code class="literal">CREATE TABLE</code> command can add defaults
      and constraints to the table, as well as specify storage parameters.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-COLUMN-NAME"><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span> <a href="#SQL-CREATETABLE-PARMS-COLUMN-NAME" class="id_link">#</a></dt><dd><p>
      Le nom d'une colonne de la nouvelle table.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-DATA-TYPE"><span class="term"><em class="replaceable"><code>type_données</code></em></span> <a href="#SQL-CREATETABLE-PARMS-DATA-TYPE" class="id_link">#</a></dt><dd><p>
      Le type de données de la colonne. Cela peut inclure des spécificateurs
      de tableaux. Pour plus d'informations sur les types de données supportés
      par <span class="productname">PostgreSQL</span>, on se référera à <a class="xref" href="datatype.html" title="Chapitre 8. Types de données">Chapitre 8</a>.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-COLLATE"><span class="term"><code class="literal">COLLATE <em class="replaceable"><code>collation</code></em></code></span> <a href="#SQL-CREATETABLE-PARMS-COLLATE" class="id_link">#</a></dt><dd><p>
      La clause <code class="literal">COLLATE</code> affecte un collationnement à une
      colonne (qui doit être d'un type de données collationnable). Sans
      information, le collationnement par défaut du type de données de la
      colonne est utilisé.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-STORAGE"><span class="term">
     <code class="literal">STORAGE { PLAIN | EXTERNAL | EXTENDED | MAIN | DEFAULT }</code>
     <a id="id-1.9.3.85.6.2.9.1.2" class="indexterm"></a>
    </span> <a href="#SQL-CREATETABLE-PARMS-STORAGE" class="id_link">#</a></dt><dd><p>
      Cette syntaxe permet de configurer le mode de stockage pour la colonne.
      Ceci contrôle si la colonne est contenue dans la table principale ou dans
      la table secondaire appelée <acronym class="acronym">TOAST</acronym>, et si les données
      doivent être compressées ou non. <code class="literal">PLAIN</code>
      doit être utilisé pour les valeurs à longueur fixe tels que
      <code class="type">integer</code> et est sur la table principale, non compressée.
      <code class="literal">MAIN</code> est utilisée pour placer la donnée sur la table
      principale, avec des données potentiellement compressées.
      <code class="literal">EXTERNAL</code> s'utilise pour un stockage externe, sans
      compression, alors que <code class="literal">EXTENDED</code> est pour un
      stockage externe avec compression.
      Écrire <code class="literal">DEFAULT</code> configure le mode de stockage au mode
      par défaut pour le type de données de la colonne.
      <code class="literal">EXTENDED</code> est la valeur par défaut pour la plupart des
      types de données qui acceptent un stockage non-<code class="literal">PLAIN</code>.
      L'utilisation d'<code class="literal">EXTERNAL</code> rend plus rapide les opérations
      sur les sous-chaînes de valeurs <code class="type">text</code> et <code class="type">bytea</code> 
      particulièrement grosses, mais avec un espace de stockage accru.
      Voir <a class="xref" href="storage-toast.html" title="66.2. TOAST">Section 66.2</a> pour plus d'informations.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-COMPRESSION"><span class="term"><code class="literal">COMPRESSION <em class="replaceable"><code>méthode_compression</code></em></code></span> <a href="#SQL-CREATETABLE-PARMS-COMPRESSION" class="id_link">#</a></dt><dd><p>
      La clause <code class="literal">COMPRESSION</code> configure la méthode de
      compression pour la colonne. La compression est supportée uniquement
      pour les types de données de taille variable, et est utilisée
      uniquement quand le mode de stockage de la colonne est
      <code class="literal">main</code> ou <code class="literal">extended</code>.(voir <a class="xref" href="sql-altertable.html" title="ALTER TABLE"><span class="refentrytitle">ALTER TABLE</span></a> pour des informations sur les modes de
      stockage des colonnes.) Configurer cette propriété sur une table
      partitionnée n'a pas d'effet direct car de telles tables n'ont pas de
      stockage propre, mais la valeur configurée sera héritée par les
      nouvelles partitions. Les méthodes de compression supportées sont
      <code class="literal">pglz</code> et <code class="literal">lz4</code>.
      (<code class="literal">lz4</code> est disponible seulement si
      <code class="option">--with-lz4</code> a été utilisé lors de la compilation de
      <span class="productname">PostgreSQL</span>.) De plus, <em class="replaceable"><code>méthode_compression</code></em> peut valoir
      <code class="literal">default</code> pour indiquer explicitement le comportement
      par défaut, qui est de consulter la configuration du paramètre <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TOAST-COMPRESSION">default_toast_compression</a> au moment de l'insertion des
      données pour déterminer la méthode à utiliser.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-INHERITS"><span class="term"><code class="literal">INHERITS ( <em class="replaceable"><code>table_parent</code></em> [, ... ])</code></span> <a href="#SQL-CREATETABLE-PARMS-INHERITS" class="id_link">#</a></dt><dd><p>
      La clause optionnelle <code class="literal">INHERITS</code> indique une liste de
      tables dont les colonnes sont automatiquement héritées par la nouvelle
      table. Les tables parents peuvent être des tables standards ou des
      tables distantes.
     </p><p>
      L'utilisation d'<code class="literal">INHERITS</code> crée une relation
      persistante entre la nouvelle table enfant et sa table parent. Les
      modifications de schéma du(des) parent(s) se propagent normalement aux
      enfants et, par défaut, les données de la table enfant sont incluses
      dans les parcours de(s) parent(s).
     </p><p>
      Si un même nom de colonne existe dans plusieurs tables parentes, une
      erreur est rapportée, à moins que les types de données des colonnes ne
      correspondent dans toutes les tables parentes. S'il n'y a pas de
      conflit, alors les colonnes dupliquées sont assemblées pour former une
      seule colonne dans la nouvelle table. Si la liste des noms de colonnes
      de la nouvelle table contient un nom de colonne hérité, le type de
      données doit correspondre à celui des colonnes héritées et les
      définitions des colonnes sont fusionnées. Si la nouvelle table spécifie
      explicitement une valeur par défaut pour la colonne, cette valeur
      surcharge toute valeur par défaut héritée. Dans le cas contraire, les
      parents qui spécifient une valeur par défaut doivent tous spécifier la
      même, sans quoi une erreur est rapportée.
     </p><p>
      Les contraintes <code class="literal">CHECK</code> sont fusionnées, dans les
      grandes lignes, de la même façon que les colonnes : si des tables
      parentes multiples et/ou la nouvelle définition de table contient des
      contraintes <code class="literal">CHECK</code> de même nom, ces contraintes
      doivent toutes avoir la même expression de vérification, ou une erreur
      sera retournée. Les contraintes qui ont le même nom et la même
      expression seront fusionnées en une seule. Une contrainte marquée
      <code class="literal">NO INHERIT</code> dans une table parent ne sera pas prise en
      compte. Notez qu'une contrainte <code class="literal">CHECK</code> non nommée dans
      la nouvelle table ne sera jamais fusionnée puisqu'un nom unique lui sera
      toujours affecté.
     </p><p>
      Les paramètres <code class="literal">STORAGE</code> de la colonne sont aussi
      copiés des tables parents.
     </p><p>
      Si une colonne de la table parente est une colonne d'identité, cette
      propriété n'est pas héritée.  Une colone dans la table enfant peut être
      déclarée comme colonne d'identité si l'on veut.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-PARTITION-BY"><span class="term"><code class="literal">PARTITION BY { RANGE | LIST | HASH } ( { <em class="replaceable"><code>nom_colonne</code></em> | ( <em class="replaceable"><code>expression</code></em> ) } [ <em class="replaceable"><code>opclass</code></em> ] [, ...] ) </code></span> <a href="#SQL-CREATETABLE-PARMS-PARTITION-BY" class="id_link">#</a></dt><dd><p>
      La clause facultative <code class="literal">PARTITION BY</code> spécifie une
      statégie pour partitionner la table.  La table ainsi crée est appelée
      table <em class="firstterm">partitionnée</em>.  La liste de colonnes ou
      d'expressions entre parenthèses forme la <em class="firstterm">clé de
       partitionnement</em> de la table.  Quand un partitionnement par
      intervalle ou hachage est utilisé, la clé de partitionnement peut
      inclure de multiples colonnes ou expressions (jusqu'à 32, mais cette
      limite peut être modifiée lors de la compilation de
      <span class="productname">PostgreSQL</span>.), mais pour le partitionnement
      par liste, la clé de partitionnement doit être constituée d'une seule
      colonne ou expression.
     </p><p>
      Les partitionnements par intervalle ou par liste nécessitent une
      classe d'opérateurs btree, alors que le partitionnement par hachage
      exige une classe d'opérateurs hash. Si aucune classe d'opérateurs n'est
      précisée explicitement, la classe d'opérateurs par défaut du type
      approprié sera utilisée ; si aucune classe d'opérateurs n'existe,
      une erreur sera levée. Si le partitionnement par hachage est utilisé,
      la classe d'opérateurs utilisée doit implémenter la fonction
      de support 2 (voir <a class="xref" href="xindex.html#XINDEX-SUPPORT" title="36.16.3. Routines d'appui des méthodes d'indexation">Section 36.16.3</a> pour les détails).
     </p><p>
      Une table partitionnée est divisée en sous tables (appelées partitions),
      qui sont créées en utilisant des commandes <code class="literal">CREATE
       TABLE</code> séparées.  La table partitionnée est elle-même vide.
      Une ligne de données insérée dans la table est redirigée vers une
      partition en fonction de la valeur des colonnes ou expressions de la clé
      de partitionnement.  S'il n'existe pas de partition correspondant aux
      valeurs de la nouvelle ligne, une erreur sera levée.
     </p><p>
      Voir <a class="xref" href="ddl-partitioning.html" title="5.12. Partitionnement de tables">Section 5.12</a> pour plus de détails sur le
      partitionnement des tables.
     </p></dd><dt id="SQL-CREATETABLE-PARTITION"><span class="term"><code class="literal">PARTITION OF <em class="replaceable"><code>table_parent</code></em> { FOR VALUES <em class="replaceable"><code>spec_limites_partition</code></em> | DEFAULT }</code></span> <a href="#SQL-CREATETABLE-PARTITION" class="id_link">#</a></dt><dd><p>
      Crée la table comme une <em class="firstterm">partition</em> de la table
      parente spécifiée. La table peut être créée, soit comme une partition
      pour des valeurs spécifiques avec <code class="literal">FOR VALUES</code>, soit
      comme la partition par défaut avec <code class="literal">DEFAULT</code>. Tout
      index, toute contrainte et tout trigger de niveau ligne défini par
      l'utilisateur existant dans la table parent est clonée sur la nouvelle
      partition.
     </p><p>
      Le paramètre <em class="replaceable"><code>spec_limites_partition</code></em> doit correspondre
      à la méthode et à la clé de partitionnement de la table parent, et ne
      doit pas déborder sur toute partition existante du parent. La forme avec
      <code class="literal">IN</code> est utilisée pour le partitionnement de liste,
      la forme avec <code class="literal">FROM</code> et <code class="literal">TO</code> est
      utilisée pour le partitionnement par intervalles, et la forme avec
      <code class="literal">WITH</code> est utilisée pour le partitionnement par hachage.
     </p><p>
      <em class="replaceable"><code>expr_limite_partition</code></em> peut
      être n'importe quelle expression sans variable (les sous-requêtes, fonctions
      de fenêtrage, fonctions d'aggrégation ou toute fonction renvoyant une
      relation ne sont pas autorisées). Son type de donnée doit être le même
      que celui de la clé de partitionnement. L'expression étant évaluée une
      seule fois, au moment de la création de la table, il est possible d'utiliser
      des expressions volatiles comme <code class="literal"><code class="function">CURRENT_TIMESTAMP</code>
      </code>.
     </p><p>
      Lors de la création d'une partition en liste, <code class="literal">NULL</code>
      peut être indiquer pour signifier que la partition permet à la colonne
      de clé de partitionnement d'être NULL. Néanmoins, il ne peut y avoir
      plus d'une partition de ce type pour une table parent donnée.
      <code class="literal">NULL</code> n'est pas accepté pour les partitions par
      intervalle.
     </p><p>
      Lorsqu'une partition de type intervalle est créée, la borne inférieure
      spécifiée avec <code class="literal">FROM</code> est une borne inclusive, alors
      que la borne supérieure spécifiée avec <code class="literal">TO</code> est une
      borne exclusive.  C'est-à-dire que les valeurs spécifiées dans la liste
      <code class="literal">FROM</code> sont des valeurs valides des colonnes
      correspondantes de la clé de partitionnement pour cette partition, alors
      que celles dans la liste <code class="literal">TO</code> ne le sont pas. Notez que
      ceci doit être compris suivant les règles de la comparaison de lignes
      (<a class="xref" href="functions-comparisons.html#ROW-WISE-COMPARISON" title="9.25.5. Comparaison de constructeur de lignes">Section 9.25.5</a>). Par exemple, étant donné
      <code class="literal">PARTITION BY RANGE (x,y)</code>, une limite de partition
      <code class="literal">FROM (1, 2) TO (3, 4)</code> permet <code class="literal">x=1</code>
      pour tout <code class="literal">y&gt;=2</code>, <code class="literal">x=2</code> avec tout
      <code class="literal">y</code> non NULL, et <code class="literal">x=3</code> avec tout
      <code class="literal">y&lt;4</code>.
     </p><p>
      Les valeurs spéciales <code class="literal">MINVALUE</code> et
      <code class="literal">MAXVALUE</code> peuvent être utilisées lors de la création
      d'une partition par intervalles pour indiquer qu'il n'y a pas de limite
      basse ou haute sur la valeur de la colonne. Par exemple, une partition
      définie comme utilisant <code class="literal">FROM (MINVALUE) TO (10)</code>
      accepte toutes les valeurs inférieures à 10, et une partition définie en
      utilisant <code class="literal">FROM (10) TO (MAXVALUE)</code> accepte toutes les
      valeurs supérieures ou égales à 10.
     </p><p>
      Lors de la création d'une partition par intervalles impliquant plus d'une
      colonne, il est aussi sensé d'utiliser <code class="literal">MAXVALUE</code> comme
      élément de la limite basse et <code class="literal">MINVALUE</code> comme élément
      de limite haute. Par exemple, une partition définie en utilisant
      <code class="literal">FROM (0, MAXVALUE) TO (10, MAXVALUE)</code> accepte toute
      ligne où la première colonne de la clé de partitionnement est supérieure
      à zéro et inférieure ou égale à dix. De la même façon, une partition
      définie en utilisant <code class="literal">FROM ('a', MINVALUE) TO ('b',
       MINVALUE)</code> accepte toute ligne où la première colonne de la clé
      de partitionnement commence avec la lettre a.
     </p><p>
      Notez que si <code class="literal">MINVALUE</code> ou <code class="literal">MAXVALUE</code>
      est utilisé pour une colonne d'une limite de partitionnement, la même
      valeur doit être utilisée pour toutes les colonnes suivantes. Par
      exemple, <code class="literal">(10, MINVALUE, 0)</code> n'est pas une limite
      valide. Vous devriez écrire <code class="literal">(10, MINVALUE, MINVALUE)</code>.
     </p><p>
      De plus, notez que certains types d'éléments, tels que
      <code class="literal">timestamp</code>, ont une notion d'infinité, qui est
      simplement une autre valeur qui peut être enregistré. Ceci est différent
      de <code class="literal">MINVALUE</code> et <code class="literal">MAXVALUE</code>, qui ne
      sont pas de vraies valeurs pouvant être enregistrées, mais plutôt une
      façon de dire que la valeur est sans limite. <code class="literal">MAXVALUE</code>
      peut être vu comme étant supérieur à toute autre valeur, ceci incluant
      infinity et <code class="literal">MINVALUE</code> comme étant inférieure à toute
      autre valeur, ceci incluant moins infinity. De ce fait, l'intervalle
      <code class="literal">FROM ('infinity') TO (MAXVALUE)</code> n'est pas un
      intervalle vide. Il autorise le stockage d'une seule valeur  -- 
      "infinity".
     </p><p>
      Quand une partition par liste de valeurs est créée,
      <code class="literal">NULL</code> peut être spécifié pour dire que la partition
      autorise la colonne de la clé de partitionnement à être NULL.  Cepdnant,
      il ne peut pas y avoir plus d'une partition par liste de ce type pour une
      même table parente.  <code class="literal">NULL</code> ne peut pas être utilisé
      pour les partitions par intervalles.
     </p><p>
      Si <code class="literal">DEFAULT</code> est spécifié, la table sera créée comme la
      partition par défaut de la table parente. Celle option n'est pas
      disponible pour les tables partitionnées par hachage. Une clé de
      partition qui ne passe dans aucune autre partition de la table parente
      sera orientée vers la partition par défaut.
     </p><p>
      Si une table possède une partition <code class="literal">DEFAULT</code> et qu'on
      lui ajoute une nouvelle partition, la partition par défaut
      doit être parcourue pour vérifier qu'elle ne contient aucune ligne
      qui appartient normalement à la nouvelle partition. Si la partition par
      défaut contient un grand nombre de lignes, cela peut être long. Ce
      parcours peut être évité si la partition par défaut est une table
      étrangère ou possède une contrainte prouvant qu'elle ne peut contenir
      des lignes qui devraient appartenir à la nouvelle partition.
     </p><p>
      À la création d'une partition par hachage, un diviseur et un reste doivent
      être spécifiés.
      Le diviseur doit être un entier positif, et le reste un entier non
      négatif inférieur au diviseur. Typiquement, au début de la mise en place
      d'un partitionnement par hachage, vous devrez choisir un diviseur égal au
      nombre de partitions et assigner à chaque table le même diviseur et un reste
      différent (voir les exemples plus bas).
      Cependant, il n'est pas obligatoire que chaque partition ait le même
      diviseur, juste que chaque diviseur apparaissant dans une table
      partitionnée par hachage soit un facteur du diviseur immédiatement
      supérieur. Cela permet d'augmenter le nombre de partitions de manière
      incrémentale sans avoir besoin de déplacer toutes les données d'un coup.
      Par exemple, supposons que vous ayez une table partitionnée par hachage
      avec 8 partitions, toutes de diviseur 8, mais que vous trouvez qu'il faille
      augmenter le nombre de partitions à 16. Vous pouvez détacher une des
      partitions de diviseur 8, créer deux nouvelles partitions de diviseur 16
      couvrant la même partie de l'espace des clés (une avec un reste égal
      au reste de la partition détachée, l'autre avec un reste de cette valeur
      plus 8), et les peupler avec les données. Vous pouvez répéter ceci  -- 
      peut-être plus tard  --  pour chaque partition de diviseur 8 jusqu'à ce
      qu'il n'y en ait plus. Bien que cela implique de grands mouvements de
      données à chaque étape, c'est toujours mieux qu'avoir à créer toute une
      nouvelle table et d'avoir à déplacer toutes les données en une seule fois.
     </p><p>
      Une partition doit avoir les mêmes noms de colonne et types de données
      que la table partitionnée à laquelle elle appartient. Toute modification
      du type ou du nom d'une colonne d'une table partitionnée sera
      automatiquement propagée à toutes les partitions. Les contraintes de
      type <code class="literal">CHECK</code> seront automatiquement héritées pour
      chaque partition, mais il est possible de définir des contraintes de
      type <code class="literal">CHECK</code> supplémentaires sur certaines partitions.
      Si une contrainte sur une partition porte le même nom qu'une contrainte
      ajoutée sur la table mère, elle sera fusionnée avec la contrainte de la
      table parent. Il est possible de définir des valeurs par défaut
      différentes pour chaque partition. Notez que la valeur par défaut d'une
      partition ne s'applique pas quand l'insertion de la ligne se fait via la
      table partitionnée.
     </p><p>
      Les lignes insérées dans une table partitionnées seront automatiquement
      redirigées vers la bonne partition.  Si aucune des partitions existantes
      ne convient, une erreur sera levée.
     </p><p>
      Les opérations telles que <code class="command">TRUNCATE</code> qui n'affectent normalement une table
      ainsi que tous ses enfants hérités seront cascadées sur toutes les
      partitions, mais peuvent aussi être effectuées sur une partition
      individuelle.
     </p><p>
      Notez que créer une partition en utilisant <code class="literal">PARTITION OF</code>
      nécessite de prendre un verrou <code class="literal">ACCESS EXCLUSIVE</code> sur la
      table partitionnée parente. De même, supprimer une partition avec
      <code class="command">DROP TABLE</code> nécessite de prendre un verrou
      <code class="literal">ACCESS EXCLUSIVE</code> sur la table parente. Il est possible
      d'utiliser <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE
      ATTACH/DETACH PARTITION</code></a> pour réaliser ces opérations avec
      un verrou plus faible, réduisant ainsi les interférences avec les
      opérations concurrentes sur la table partitionnée.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-LIKE"><span class="term"><code class="literal">LIKE <em class="replaceable"><code>table_source</code></em> [ <em class="replaceable"><code>option_like</code></em> ... ]</code></span> <a href="#SQL-CREATETABLE-PARMS-LIKE" class="id_link">#</a></dt><dd><p>
      La clause <code class="literal">LIKE</code> spécifie une table à partir de laquelle
      la nouvelle table copie automatiquement tous les noms de colonnes, leur
      types de données et les contraintes non NULL.
     </p><p>
      Contrairement à <code class="literal">INHERITS</code>, la nouvelle table et la
      table originale sont complètement découplées à la fin de la création.
      Les modifications sur la table originale ne sont pas appliquées à la
      nouvelle table et les données de la
      nouvelle table sont pas prises en compte lors du parcours de l'ancienne table.
     </p><p>
      De plus, contrairement à <code class="literal">INHERITS</code>, les
      colonnes et les contraintes copiées par <code class="literal">LIKE</code> ne sont
      pas assemblées avec des colonnes et des contraintes nommées de façon
      similaire. Si le même nom est indiqué explicitement ou dans une autre
      clause <code class="literal">LIKE</code>, une erreur est rapportée.
     </p><p>
      La clause facultative <em class="replaceable"><code>like_option</code></em> permet
      de spécifier quelle propriété supplémentaire de la table originale
      doit être copiée. Spécifier <code class="literal">INCLUDING</code> copie la propriété,
      spécifier <code class="literal">EXCLUDING</code> ne copie pas la propriété.
      <code class="literal">EXCLUDING</code> est la valeur par défaut. Si plusieurs clauses
      <code class="literal">INCLUDING</code> et <code class="literal">EXCLUDING</code> sont indiquées
      pour le même type d'objet, la dernière clause est utilisée. Les options
      disponibles sont :

      </p><div class="variablelist"><dl class="variablelist"><dt id="SQL-CREATETABLE-PARMS-LIKE-OPT-COMMENTS"><span class="term"><code class="literal">INCLUDING COMMENTS</code></span> <a href="#SQL-CREATETABLE-PARMS-LIKE-OPT-COMMENTS" class="id_link">#</a></dt><dd><p>
          Les commentaires sur les colonnes, contraintes de vérification,
          contraintes non NULL, index et statistiques étendues seront copiés.
          Le comportement par défaut exclue les commentaires, ce qui fait que
          les objets correspondants de la nouvelle table n'ont pas de
          commentaire.
         </p></dd><dt id="SQL-CREATETABLE-PARMS-LIKE-OPT-COMPRESSION"><span class="term"><code class="literal">INCLUDING COMPRESSION</code></span> <a href="#SQL-CREATETABLE-PARMS-LIKE-OPT-COMPRESSION" class="id_link">#</a></dt><dd><p>
          La méthode de compression des colonnes sera copiée. Le comportement
          par défaut est d'exclure les méthodes de compression, résultant en
          des colonnes ayant la méthode de compression par défaut.
         </p></dd><dt id="SQL-CREATETABLE-PARMS-LIKE-OPT-CONSTRAINTS"><span class="term"><code class="literal">INCLUDING CONSTRAINTS</code></span> <a href="#SQL-CREATETABLE-PARMS-LIKE-OPT-CONSTRAINTS" class="id_link">#</a></dt><dd><p>
          Les contraintes de type <code class="literal">CHECK</code> seront copiées.
          Aucune distinction ne sera faite entre les contraintes de colonnes
          et les contraintes de table. Tout contrainte de non nullité est
          systématiquement recopiée sur la nouvelle table.
         </p></dd><dt id="SQL-CREATETABLE-PARMS-LIKE-OPT-DEFAULTS"><span class="term"><code class="literal">INCLUDING DEFAULTS</code></span> <a href="#SQL-CREATETABLE-PARMS-LIKE-OPT-DEFAULTS" class="id_link">#</a></dt><dd><p>
          Les valeurs par défaut sur les colonnes seront recopiées
          dans la nouvelle table. Si cette clause n'est pas ajoutée, les
          valeurs par défaut ne sont pas recopiées, ce qui fait que les
          colonnes de la nouvelle table n'ont pas de valeur par défaut. Il
          est important de noter que copier une valeur par défaut qui fait appel
          à une fonction qui peut modifier la base de données, comme la fonction
          <code class="function">nextval</code>, peut créer un lien entre la table
          originale et les nouvelles tables.
         </p></dd><dt id="SQL-CREATETABLE-PARMS-LIKE-OPT-GENERATED"><span class="term"><code class="literal">INCLUDING GENERATED</code></span> <a href="#SQL-CREATETABLE-PARMS-LIKE-OPT-GENERATED" class="id_link">#</a></dt><dd><p>
          Any generation expressions as well as the stored/virtual choice of
          copied column definitions will be copied.  By default, new columns
          will be regular base columns.
         </p></dd><dt id="SQL-CREATETABLE-PARMS-LIKE-OPT-IDENTITY"><span class="term"><code class="literal">INCLUDING IDENTITY</code></span> <a href="#SQL-CREATETABLE-PARMS-LIKE-OPT-IDENTITY" class="id_link">#</a></dt><dd><p>
          Toute spécification d'une colonne d'identité sera copiée. Une nouvelle
          séquence est créée pour chaque colonne d'identité de la nouvelle table,
          séparément des séquences associées à la table d'origine.
         </p></dd><dt id="SQL-CREATETABLE-PARMS-LIKE-OPT-INDEXES"><span class="term"><code class="literal">INCLUDING INDEXES</code></span> <a href="#SQL-CREATETABLE-PARMS-LIKE-OPT-INDEXES" class="id_link">#</a></dt><dd><p>
          Les index, les contraintes de type <code class="literal">PRIMARY KEY</code>,
          <code class="literal">UNIQUE</code> et <code class="literal">EXCLUDE</code> de la table
          d'origine seront créés sur la nouvelle table. Les noms pour les
          nouveaux index et les nouvelles contraintes sont choisis automatiquement
          suivant des règles fixes, quel que soit leur nom sur
          la table d'origine. (Ce comportement permet d'éviter d'essayer de créer
          un index portant un nom déjà utilisé.)
         </p></dd><dt id="SQL-CREATETABLE-PARMS-LIKE-OPT-STATISTICS"><span class="term"><code class="literal">INCLUDING STATISTICS</code></span> <a href="#SQL-CREATETABLE-PARMS-LIKE-OPT-STATISTICS" class="id_link">#</a></dt><dd><p>
          Les statistiques étendues sont copiées sur la nouvelle table.
         </p></dd><dt id="SQL-CREATETABLE-PARMS-LIKE-OPT-STORAGE"><span class="term"><code class="literal">INCLUDING STORAGE</code></span> <a href="#SQL-CREATETABLE-PARMS-LIKE-OPT-STORAGE" class="id_link">#</a></dt><dd><p>
          Les spécifications de <code class="literal">STORAGE</code> sont copiées sur
          la nouvelle colonne. Le comportement par défaut exclue la clause de
          <code class="literal">STORAGE</code>, ce qui fait que, par défaut, les colonnes
          de la nouvelle table n'ont pas de définition particulière pour le stockage.
          Pour plus d'informations sur la clause <code class="literal">STORAGE</code>, voir
          <a class="xref" href="storage-toast.html" title="66.2. TOAST">Section 66.2</a>.
         </p></dd><dt id="SQL-CREATETABLE-PARMS-LIKE-OPT-ALL"><span class="term"><code class="literal">INCLUDING ALL</code></span> <a href="#SQL-CREATETABLE-PARMS-LIKE-OPT-ALL" class="id_link">#</a></dt><dd><p>
          <code class="literal">INCLUDING ALL</code> permet de sélectionner toutes les
          options individuelles ci-dessus d'un seul coup. (Il peut être utile
          d'ajouter des options individuelles <code class="literal">EXCLUDING</code> après
          une clause <code class="literal">INCLUDING ALL</code> pour sélectionner toutes
          les options sauf certaines.)
         </p></dd></dl></div><p>
     </p><p>
      La clause <code class="literal">LIKE</code> peut aussi être utilisée pour copier les
      définitions de colonne des vues, tables distantes et types composites. Les options
      inapplicables (comme <code class="literal">INCLUDING INDEXES</code> à partir d'une vue)
      sont ignorées.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-CONSTRAINT"><span class="term"><code class="literal">CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em></code></span> <a href="#SQL-CREATETABLE-PARMS-CONSTRAINT" class="id_link">#</a></dt><dd><p>
      Le nom optionnel d'une contrainte de colonne ou de table. Si la contrainte
      est violée, le nom de la contrainte est présente dans les messages d'erreur.
      Donc les noms de contraintes comme <code class="literal">col doit être positive</code>
      peut être utilisés pour communiquer des informations utiles aux applications
      clients. (Des doubles guillemets sont nécessaires pour indiquer les noms des
      contraintes qui contiennent des espaces.) Si un nom de contrainte n'est pas
      donné, le système en crée un.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-NOT-NULL"><span class="term"><code class="literal">NOT NULL [ NO INHERIT ] </code></span> <a href="#SQL-CREATETABLE-PARMS-NOT-NULL" class="id_link">#</a></dt><dd><p>
      Interdiction des valeurs NULL dans la colonne.
     </p><p>
      A constraint marked with <code class="literal">NO INHERIT</code> will not propagate to
      child tables.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-NULL"><span class="term"><code class="literal">NULL</code></span> <a href="#SQL-CREATETABLE-PARMS-NULL" class="id_link">#</a></dt><dd><p>
      Les valeurs NULL sont autorisées pour la colonne. Comportement par défaut.
     </p><p>
      Cette clause n'est fournie que pour des raisons de compatibilité avec les
      bases de données SQL non standard. Son utilisation n'est pas encouragée
      dans les nouvelles applications.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-CHECK"><span class="term"><code class="literal">CHECK ( <em class="replaceable"><code>expression</code></em> ) [ NO INHERIT ]</code></span> <a href="#SQL-CREATETABLE-PARMS-CHECK" class="id_link">#</a></dt><dd><p>
      La clause <code class="literal">CHECK</code> spécifie une expression de
      résultat booléen que les nouvelles lignes ou celles mises à jour
      doivent satisfaire pour qu'une opération d'insertion ou de mise à jour
      réussisse. Les expressions de résultat TRUE ou UNKNOWN réussissent.
      Si une des lignes de l'opération d'insertion ou de mise à jour produit un résultat
      FALSE, une exception est levée et la base de données n'est pas modifiée.
      Une contrainte de vérification sur une colonne ne fait référence qu'à la valeur de la colonne
      tandis qu'une contrainte sur la table fait référence à plusieurs colonnes.
     </p><p>
      Actuellement, les expressions <code class="literal">CHECK</code> ne peuvent ni
      contenir des sous-requêtes ni faire référence à des variables autres que les
      colonnes de la ligne courante (voir <a class="xref" href="ddl-constraints.html#DDL-CONSTRAINTS-CHECK-CONSTRAINTS" title="5.5.1. Contraintes de vérification">Section 5.5.1</a>). La colonne système <code class="literal">tableoid</code>
      peut être référencé contrairement aux autres colonnes systèmes.
     </p><p>
      Une contrainte marquée <code class="literal">NO INHERIT</code> ne sera pas propagée
      aux tables filles.
     </p><p>
      Quand une table a plusieurs contraintes <code class="literal">CHECK</code>, elles
      seront testées pour chaque ligne dans l'ordre alphabétique de leur nom,
      après la vérification des contraintes <code class="literal">NOT NULL</code>. (Les
      versions de <span class="productname">PostgreSQL</span> antérieures à la 9.5
      ne respectaient pas d'ordre de déclenchement particulier pour les
      contraintes <code class="literal">CHECK</code>.)
     </p></dd><dt id="SQL-CREATETABLE-PARMS-DEFAULT"><span class="term"><code class="literal">DEFAULT
      <em class="replaceable"><code>expression_par_défaut</code></em></code></span> <a href="#SQL-CREATETABLE-PARMS-DEFAULT" class="id_link">#</a></dt><dd><p>
      La clause <code class="literal">DEFAULT</code>, apparaissant dans la définition
      d'une colonne, permet de lui affecter une valeur par défaut. La valeur est une
      expression libre de variable (en particulier, les références croisées aux
      autres colonnes de la table courante ne sont pas autorisées). Les
      sous-requêtes ne sont pas autorisées non plus. Le type de données de
      l'expression par défaut doit correspondre au type de données de la
      colonne.
     </p><p>
      L'expression par défaut est utilisée dans les opérations d'insertion
      qui ne spécifient pas de valeur pour la colonne. S'il n'y a pas de valeur
      par défaut pour une colonne, elle est NULL.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-GENERATED-STORED"><span class="term"><code class="literal">GENERATED ALWAYS AS ( <em class="replaceable"><code>generation_expr</code></em> ) [ STORED | VIRTUAL ]</code><a id="id-1.9.3.85.6.2.20.1.2" class="indexterm"></a></span> <a href="#SQL-CREATETABLE-PARMS-GENERATED-STORED" class="id_link">#</a></dt><dd><p>
      Cette clause crée la colonne comme une <em class="firstterm">colonne générée</em>.
      La colonne n'est pas accessible en écriture. À la lecture de cette
      colonne, l'expression spécifiée calculée sera renvoyée.
     </p><p>
      Lorsque <code class="literal">VIRTUAL</code> est spécifié, la colonne est calculée
      lors de sa lecture et n'occupe aucun espace de stockage. Lorsque
      <code class="literal">STORED</code> est spécifié, la colonne est calculée lors de
      l'écriture et stockée sur le disque. <code class="literal">VIRTUAL</code> est le
      comportement par défaut.
     </p><p>
      L'expression de génération peut faire référence à d'autres colonnes de
      la table, mais pas à une autre colonne générée. Toute fonction ou opérateur
      utilisé dans l'expression de génération devra être IMMUTABLE. Toute
      référence à d'autres tables est interdite.
     </p><p>
      Une colonne virtuelle générée ne peut pas avoir un type défini par un
      utilisateur, et l'expression de génération d'une colonne virtuelle
      générée ne doit pas référencer des fonctions ou types définis par un
      utilisateur. Autrement dit, elle peut seulement utiliser des fonctions
      et types natifs. Cela s'applique aussi indirectement, par exemple pour
      les fonctions ou types faisant partie des opérateurs ou conversions.
      (Cette restriction n'existe pas pour les colonnes générées stockées.)
     </p></dd><dt id="SQL-CREATETABLE-PARMS-GENERATED-IDENTITY"><span class="term"><code class="literal">GENERATED { ALWAYS | BY DEFAULT } AS IDENTITY [ ( <em class="replaceable"><code>options_sequence</code></em> ) ]</code></span> <a href="#SQL-CREATETABLE-PARMS-GENERATED-IDENTITY" class="id_link">#</a></dt><dd><p>
      Cette clause crée la colonne comme une <em class="firstterm">colonne
      d'identité</em>. Elle aura une séquence implicite attachée à elle
      et, pour les nouvelles lignes insérées, la colonne aura automatiquement
      des valeurs récupérées de la séquence qui lui est assignée. Une telle
      colonne est implicitement <code class="literal">NOT NULL</code>.
     </p><p>
      Les clauses <code class="literal">ALWAYS</code> et <code class="literal">BY DEFAULT</code>
      déterminent comment la valeur de la séquence est prioritaire par rapport
      à une valeur définie par l'utilisateur dans un ordre
      <code class="command">INSERT</code> et <code class="command">UPDATE</code>.
     </p><p>
      Pour un ordre <code class="command">INSERT</code>, si <code class="literal">ALWAYS</code> est
      spécifié, une valeur définie par l'utilisateur ne sera acceptée que si l'ordre
      <code class="command">INSERT</code> spécifie <code class="literal">OVERRIDING SYSTEM
       VALUE</code>.  Si <code class="literal">BY DEFAULT</code> est spécifié, alors la
      valeur spécifiée par l'utilisateur est prioritaire. Voir <a class="xref" href="sql-insert.html" title="INSERT"><span class="refentrytitle">INSERT</span></a>
      pour plus de détails. (Avec une commande <code class="command">COPY</code>,
      les valeurs spécifiées par l'utilisateur sont toujours utilisées quelque soit ce paramètre).
     </p><p>
      Pour un ordre <code class="command">UPDATE</code>, si <code class="literal">ALWAYS</code> est
      spécifié, toute mise à jour de la colonne à une valeur autre que
      <code class="literal">DEFAULT</code> sera rejetée.  Si <code class="literal">BY
       DEFAULT</code> est spécifié, la colonne peut être mise à jour normalement.
      (Il n'y a pas de clause <code class="literal">OVERRIDING</code> pour les ordres
      <code class="command">UPDATE</code>).
     </p><p>
      La clause facultative <em class="replaceable"><code>options_sequence</code></em> peut
      être utilisée pour surcharger les paramètres d'une séquence. Les options
      disponibles incluent celles indiquées pour <a class="xref" href="sql-createsequence.html" title="CREATE SEQUENCE"><span class="refentrytitle">CREATE SEQUENCE</span></a>, ainsi que <code class="literal">SEQUENCE NAME
      <em class="replaceable"><code>nom</code></em></code>, <code class="literal">LOGGED</code> et
      <code class="literal">UNLOGGED</code>, qui permettent la sélection du nom et du
      niveau de persistence de la séquence. Sans <code class="literal">SEQUENCE NAME</code>,
      le système choisit un nom inutilisé pour la séquence. Sans
      <code class="literal">LOGGED</code> ou <code class="literal">UNLOGGED</code>, la séquence
      aura le même niveau de persistence que la table.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-UNIQUE"><span class="term"><code class="literal">UNIQUE [ NULLS [ NOT ] DISTINCT ]</code> (column constraint)<br /></span><span class="term"><code class="literal">UNIQUE [ NULLS [ NOT ] DISTINCT ] ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] [, <em class="replaceable"><code>nom_colonne</code></em> WITHOUT OVERLAPS ] )</code>
     [<span class="optional"> <code class="literal">INCLUDE ( <em class="replaceable"><code>nom_colonne</code></em> [, ...])</code> </span>] (contrainte de table)</span> <a href="#SQL-CREATETABLE-PARMS-UNIQUE" class="id_link">#</a></dt><dd><p>
      La contrainte <code class="literal">UNIQUE</code> indique qu'un groupe d'une ou
      plusieurs colonnes d'une table ne peut contenir que des valeurs uniques.
      Le comportement de la contrainte d'unicité de table est le même que
      celle de la contrainte d'unicité de colonne, avec la capacité
      supplémentaire de traiter plusieurs colonnes. Dans ce cas, la contrainte
      s'assure que tout couple de ligne diffère au moins sur une de ces
      colonnes.
     </p><p>
      Si l'option <code class="literal">WITHOUT OVERLAPS</code> est spécifiée pour la
      dernière colonne, celle-ci est alors vérifiée pour les chevauchements
      plutôt que pour l'égalité. Dans ce cas, les autres colonnes de la
      contrainte autorisent les doublons, à condition qu'ils ne se
      chevauchent pas dans la colonne <code class="literal">WITHOUT OVERLAPS</code>.
      (Celle-ci est parfois appelée une « clé temporelle » si la
      colonne est une plage de dates ou d'horodatages, mais PostgreSQL
      autorise les plages sur n'importe quel type de base.) En effet, une
      telle contrainte est appliquée à l'aide d'une contrainte
      <code class="literal">EXCLUDE</code> plutôt que d'une contrainte
      <code class="literal">UNIQUE</code>. Ainsi, par exemple, la contrainte
      <code class="literal">UNIQUE(id, valid_at WITHOUT OVERLAPS)</code> se comporte
      comme la contrainte <code class="literal">EXCLUDE USING GIST (id WITH =, valid_at
      WITH &amp;&amp;)</code>. La colonne <code class="literal">WITHOUT
      OVERLAPS</code> doit être de type plage ou multivaleur. Les
      plages/multivaleurs vides ne sont pas autorisées. Les colonnes sans
      <code class="literal">WITHOUT OVERLAPS</code> de la contrainte peuvent être de
      n'importe quel type pouvant être comparé pour l'égalité dans un index
      GiST. Par défaut, seuls les types de plage sont pris en charge, mais
      vous pouvez utiliser d'autres types en ajoutant l'extension <a class="xref" href="btree-gist.html" title="F.8. btree_gist -- classes d'opérateurs GiST pour un comportement de type B-tree">btree_gist</a> (c'est la manière prévue d'utiliser cette
      fonctionnalité).
     </p><p>
      Pour une contrainte d'unicité, les valeurs NULL ne sont pas considérées
      comme égales, sauf si la clause <code class="literal">NULLS NOT DISTINCT</code>
      est précisée.
     </p><p>
      Chaque contrainte d'unicité doit nommer un ensemble de colonnes
      qui est différent de l'ensemble de colonnes nommées par toute autre
      contrainte d'unicité ou de clé primaire définie pour la table. (Sinon
      les contraintes d'unicité redondantes seraient ignorées.)
     </p><p>
      Lors de la mise en place d'une contrainte unique sur une hiérarchie
      de partitions à plusieurs niveaux, toutes les colonnes de la clé de
      partitionnement de la table partitionnée cible, ainsi que celles des
      tables partitionnées filles, doivent être incluses dans la définition
      de la contrainte.
     </p><p>
      Ajouter une contrainte d'unicité créera automatiquement un index BTree
      d'unicité sur la colonne ou le groupe de colonnes utilisées dans la
      contrainte. Mais si la contrainte inclut une clause <code class="literal">WITHOUT
      OVERLAPS</code> clause, elle utilisera un index GiST. L'index créé a le
      même nom que la contrainte d'unicité.
     </p><p>
      La clause optionnelle <code class="literal">INCLUDE</code> ajoute à cet index une
      ou plusieurs colonnes qui sont uniquement une
      <span class="quote">« <span class="quote">charge</span> »</span> : l'unicité n'est pas forcée pour elle, et
      l'index ne peut pas être utilisé dans une recherche sur ces colonnes.
      Cependant, elles peuvent être récupérées par un parcours d'index seul.
      Notez cependant que si la contrainte n'est pas appliquée sur ces
      colonnes incluses, elle en dépend tout de même. En conséquence,
      certaines opérations sur ces colonnes (par exemple <code class="literal">DROP
      COLUMN</code>) peuvent causer une suppression en cascade de la
      contrainte et de l'index.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-PRIMARY-KEY"><span class="term"><code class="literal">PRIMARY KEY</code> (contrainte de colonne)<br /></span><span class="term"><code class="literal">PRIMARY KEY ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] [, <em class="replaceable"><code>nom_colonne</code></em> WITHOUT OVERLAPS ] )</code>
     [<span class="optional"> <code class="literal">INCLUDE ( <em class="replaceable"><code>nom_colonne</code></em> [, ...])</code> </span>] (contrainte de table)</span> <a href="#SQL-CREATETABLE-PARMS-PRIMARY-KEY" class="id_link">#</a></dt><dd><p>
      La contrainte <code class="literal">PRIMARY KEY</code> indique qu'une ou plusieurs
      colonnes d'une table peuvent uniquement contenir des valeurs uniques
      (pas de valeurs dupliquées) et non NULL. Une table ne peut avoir qu'une
      seule clé primaire, que ce soit une contrainte au niveau de la colonne
      ou au niveau de la table.
     </p><p>
      La contrainte clé primaire doit nommer un ensemble de colonnes différent
      de l'ensemble de colonnes nommé par toute contrainte unique définie sur
      la même table. (Sinon, la contrainte unique est redondante et sera
      ignorée.)
     </p><p>
      <code class="literal">PRIMARY KEY</code> force les mêmes contraintes sur les
      données que la combinaison <code class="literal">UNIQUE</code> et <code class="literal">NOT
      NULL</code>. Néanmoins, identifier un ensemble de colonnes comme une
      clé primaire fournit aussi des métadonnées sur la conception du schéma
      car une clé primaire implique que les autres tables peuvent s'appuyer
      sur cet ensemble de colonnes comme un identifiant unique des lignes de
      la table.
     </p><p>
      Lors de leur ajout sur une table partitionnée, les contraintes
      <code class="literal">PRIMARY KEY</code> partagent les restrictions des
      contraintes <code class="literal">UNIQUE</code> précédemment décrites.
     </p><p>
      Ajouter une contrainte <code class="literal">PRIMARY KEY</code> créera
      automatiquement un index btree d'unicité sur la colonne ou le groupe de
      colonnes utilisées dans la contrainte, or GiST if <code class="literal">WITHOUT
      OVERLAPS</code> was specified.
     </p><p>
      Ajouter une contrainte <code class="literal">PRIMARY KEY</code> va automatiquement
      créer un index btree unique sur la colonne ou le groupe de colonnes
      utilisée(s) dans la contrainte.
     </p><p>
      La clause supplémentaire <code class="literal">INCLUDE</code> ajoute à l'index une
      ou plusieurs colonnes qui sont une simple <span class="quote">« <span class="quote">charge</span> »</span>:
      l'unicité n'est pas contrainte pour ces colonnes, et l'index ne peut pas
      être utilisé sur la base de ces colonnes. Néanmoins, elles peuvent être
      récupérées par un parcours d'index seul. Notez que, bien que la
      contrainte n'est pas imposée sur les colonnes incluses, elle dépend des
      colonnes. En conséquence, certaines opérations sur ces colonnes (par
      exemple <code class="literal">DROP COLUMN</code>) peuvent causer la suppression en
      cascade de la contrainte et de l'index.
     </p></dd><dt id="SQL-CREATETABLE-EXCLUDE"><span class="term"><code class="literal">EXCLUDE [ USING <em class="replaceable"><code>méthode_index</code></em> ] ( <em class="replaceable"><code>élément_exclusion</code></em> WITH <em class="replaceable"><code>opérateur</code></em> [, ... ] ) <em class="replaceable"><code>paramètres_index</code></em> [ WHERE ( <em class="replaceable"><code>prédicat</code></em> ) ]</code></span> <a href="#SQL-CREATETABLE-EXCLUDE" class="id_link">#</a></dt><dd><p>
      La clause <code class="literal">EXCLUDE</code> définit une contrainte d'exclusion
      qui garantit que si deux lignes sont comparées sur la ou les colonnes
      spécifiées ou des expressions utilisant le ou les opérateurs spécifiés,
      seulement certaines de ces comparaisons, mais pas toutes, renverront
      <code class="literal">TRUE</code>. Si tous les opérateurs spécifiés testent une
      égalité, ceci est équivalent à une contrainte <code class="literal">UNIQUE</code>
      bien qu'une contrainte unique ordinaire sera plus rapide. Néanmoins, ces
      contraintes d'exclusion peuvent spécifier des contraintes qui sont plus
      générales qu'une simple égalité. Par exemple, vous pouvez spécifier
      qu'il n'y a pas deux lignes dans la table contenant des cercles de
      surcharge (voir <a class="xref" href="datatype-geometric.html" title="8.8. Types géométriques">Section 8.8</a>) en utilisant
      l'opérateur <code class="literal">&amp;&amp;</code>. Le(s) opérateur(s) doivent
      être commutatif(s).
     </p><p>
      Les contraintes d'exclusion sont implémentées en utilisant un index qui
      a le même nom que la contrainte,
      donc chaque opérateur précisé doit être associé avec une classe
      d'opérateurs appropriée (voir <a class="xref" href="indexes-opclass.html" title="11.10. Classes et familles d'opérateurs">Section 11.10</a>) pour la
      méthode d'accès par index, nommée <em class="replaceable"><code>méthode_index</code></em>.
      Chaque <em class="replaceable"><code>élément_exclusion</code></em> définit une colonne
      de l'index, donc il peut spécifier en option une collation, une classe
      d'opérateur, des paramètres pour la classe d'opérateurs, et/ou des
      options de tri ; toutes ces options sont décrites entièrement dans
      <a class="xref" href="sql-createindex.html" title="CREATE INDEX"><span class="refentrytitle">CREATE INDEX</span></a>.
     </p><p>
      La méthode d'accès doit supporter <code class="literal">amgettuple</code> (voir
      <a class="xref" href="indexam.html" title="Chapitre 63. Définition de l'interface des méthodes d'accès aux index">Chapitre 63</a>) ; dès à présent, cela signifie que
      <acronym class="acronym">GIN</acronym> ne peut pas être utilisé. Bien que cela soit
      autorisé, il existe peu de raison pour utiliser des index B-tree ou hash
      avec une contrainte d'exclusion parce que cela ne fait rien de mieux que
      ce que peut faire une contrainte unique ordinaire. Donc, en pratique,
      la méthode d'accès sera toujours <acronym class="acronym">GiST</acronym> ou
      <acronym class="acronym">SP-GiST</acronym>.
     </p><p>
      Le <em class="replaceable"><code>prédicat</code></em> vous permet de
      spécifier une contrainte d'exclusion sur un sous-ensemble de la
      table ; en interne, un index partiel est créé. Notez que ces
      parenthèses sont requis autour du prédicat.
     </p><p>
      Lors de l'établissement d'une contrainte d'exclusion sur une hiérarchie
      de partitions à plusieurs niveaux, toutes les colonnes faisant partie
      de la clé de partitionnement sur la table partitionnée cible, ainsi que
      celles des tables partitionnées filles, doivent être inclues dans la
      définition de la contrainte. De plus, ces colonnes doivent être
      comparées en utilisant l'opérateur d'égalité. Ces restrictions assurent
      que les lignes potentiellement en conflit existeront dans la même
      partition. La contrainte peut aussi faire référence à d'autres colonnes
      que celles de la clé de partitionnement. Ces colonnes pourront être
      comparées en utilisant tout opérateur approprié.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-REFERENCES"><span class="term"><code class="literal">REFERENCES <em class="replaceable"><code>table_reference</code></em> [ ( <em class="replaceable"><code>colonne_reference</code></em> ) ]
      [ MATCH <em class="replaceable"><code>type_correspondance</code></em> ]
      [ ON DELETE <em class="replaceable"><code>action_referentielle</code></em> ]
      [ ON UPDATE <em class="replaceable"><code>action_referentielle</code></em> ]</code> (contrainte de colonne)<br /></span><span class="term"><code class="literal">FOREIGN KEY ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] [, PERIOD <em class="replaceable"><code>nom_colonne</code></em> ] )
    REFERENCES <em class="replaceable"><code>tableref</code></em> [ ( <em class="replaceable"><code>colonneref</code></em> [, ... ] [, PERIOD <em class="replaceable"><code>colonneref</code></em> ] ) ]
      [ MATCH <em class="replaceable"><code>matchtype</code></em> ]
      [ ON DELETE <em class="replaceable"><code>action</code></em> ]
      [ ON UPDATE <em class="replaceable"><code>action</code></em> ]</code>
     (contrainte de table)</span> <a href="#SQL-CREATETABLE-PARMS-REFERENCES" class="id_link">#</a></dt><dd><p>
      Ces clauses spécifient une contrainte de clé étrangère. Cela signifie
      qu'un groupe de colonnes de la nouvelle table ne peut contenir que des
      valeurs correspondant à celles des colonnes de référence de la table de
      référence. Si la liste <em class="replaceable"><code>colonne_reference</code></em> est omise, la clé
      primaire de la <em class="replaceable"><code>table_reference</code></em> est utilisée.
      Sinon, la liste <em class="replaceable"><code>colonneref</code></em>
      doit faire référence aux colonnes d'une contrainte d'unicité ou de clé
      primaire non déferrable d'un index d'unicité non partiel.
     </p><p>
      Si la dernière colonne est marquée avec <code class="literal">PERIOD</code>, elle
      est traitée d'une façon spéciale. Alors que les colonnes non
      <code class="literal">PERIOD</code> sont comparés sur l'égalité (et il doit y en
      avoir au moins une), la colonne <code class="literal">PERIOD</code> ne l'est pas.
      À la place, la contrainte est considérée satisfaite si la table référencée
      a des enregistrements correspondants (basé sur les parties sans
      <code class="literal">PERIOD</code> de la clé) dont les valeurs
      <code class="literal">PERIOD</code> combinées couvrent entièrement les valeurs de
      l'enregistrement de référence. Autrement dit, la référence doit avoir un
      référent pour la durée complète. Cette colonne doit être de type range ou
      multirange. De plus, la table référencée doit avoir une clé primaire ou
      une contrainte d'unicité déclarée avec <code class="literal">WITHOUT
      OVERLAPS</code>. Enfin, si la clé étrangère a un PERIOD dans la
      définition de la colonne <em class="replaceable"><code>nom_colonne</code></em> specification, la
      <em class="replaceable"><code>colonneref</code></em> correspondante, si
      elle existe, doit aussi être marquée <code class="literal">PERIOD</code>. Si la
      clause <em class="replaceable"><code>colonneref</code></em> est omise,
      et de ce fait la contrainte de clé primaire choisie, la clé primaire
      doit avoir sa colonne finale marquée <code class="literal">WITHOUT OVERLAPS</code>.
     </p><p>
      Pour chaque paire de colonnes référençante et référencée, si elles sont
      d'un type de données avec collation, alors les collations doivent être
      soit déterministes soit du même type. Ceci assure que les deux colonnes
      ont une notion cohérente de l'égalité.
     </p><p>
      L'utilisateur doit avoir la permission <code class="literal">REFERENCES</code> sur
      la table référencée (soit toute la table, ou la colonne référencée
      spécifiquement). L'ajout d'une contrainte de type clé étrangère requiert
      un verrou <code class="literal">SHARE ROW EXCLUSIVE</code> sur la table
      référencée. Les contraintes de type clé étrangère ne peuvent pas être
      définies entre des tables temporaires et des tables permanentes.
     </p><p>
      Une valeur insérée dans les colonnes de la nouvelle table est comparée aux
      valeurs des colonnes de référence dans la table de référence à l'aide du
      type de concordance fourni. Il existe trois types de correspondance :
      <code class="literal">MATCH FULL</code> (NDT : correspondance totale),
      <code class="literal">MATCH PARTIAL</code> (NDT : correspondance partielle) et
      <code class="literal">MATCH SIMPLE</code> (NDT : correspondance simple), qui
      est aussi la valeur par défaut. <code class="literal">MATCH FULL</code> n'autorise
      une colonne d'une clé étrangère composite à être NULL que si l'ensemble
      des colonnes de la clé étrangère sont NULL. Si elles sont NULL, la ligne
      n'a pas besoin d'avoir une correspondance dans la table référencée.
      <code class="literal">MATCH SIMPLE</code> permet à n'importe quel colonne d'une clé
      étrangère d'être NULL ; si l'une d'entre elles est NULL, la ligne
      n'a pas besoin d'avoir une correspondance dans la table référencée.
      <code class="literal">MATCH PARTIAL</code> n'est pas encore implémentée. Bien sûr,
      les contraintes <code class="literal">NOT NULL</code> peuvent être appliquées sur
      la (ou les) colonne(s) référençantes pour empêcher ces cas de survenir.
     </p><p>
      Lorsque les données des colonnes référencées sont modifiées,
      des actions sont réalisées sur les données de la table référençant.
      La clause <code class="literal">ON DELETE</code> spécifie l'action à
      réaliser lorsqu'une ligne référencée de la table de référence est supprimée.
      De la même façon, la clause <code class="literal">ON UPDATE</code>
      spécifie l'action à réaliser lorsqu'une colonne référencée est mise à jour.
      Si la ligne est mise à jour sans que la valeur de la colonne référencée ne soit
      modifiée, aucune action n'est réalisée. Les actions référentielles sont
      exécutées comme faisant partie de la commande de modification de données,
      même si la contrainte est déclarée retardable.
      Les actions suivantes sont possibles pour chaque clause :

      </p><div class="variablelist"><dl class="variablelist"><dt id="SQL-CREATETABLE-PARMS-REFERENCES-REFACT-NO-ACTION"><span class="term"><code class="literal">NO ACTION</code></span> <a href="#SQL-CREATETABLE-PARMS-REFERENCES-REFACT-NO-ACTION" class="id_link">#</a></dt><dd><p>
          Une erreur est produite si la suppression ou la mise à jour
          entraîne une violation de la contrainte de clé étrangère. Si la
          contrainte est différée, cette erreur est produite au moment
          de la vérification, si toutefois il existe encore des lignes
          de référence. C'est le comportement par défaut.
         </p></dd><dt id="SQL-CREATETABLE-PARMS-REFERENCES-REFACT-RESTRICT"><span class="term"><code class="literal">RESTRICT</code></span> <a href="#SQL-CREATETABLE-PARMS-REFERENCES-REFACT-RESTRICT" class="id_link">#</a></dt><dd><p>
          Produit une erreur si une ligne à supprimer ou mettre à jour
          correspond à une ligne dans la table référençante. Ceci empêche
          l'action même si l'état après l'action ne violerait pas la clé
          étrangère. En particulier, cela empêche les mises à jour de lignes
          référencées en valeurs qui sont distinctes mais sont reconnues comme
          égales. (Mais cela n'empêche pas les mises à jour
          inutiles qui remplacent la valeur actuelle d'une colonne par la même
          valeur.)
         </p><p>
          Dans une clé étrangère temporelle, cette option n'est pas acceptée.
         </p></dd><dt id="SQL-CREATETABLE-PARMS-REFERENCES-REFACT-CASCADE"><span class="term"><code class="literal">CASCADE</code></span> <a href="#SQL-CREATETABLE-PARMS-REFERENCES-REFACT-CASCADE" class="id_link">#</a></dt><dd><p>
          La mise à jour ou la suppression de la ligne de référence est propagée
          à l'ensemble des lignes qui la référencent, qui sont, respectivement,
          mises à jour ou supprimées.
         </p><p>
          Dans une clé étrangère temporelle, cette option n'est pas acceptée.
         </p></dd><dt id="SQL-CREATETABLE-PARMS-REFERENCES-REFACT-SET-NULL"><span class="term"><code class="literal">SET NULL [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] ) ]</code></span> <a href="#SQL-CREATETABLE-PARMS-REFERENCES-REFACT-SET-NULL" class="id_link">#</a></dt><dd><p>
          Initialise toutes les colonnes référençantes ou un sous-ensemble
          indiqué des colonnes référençantes à NULL. Un sous-ensemble de
          colonnes peut seulement être référencé pour des actions <code class="literal">ON
          DELETE</code>.
         </p><p>
          Dans une clé étrangère temporelle, cette option n'est pas acceptée.
         </p></dd><dt id="SQL-CREATETABLE-PARMS-REFERENCES-REFACT-SET-DEFAULT"><span class="term"><code class="literal">SET DEFAULT [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] ) ]</code></span> <a href="#SQL-CREATETABLE-PARMS-REFERENCES-REFACT-SET-DEFAULT" class="id_link">#</a></dt><dd><p>
          Initialise toutes les colonnes référençantes ou un sous-ensemble
          indiqué des colonnes référençantes à leur valeur par défaut. Un
          sous-ensemble de colonnes peut seulement être indiqué pour les actions
          <code class="literal">ON DELETE</code>.  (Il doit exister une ligne dans la
          table référencée correspondant aux valeurs par défaut, si elles ne
          sont pas NULL. Dans le cas contraire, l'opération échouera.)
         </p><p>
          Dans une clé étrangère temporelle, cette option n'est pas acceptée.
         </p></dd></dl></div><p>
     </p><p>
      Si les colonnes référencées sont modifiées fréquemment, il est
      conseillé d'ajouter un index sur les colonnes référençantes pour
      que les actions associées à la contrainte de clé étrangère soient
      plus performantes.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-DEFERRABLE"><span class="term"><code class="literal">DEFERRABLE</code><br /></span><span class="term"><code class="literal">NOT DEFERRABLE</code></span> <a href="#SQL-CREATETABLE-PARMS-DEFERRABLE" class="id_link">#</a></dt><dd><p>
      Ces clauses contrôlent la possibilité de différer la contrainte. Une contrainte qui
      n'est pas décalable dans le temps est vérifiée immédiatement après chaque commande. La
      vérification des contraintes décalables est repoussée à la
      fin de la transaction (à l'aide de la commande
      <a class="link" href="sql-set-constraints.html" title="SET CONSTRAINTS"><code class="command">SET CONSTRAINTS</code></a>).
      <code class="literal">NOT DEFERRABLE</code> est la valeur par défaut.
      Actuellement, seules les contraintes <code class="literal">UNIQUE</code>,
      <code class="literal">PRIMARY KEY</code>, <code class="literal">EXCLUDE</code> et
      <code class="literal">REFERENCES</code> (clé étrangère) acceptent cette clause.
      Les contraintes <code class="literal">NOT NULL</code> et <code class="literal">CHECK</code>
      ne sont pas différables. Notez que les contraintes différables ne
      peuvent pas être utilisées comme arbitres d'un conflit dans une commande
      <code class="command">INSERT</code> qui inclut une clause <code class="literal">ON CONFLICT DO
       UPDATE</code>.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-INITIALLY"><span class="term"><code class="literal">INITIALLY IMMEDIATE</code><br /></span><span class="term"><code class="literal">INITIALLY DEFERRED</code></span> <a href="#SQL-CREATETABLE-PARMS-INITIALLY" class="id_link">#</a></dt><dd><p>
      Si une contrainte est décalable dans le temps, cette clause précise le
      moment de la vérification. Si la contrainte est
      <code class="literal">INITIALLY IMMEDIATE</code>, elle est vérifiée après chaque
      instruction. Si la contrainte est <code class="literal">INITIALLY DEFERRED</code>,
      elle n'est vérifiée qu'à la fin de la transaction. Le moment de
      vérification de la contrainte peut être modifié avec la commande
      <a class="link" href="sql-set-constraints.html" title="SET CONSTRAINTS"><code class="command">SET CONSTRAINTS</code></a>.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-ENFORCED"><span class="term"><code class="literal">ENFORCED</code><br /></span><span class="term"><code class="literal">NOT ENFORCED</code></span> <a href="#SQL-CREATETABLE-PARMS-ENFORCED" class="id_link">#</a></dt><dd><p>
      Quand la contrainte est <code class="literal">ENFORCED</code>, alors le système de
      bases de données s'assurera que la contrainte est satisfaite en vérifiant
      la contrainte au moment appropriée (après chaque requête ou à la fin de
      la transaction, suivant le paramétrage). Cette valeur est activée par
      défaut. Si la contrainte est <code class="literal">NOT ENFORCED</code>, le système
      de bases de données ne vérifiera pas la contrainte. C'est au code de
      l'application de s'assurer que les contraintes sont respectées. Le
      système de données suppose que les données satisfont la contrainte pour
      les décisions de l'optimiseur qui n'affectent pas la validité des
      résultats.
     </p><p>
      Les contraintes <code class="literal">NOT ENFORCED</code> peuvent être utiles comme
      documentation si la vérification réelle de la contrainte à l'exécution
      est trop coûteuse.
     </p><p>
      C'est actuellement uniquement accepté pour les clés étrangèrs et les
      contraintes <code class="literal">CHECK</code>.
     </p></dd><dt id="SQL-CREATETABLE-METHOD"><span class="term"><code class="literal">USING <em class="replaceable"><code>method</code></em></code></span> <a href="#SQL-CREATETABLE-METHOD" class="id_link">#</a></dt><dd><p>
      Cette clause facultative permet de spécifier la méthode d'accès utilisée
      pour stocker le contenu de la nouvelle table. La méthode doit être une
      méthode d'accès de type <code class="literal">TABLE</code>. Voir <a class="xref" href="tableam.html" title="Chapitre 62. Définition de l'interface des méthodes d'accès aux tables">Chapitre 62</a>
      pour plus d'informations. Si cette option n'est pas indiquée, la méthode
      d'accès par défaut est choisie pour la nouvelle table. Voir <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TABLE-ACCESS-METHOD">default_table_access_method</a> pour plus d'informations.
     </p><p>
      Lors de la création d'une partition, la méthode d'accès à la table est la méthode d'accès à la table partitionnée, si applicable.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-WITH"><span class="term"><code class="literal">WITH ( <em class="replaceable"><code>paramètre_stockage</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )</code></span> <a href="#SQL-CREATETABLE-PARMS-WITH" class="id_link">#</a></dt><dd><p>
      Cette clause spécifie les paramètres de stockage optionnels pour une
      table ou un index ; voir <a class="xref" href="sql-createtable.html#SQL-CREATETABLE-STORAGE-PARAMETERS" title="Paramètres de stockage">Paramètres de stockage</a> pour plus d'informations.
      Pour la rétro-compatibilité de la clause <code class="literal">WITH</code>
      d'une table, il est possible de spécifier <code class="literal">OIDS=FALSE</code>
      pour indiquer que les lignes de la nouvelle table ne doivent pas contenir
      d'OID (identifiants d'objets). <code class="literal">OIDS=TRUE</code> n'est plus
      supporté.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-WITHOUT-OIDS"><span class="term"><code class="literal">WITHOUT OIDS</code></span> <a href="#SQL-CREATETABLE-PARMS-WITHOUT-OIDS" class="id_link">#</a></dt><dd><p>
      Il s'agit de la syntaxe rétro-compatible pour déclarer une table
      sans utiliser d'OID (identifiants d'objets), il n'est plus possible
      de créer une table avec l'option <code class="literal">WITH OIDS</code>.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-ON-COMMIT"><span class="term"><code class="literal">ON COMMIT</code></span> <a href="#SQL-CREATETABLE-PARMS-ON-COMMIT" class="id_link">#</a></dt><dd><p>
      Le comportement des tables temporaires à la fin d'un bloc de transactions
      est contrôlé à l'aide de la clause <code class="literal">ON COMMIT</code>. Les trois
      options sont :

      </p><div class="variablelist"><dl class="variablelist"><dt id="SQL-CREATETABLE-PARMS-ON-COMMIT-PRESERVE-ROWS"><span class="term"><code class="literal">PRESERVE ROWS</code></span> <a href="#SQL-CREATETABLE-PARMS-ON-COMMIT-PRESERVE-ROWS" class="id_link">#</a></dt><dd><p>
          Aucune action n'est entreprise à la fin des transactions. Comportement par défaut.
         </p></dd><dt id="SQL-CREATETABLE-PARMS-ON-COMMIT-DELETE-ROWS"><span class="term"><code class="literal">DELETE ROWS</code></span> <a href="#SQL-CREATETABLE-PARMS-ON-COMMIT-DELETE-ROWS" class="id_link">#</a></dt><dd><p>
          Toutes les lignes de la table temporaire sont détruites à la fin de
          chaque bloc de transactions. En fait, un <a class="link" href="sql-truncate.html" title="TRUNCATE"><code class="command">TRUNCATE</code></a> automatique
          est réalisé à chaque validation.
          Lorsque cette clause est utilisée sur une table partitionnée, elle
          n'est pas exécutée en cascade sur ses partitions.
         </p></dd><dt id="SQL-CREATETABLE-PARMS-ON-COMMIT-DROP"><span class="term"><code class="literal">DROP</code></span> <a href="#SQL-CREATETABLE-PARMS-ON-COMMIT-DROP" class="id_link">#</a></dt><dd><p>
          La table temporaire est supprimée à la fin du bloc de transaction.
          Lorsque cette clause est utilisée sur une table partitionnée, cette
          action supprime les partitions et. Quand elle est utilisée sur une
          table ayant des tables filles, ces dernières sont aussi supprimées.
         </p></dd></dl></div><p>
     </p></dd><dt id="SQL-CREATETABLE-TABLESPACE"><span class="term"><code class="literal">TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em></code></span> <a href="#SQL-CREATETABLE-TABLESPACE" class="id_link">#</a></dt><dd><p>
      <em class="replaceable"><code>nom_tablespace</code></em> est le
      nom du tablespace dans lequel est créée la nouvelle table. S'il
      n'est pas spécifié, <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TABLESPACE">default_tablespace</a> est consulté, sauf
      si la table est temporaire auquel cas <a class="xref" href="runtime-config-client.html#GUC-TEMP-TABLESPACES">temp_tablespaces</a>
      est utilisé. Pour les tables partitionnées, comme la clause de stockage n'a pas
      de sens pour la table en elle-même, le tablespace indiqué écrase le
      <code class="literal">default_tablespace</code> comme tablespace par défaut à utiliser pour toute
      nouvelle partition à moins qu'un autre tablespace soit explicitement indiqué.
     </p></dd><dt id="SQL-CREATETABLE-PARMS-USING-INDEX-TABLESPACE"><span class="term"><code class="literal">USING INDEX TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em></code></span> <a href="#SQL-CREATETABLE-PARMS-USING-INDEX-TABLESPACE" class="id_link">#</a></dt><dd><p>
      Les index associés à une contrainte <code class="literal">UNIQUE</code>,
      <code class="literal">PRIMARY KEY</code>, ou <code class="literal">EXCLUDE</code> sont créés dans le tablespace
      nommé <em class="replaceable"><code>nom_tablespace</code></em>.
      S'il n'est pas précisé, <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TABLESPACE">default_tablespace</a> est consulté, sauf
      si la table est temporaire auquel cas <a class="xref" href="runtime-config-client.html#GUC-TEMP-TABLESPACES">temp_tablespaces</a>
      est utilisé.

     </p></dd></dl></div></div>

### Paramètres de stockage { id="SQL-CREATETABLE-STORAGE-PARAMETERS" }

<div class="pgContent"><a id="id-1.9.3.85.6.3.2" class="indexterm"></a><p>
    La clause <code class="literal">WITH</code> spécifie des <em class="firstterm">paramètres de
     stockage</em> pour les tables ainsi que pour les index associés
    avec une contrainte <code class="literal">UNIQUE</code>, <code class="literal">PRIMARY
     KEY</code>, ou <code class="literal">EXCLUDE</code>. Les paramètres de stockage
    des index sont documentés dans <a class="xref" href="sql-createindex.html" title="CREATE INDEX"><span class="refentrytitle">CREATE INDEX</span></a>. Les
    paramètres de stockage actuellement disponibles pour les tables sont
    listés ci-dessous. Pour beaucoup de ces paramètres, comme indiqué, il y a
    un paramètre additionnel, de même nom mais préfixé par
    <code class="literal">toast.</code>, qui contrôle le le comportement de la table
    <acronym class="acronym">TOAST</acronym> (stockage supplémentaire), si elle existe (voir
    <a class="xref" href="storage-toast.html" title="66.2. TOAST">Section 66.2</a> pour plus d'informations sur TOAST). Si
    une valeur de paramètre d'une table est configuré et que le paramètre
    équivalent <code class="literal">toast.</code> ne l'est pas, la partie TOAST
    utilisera la valeur du paramètre de la table. Ces paramètres ne sont pas
    supportés sur les tables partitionnées mais vous pouvez les indiquer sur
    des partitions enfants individuelles.
   </p><div class="variablelist"><dl class="variablelist"><dt id="RELOPTION-FILLFACTOR"><span class="term"><code class="varname">fillfactor</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.85.6.3.4.1.1.3" class="indexterm"></a>
     </span> <a href="#RELOPTION-FILLFACTOR" class="id_link">#</a></dt><dd><p>
       Le facteur de remplissage d'une table est un pourcentage entre 10 et 100.
       100 (paquet complet) est la valeur par défaut. Quand un facteur de
       remplissage plus petit est indiqué, les opérations
       <code class="command">INSERT</code> remplissent les pages de table d'au maximum ce
       pourcentage ; l'espace restant sur chaque page est réservé à la mise
       à jour des lignes sur cette page. Cela donne à <code class="command">UPDATE</code>
       une chance de placer la copie d'une ligne mise à jour sur la même page
       que l'original, ce qui est plus efficace que de la placer sur une page
       différente, et rend les <a class="link" href="storage-hot.html" title="66.7. Heap-Only Tuples (HOT)">mises à jour
       heap-only tuple</a> plus probables.  Pour une table dont les entrées
       ne sont jamais mises à jour, la valeur par défaut est le meilleur choix,
       mais pour des tables mises à jour fréquemment, des facteurs de
       remplissage plus petits sont mieux appropriés. Ce paramètre n'est pas
       disponible pour la table TOAST.
      </p></dd><dt id="RELOPTION-TOAST-TUPLE-TARGET"><span class="term"><code class="literal">toast_tuple_target</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.85.6.3.4.2.1.3" class="indexterm"></a>
     </span> <a href="#RELOPTION-TOAST-TUPLE-TARGET" class="id_link">#</a></dt><dd><p>
       <code class="literal">toast_tuple_target</code> spécifie la taille de tuple
       minimale requise avant de tenter de compresser et/ou déplacer les champs
       de grande taille vers des tables TOAST, et est aussi la taille cible à
       laquelle l'on tente de réduire la taille une fois cette opération
       démarrée. Cela affecte les colonnes marquées External (pour le
       déplacement), Main (pour la compression) ou Extended (pour les deux) et
       ne s'applique qu'aux nouveaux enregistrements. Cela n'a pas d'effet sur
       les lignes existantes. Par défaut ce paramètre est configuré pour
       permettre au moins 4 lignes par bloc, ce qui donnera 2040 octets
       avec la taille de bloc par défaut. Les valeurs valides sont entre
       128 octets et (taille des blocs - entête), par défaut
       8160 octets. Changer cette valeur n'est pas très utile pour les
       lignes très courtes ou très longues. Notez que la valeur par défaut est
       souvent proche de la valeur optimale, et qu'il est possible que modifier
       ce paramètre ait des effets négatifs dans certains cas. Ce paramètre ne
       peut être positionné pour les tables TOAST.
      </p></dd><dt id="RELOPTION-PARALLEL-WORKERS"><span class="term"><code class="literal">parallel_workers</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.85.6.3.4.3.1.3" class="indexterm"></a>
     </span> <a href="#RELOPTION-PARALLEL-WORKERS" class="id_link">#</a></dt><dd><p>
       Ce paramètre configure le nombre de processus pouvant être utilisés pour
       aider lors d'un parcours parallélisé de cette table. Si ce paramètre
       n'est pas configuré, le système déterminera une valeur en se basant sur
       la taille de la relation. Le nombre réel de processus choisis par le
       planificateur ou par des instructions utilitaires qui utilisent des
       parcours séquentiels pourrait être moindre, par exemple suite à la
       configuration de <a class="xref" href="runtime-config-resource.html#GUC-MAX-WORKER-PROCESSES">max_worker_processes</a>.
      </p></dd><dt id="RELOPTION-AUTOVACUUM-ENABLED"><span class="term"><code class="literal">autovacuum_enabled</code>, <code class="literal">toast.autovacuum_enabled</code> (<code class="type">boolean</code>)
      <a id="id-1.9.3.85.6.3.4.4.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-ENABLED" class="id_link">#</a></dt><dd><p>
       Active ou désactive le démon autovacuum pour une table particulière. Si
       elle vaut true, le démon autovacuum réalise des
       <code class="command">VACUUM</code> et/ou <code class="command">ANALYZE</code> automatiques
       sur cette table en suivant les règles discutées dans <a class="xref" href="routine-vacuuming.html#AUTOVACUUM" title="24.1.6. Le démon auto-vacuum">Section 24.1.6</a>.
       À false, cette table ne sera pas traitée par le
       démon autovacuum, sauf s'il y a un risque de réutilisation des
       identifiants de transaction. Voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-WRAPAROUND" title="24.1.5. Éviter les cycles des identifiants de transactions">Section 24.1.5</a> pour plus d'informations sur la
       prévention de ce problème. Notez que le démon autovacuum n'est pas
       lancé (sauf pour prévenir la réutilisation des identifiants de
       transaction) si le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM">autovacuum</a> vaut
       false ; configurer les paramètres de stockage d'une table ne
       surcharge pas cela. De ce fait, il y a peu d'intérêt de configurer ce
       paramètre à <code class="literal">true</code>.
      </p></dd><dt id="RELOPTION-VACUUM-INDEX-CLEANUP"><span class="term"><code class="literal">vacuum_index_cleanup</code>, <code class="literal">toast.vacuum_index_cleanup</code> (<code class="type">enum</code>)
      <a id="id-1.9.3.85.6.3.4.5.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-VACUUM-INDEX-CLEANUP" class="id_link">#</a></dt><dd><p>
       Force ou désactive le nettoyage des index quand un
       <code class="command">VACUUM</code> est lancé sur cette table. La valeur par
       défaut est <code class="literal">AUTO</code>. À <code class="literal">OFF</code>, le
       nettoyage de l'index est désactivé. À <code class="literal">ON</code>, il est
       activé. À <code class="literal">AUTO</code>, une décision est prise
       dynamiquement, chaque fois que <code class="command">VACUUM</code> s'exécute. Le
       comportement dynamique permet à <code class="command">VACUUM</code> d'éviter un
       parcours inutile des index pour supprimer très peu de lignes mortes.
       Forcer la désactivation du nettoyage de tous les index peut accélérer
       très significativement une opération <code class="command">VACUUM</code>, mais
       pourrait résulter en des index sévèrement fragmentés si les
       modifications de la table sont fréquentes. Le paramètre
       <code class="literal">INDEX_CLEANUP</code> de la commande <a class="link" href="sql-vacuum.html" title="VACUUM"><code class="command">VACUUM</code></a>, si indiqué,
       surcharge la valeur de cette option.
      </p></dd><dt id="RELOPTION-VACUUM-TRUNCATE"><span class="term"><code class="literal">vacuum_truncate</code>, <code class="literal">toast.vacuum_truncate</code> (<code class="type">boolean</code>)
      <a id="id-1.9.3.85.6.3.4.6.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-VACUUM-TRUNCATE" class="id_link">#</a></dt><dd><p>
       La valeur par table du paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-VACUUM-TRUNCATE">vacuum_truncate</a>.
       Le paramètre <code class="literal">TRUNCATE</code> de
       <a class="link" href="sql-vacuum.html" title="VACUUM"><code class="command">VACUUM</code></a>, si indiqué,
       surcharge la valeur de cette option.
      </p></dd><dt id="RELOPTION-AUTOVACUUM-VACUUM-THRESHOLD"><span class="term"><code class="literal">autovacuum_vacuum_threshold</code>, <code class="literal">toast.autovacuum_vacuum_threshold</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.85.6.3.4.7.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-VACUUM-THRESHOLD" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-VACUUM-THRESHOLD">autovacuum_vacuum_threshold</a>.
       Ce paramètre peut être configuré pour les tables partitionnées.
      </p></dd><dt id="RELOPTION-AUTOVACUUM-VACUUM-MAX-THRESHOLD"><span class="term"><code class="literal">autovacuum_vacuum_max_threshold</code>, <code class="literal">toast.autovacuum_vacuum_max_threshold</code> (<code class="type">integer</code>)
     <a id="id-1.9.3.85.6.3.4.8.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-VACUUM-MAX-THRESHOLD" class="id_link">#</a></dt><dd><p>
       Valeur par table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-VACUUM-MAX-THRESHOLD">autovacuum_vacuum_max_threshold</a>.
      </p></dd><dt id="RELOPTION-AUTOVACUUM-VACUUM-SCALE-FACTOR"><span class="term"><code class="literal">autovacuum_vacuum_scale_factor</code>, <code class="literal">toast.autovacuum_vacuum_scale_factor</code> (<code class="type">floating point</code>)
      <a id="id-1.9.3.85.6.3.4.9.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-VACUUM-SCALE-FACTOR" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-VACUUM-SCALE-FACTOR">autovacuum_vacuum_scale_factor</a>.
       Ce paramètre peut être configuré pour les tables partitionnées.
      </p></dd><dt id="RELOPTION-AUTOVACUUM-VACUUM-INSERT-THRESHOLD"><span class="term"><code class="literal">autovacuum_vacuum_insert_threshold</code>, <code class="literal">toast.autovacuum_vacuum_insert_threshold</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.85.6.3.4.10.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-VACUUM-INSERT-THRESHOLD" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-VACUUM-INSERT-THRESHOLD">autovacuum_vacuum_insert_threshold</a>.
       La valeur spéciale de -1 peut être utilisée pour désactiver le vacuum
       lors des insertions sur la table.
      </p></dd><dt id="RELOPTION-AUTOVACUUM-VACUUM-INSERT-SCALE-FACTOR"><span class="term"><code class="literal">autovacuum_vacuum_insert_scale_factor</code>, <code class="literal">toast.autovacuum_vacuum_insert_scale_factor</code> (<code class="type">floating point</code>)
      <a id="id-1.9.3.85.6.3.4.11.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-VACUUM-INSERT-SCALE-FACTOR" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-VACUUM-INSERT-SCALE-FACTOR">autovacuum_vacuum_insert_scale_factor</a>.
      </p></dd><dt id="RELOPTION-AUTOVACUUM-ANALYZE-THRESHOLD"><span class="term"><code class="literal">autovacuum_analyze_threshold</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.85.6.3.4.12.1.3" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-ANALYZE-THRESHOLD" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-ANALYZE-THRESHOLD">autovacuum_analyze_threshold</a>.
      </p></dd><dt id="RELOPTION-AUTOVACUUM-ANALYZE-SCALE-FACTOR"><span class="term"><code class="literal">autovacuum_analyze_scale_factor</code> (<code class="type">floating point</code>)
      <a id="id-1.9.3.85.6.3.4.13.1.3" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-ANALYZE-SCALE-FACTOR" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-ANALYZE-SCALE-FACTOR">autovacuum_analyze_scale_factor</a>.
      </p></dd><dt id="RELOPTION-AUTOVACUUM-VACUUM-COST-DELAY"><span class="term"><code class="literal">autovacuum_vacuum_cost_delay</code>, <code class="literal">toast.autovacuum_vacuum_cost_delay</code> (<code class="type">floating point</code>)
      <a id="id-1.9.3.85.6.3.4.14.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-VACUUM-COST-DELAY" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-VACUUM-COST-DELAY">autovacuum_vacuum_cost_delay</a>.
      </p></dd><dt id="RELOPTION-AUTOVACUUM-VACUUM-COST-LIMIT"><span class="term"><code class="literal">autovacuum_vacuum_cost_limit</code>, <code class="literal">toast.autovacuum_vacuum_cost_limit</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.85.6.3.4.15.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-VACUUM-COST-LIMIT" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-VACUUM-COST-LIMIT">autovacuum_vacuum_cost_limit</a>.
      </p></dd><dt id="RELOPTION-AUTOVACUUM-FREEZE-MIN-AGE"><span class="term"><code class="literal">autovacuum_freeze_min_age</code>, <code class="literal">toast.autovacuum_freeze_min_age</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.85.6.3.4.16.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-FREEZE-MIN-AGE" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-VACUUM-FREEZE-MIN-AGE">vacuum_freeze_min_age</a>. Notez que l'autovacuum ignorera
       les paramètres <code class="literal">autovacuum_freeze_min_age</code> spécifiques
       à la table qui sont plus importants que la moitié du paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-FREEZE-MAX-AGE">autovacuum_freeze_max_age</a>.
      </p></dd><dt id="RELOPTION-AUTOVACUUM-FREEZE-MAX-AGE"><span class="term"><code class="literal">autovacuum_freeze_max_age</code>, <code class="literal">toast.autovacuum_freeze_max_age</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.85.6.3.4.17.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-FREEZE-MAX-AGE" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-FREEZE-MAX-AGE">autovacuum_freeze_max_age</a>. Notez que l'autovacuum ignorera
       les paramètres <code class="literal">autovacuum_freeze_max_age</code> spécifiques
       à la table qui sont plus importants que la configuration globale (elle ne
       peut être que plus petite).
      </p></dd><dt id="RELOPTION-AUTOVACUUM-FREEZE-TABLE-AGE"><span class="term"><code class="literal">autovacuum_freeze_table_age</code>, <code class="literal">toast.autovacuum_freeze_table_age</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.85.6.3.4.18.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-FREEZE-TABLE-AGE" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-VACUUM-FREEZE-TABLE-AGE">vacuum_freeze_table_age</a>.
      </p></dd><dt id="RELOPTION-AUTOVACUUM-MULTIXACT-FREEZE-MIN-AGE"><span class="term"><code class="literal">autovacuum_multixact_freeze_min_age</code>, <code class="literal">toast.autovacuum_multixact_freeze_min_age</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.85.6.3.4.19.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-MULTIXACT-FREEZE-MIN-AGE" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-VACUUM-MULTIXACT-FREEZE-MIN-AGE">vacuum_multixact_freeze_min_age</a>. Notez que l'autovacuum
       ignorera les paramètres
       <code class="literal">autovacuum_multixact_freeze_min_age</code> spécifiques à la
       table si leur configuration est supérieure à la moitié de la valeur du
       paramètre global <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-MULTIXACT-FREEZE-MAX-AGE">autovacuum_multixact_freeze_max_age</a>.
      </p></dd><dt id="RELOPTION-AUTOVACUUM-MULTIXACT-FREEZE-MAX-AGE"><span class="term"><code class="literal">autovacuum_multixact_freeze_max_age</code>, <code class="literal">toast.autovacuum_multixact_freeze_max_age</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.85.6.3.4.20.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-MULTIXACT-FREEZE-MAX-AGE" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-AUTOVACUUM-MULTIXACT-FREEZE-MAX-AGE">autovacuum_multixact_freeze_max_age</a>. Notez que
       l'autovacuum ignorera les paramètres
       <code class="literal">autovacuum_multixact_freeze_max_age</code> spécifiques à la
       table si leur configuration est supérieure à la valeur du paramètre
       global (elle peut seulement être inférieure).
      </p></dd><dt id="RELOPTION-AUTOVACUUM-MULTIXACT-FREEZE-TABLE-AGE"><span class="term"><code class="literal">autovacuum_multixact_freeze_table_age</code>, <code class="literal">toast.autovacuum_multixact_freeze_table_age</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.85.6.3.4.21.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-AUTOVACUUM-MULTIXACT-FREEZE-TABLE-AGE" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-VACUUM-MULTIXACT-FREEZE-TABLE-AGE">vacuum_multixact_freeze_table_age</a>.
      </p></dd><dt id="RELOPTION-LOG-AUTOVACUUM-MIN-DURATION"><span class="term"><code class="literal">log_autovacuum_min_duration</code>, <code class="literal">toast.log_autovacuum_min_duration</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.85.6.3.4.22.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-LOG-AUTOVACUUM-MIN-DURATION" class="id_link">#</a></dt><dd><p>
       Valeur spécifique à la table pour le paramètre <a class="xref" href="runtime-config-logging.html#GUC-LOG-AUTOVACUUM-MIN-DURATION">log_autovacuum_min_duration</a>.
      </p></dd><dt id="RELOPTION-VACUUM-MAX-EAGER-FREEZE-FAILURE-RATE"><span class="term"><code class="literal">vacuum_max_eager_freeze_failure_rate</code>, <code class="literal">toast.vacuum_max_eager_freeze_failure_rate</code> (<code class="type">floating point</code>)
     <a id="id-1.9.3.85.6.3.4.23.1.4" class="indexterm"></a>
     </span> <a href="#RELOPTION-VACUUM-MAX-EAGER-FREEZE-FAILURE-RATE" class="id_link">#</a></dt><dd><p>
       Valeur par table pour le paramètre <a class="xref" href="runtime-config-vacuum.html#GUC-VACUUM-MAX-EAGER-FREEZE-FAILURE-RATE">vacuum_max_eager_freeze_failure_rate</a>
       parameter.
      </p></dd><dt id="RELOPTION-USER-CATALOG-TABLE"><span class="term"><code class="literal">user_catalog_table</code> (<code class="type">boolean</code>)
      <a id="id-1.9.3.85.6.3.4.24.1.3" class="indexterm"></a>
     </span> <a href="#RELOPTION-USER-CATALOG-TABLE" class="id_link">#</a></dt><dd><p>
       Déclare la table comme une autre table du catalogue dans le cadre de la
       réplication logique. Voir <a class="xref" href="logicaldecoding-output-plugin.html#LOGICALDECODING-CAPABILITIES" title="47.6.2. Capacités">Section 47.6.2</a> pour les détails. Ce paramètre
       ne peut pas être configuré pour les tables TOAST.
      </p></dd></dl></div></div>

## Notes { id="SQL-CREATETABLE-NOTES" }

<div class="pgContent"><p>
   <span class="productname">PostgreSQL</span> crée automatiquement un index pour
   chaque contrainte d'unicité ou clé primaire afin d'assurer l'unicité.
   Il n'est donc pas nécessaire de créer un index
   spécifiquement pour les colonnes de clés primaires. Voir <a class="xref" href="sql-createindex.html" title="CREATE INDEX"><span class="refentrytitle">CREATE INDEX</span></a> pour plus
   d'informations.
  </p><p>
   Les contraintes d'unicité et les clés primaires ne sont pas héritées dans
   l'implantation actuelle. Cela diminue la fonctionnalité des combinaisons d'héritage
   et de contraintes d'unicité.
  </p><p>
   Une table ne peut pas avoir plus de 1600 colonnes (en pratique, la limite
   réelle est habituellement plus basse du fait de contraintes sur la longueur
   des lignes).
  </p></div>

## Exemples { id="SQL-CREATETABLE-EXAMPLES" }

<div class="pgContent"><p>
   Créer une table <code class="structname">films</code> et une table
   <code class="structname">distributeurs</code> :

   </p></div>

```sql
CREATE TABLE films (
    code        char(5) CONSTRAINT premierecle PRIMARY KEY,
    titre       varchar(40) NOT NULL,
    did         integer NOT NULL,
    date_prod   date,
    genre       varchar(10),
    duree       interval hour to minute
);

CREATE TABLE distributeurs (
     did    integer PRIMARY KEY GENERATED BY DEFAULT AS IDENTITY,
     nom    varchar(40) NOT NULL CHECK (nom <> '')
);
   
```

<div class="pgContent"><p>
  </p><p>
   Créer une table contenant un tableau à deux dimensions :

   </p></div>

```sql
CREATE TABLE array_int (
    vecteur  int[][]
);
   
```

<div class="pgContent"><p>
  </p><p>
   Définir une contrainte d'unicité pour la table
   <code class="literal">films</code>. Les contraintes d'unicité de table peuvent être
   définies sur une ou plusieurs colonnes de la table :

   </p></div>

```sql
CREATE TABLE films (
    code        char(5),
    titre       varchar(40),
    did         integer,
    date_prod   date,
    genre       varchar(10),
    duree       interval hour to minute,
    CONSTRAINT production UNIQUE(date_prod)
);
   
```

<div class="pgContent"><p>
  </p><p>
   Définir une contrainte de vérification sur une colonne :

   </p></div>

```sql
CREATE TABLE distributeurs (
    did     integer CHECK (did > 100),
    nom    varchar(40)
);
   
```

<div class="pgContent"><p>
  </p><p>
   Définir une contrainte de vérification sur la table :

   </p></div>

```sql
CREATE TABLE distributeurs (
    did     integer,
    nom     varchar(40),
    CONSTRAINT con1 CHECK (did > 100 AND nom <> '')
);
   
```

<div class="pgContent"><p>
  </p><p>
   Définir une contrainte de clé primaire sur la table <code class="structname">films</code>.

   </p></div>

```sql
CREATE TABLE films (
    code        char(5),
    titre       varchar(40),
    did         integer,
    date_prod   date,
    genre       varchar(10),
    duree       interval hour to minute,
    CONSTRAINT code_titre PRIMARY KEY(code,titre)
);
   
```

<div class="pgContent"><p>
  </p><p>
   Définir une contrainte de clé primaire pour la table
   <code class="structname">distributeurs</code>. Les deux exemples suivants sont équivalents,
   le premier utilise la syntaxe de contrainte de table, le second la
   syntaxe de contrainte de colonne :

   </p></div>

```sql
CREATE TABLE distributeurs (
    did     integer,
    nom     varchar(40),
    PRIMARY KEY(did)
);

CREATE TABLE distributeurs (
    did     integer PRIMARY KEY,
    nom     varchar(40)
);
   
```

<div class="pgContent"><p>
  </p><p>
   Affecter une valeur par défaut à la colonne <code class="literal">nom</code>,
   une valeur par défaut à la colonne <code class="literal">did</code>,
   engendrée à l'aide d'une séquence, et une valeur par défaut à
   la colonne <code class="literal">modtime</code>, équivalente au moment où la ligne
   est insérée :

   </p></div>

```sql
CREATE TABLE distributeurs (
    name      varchar(40) DEFAULT 'Luso Films',
    did       integer DEFAULT nextval('distributeurs_serial'),
    modtime   timestamp DEFAULT current_timestamp
);
   
```

<div class="pgContent"><p>
  </p><p>
   Définir deux contraintes de colonnes <code class="literal">NOT NULL</code> sur la table
   <code class="classname">distributeurs</code>, dont l'une est explicitement nommée :

   </p></div>

```sql
CREATE TABLE distributeurs (
    did     integer CONSTRAINT no_null NOT NULL,
    nom     varchar(40) NOT NULL
);
   
```

<div class="pgContent"><p>
  </p><p>
   Définir une contrainte d'unicité sur la colonne <code class="literal">nom</code> :

   </p></div>

```sql
CREATE TABLE distributeurs (
    did     integer,
    nom     varchar(40) UNIQUE
);
   
```

<div class="pgContent"><p>

   La même chose en utilisant une contrainte de table :

   </p></div>

```sql
CREATE TABLE distributeurs (
    did     integer,
    nom     varchar(40),
    UNIQUE(nom)
);
   
```

<div class="pgContent"><p>
  </p><p>
   Créer la même table en spécifiant un facteur de remplissage de 70% pour la
   table et les index uniques :

   </p></div>

```sql
CREATE TABLE distributeurs (
    did     integer,
    nom     varchar(40),
    UNIQUE(nom) WITH (fillfactor=70)
)
WITH (fillfactor=70);
   
```

<div class="pgContent"><p>
  </p><p>
   Créer une table <code class="structname">cercles</code> avec une contrainte
   d'exclusion qui empêche le croisement de deux cercles :

   </p></div>

```sql
CREATE TABLE cercles (
    c circle,
    EXCLUDE USING gist (c WITH &&)
);
   
```

<div class="pgContent"><p>
  </p><p>
   Créer une table <code class="structname">cinemas</code> dans le tablespace
   <code class="structname">diskvol1</code> :

   </p></div>

```sql
CREATE TABLE cinemas (
    id serial,
    nom text,
    emplacement text
) TABLESPACE diskvol1;
   
```

<div class="pgContent"><p>
  </p><p>
   Créer un type composite et une table typée :
   </p></div>

```sql
CREATE TYPE type_employe AS (nom text, salaire numeric);

CREATE TABLE employes OF type_employe (
    PRIMARY KEY (nom),
    salaire WITH OPTIONS DEFAULT 1000
);
   
```

<div class="pgContent"><p>
  </p><p>
   Créer une table partitionée par intervalles :
   </p></div>

```sql
CREATE TABLE measurement (
    logdate         date not null,
    peaktemp        int,
    unitsales       int
) PARTITION BY RANGE (logdate);
   
```

<div class="pgContent"><p>
   Créer une table partitionnée par intervalles avec plusieurs colonnes dans la
   clé de partitionnement :
   </p></div>

```sql
CREATE TABLE measurement_year_month (
    logdate         date not null,
    peaktemp        int,
    unitsales       int
) PARTITION BY RANGE (EXTRACT(YEAR FROM logdate), EXTRACT(MONTH FROM logdate));
   
```

<div class="pgContent"><p>
   Créer une table partitionnée par liste de valeurs :
   </p></div>

```sql
CREATE TABLE cities (
    city_id      bigserial not null,
    name         text not null,
    population   bigint
) PARTITION BY LIST (left(lower(name), 1));
   
```

<div class="pgContent"><p>
   Créer une table partitionnée par hachage :
   </p></div>

```sql
CREATE TABLE orders (
    order_id     bigint not null,
    cust_id      bigint not null,
    status       text
) PARTITION BY HASH (order_id);
   
```

<div class="pgContent"><p>
   Créer une partition d'une table partitionnée par intervalles :
   </p></div>

```sql
CREATE TABLE measurement_y2016m07
    PARTITION OF measurement (
    unitsales DEFAULT 0
) FOR VALUES FROM ('2016-07-01') TO ('2016-08-01');
   
```

<div class="pgContent"><p>
   Créer quelques partitions d'une table partitionnée par intervalles avec
   plusieurs colonnes dans la clé de partitionnement :
   </p></div>

```sql
CREATE TABLE measurement_ym_older
    PARTITION OF measurement_year_month
    FOR VALUES FROM (MINVALUE, MINVALUE) TO (2016, 11);

CREATE TABLE measurement_ym_y2016m11
    PARTITION OF measurement_year_month
    FOR VALUES FROM (2016, 11) TO (2016, 12);

CREATE TABLE measurement_ym_y2016m12
    PARTITION OF measurement_year_month
    FOR VALUES FROM (2016, 12) TO (2017, 01);

CREATE TABLE measurement_ym_y2017m01
    PARTITION OF measurement_year_month
    FOR VALUES FROM (2017, 01) TO (2017, 02);
   
```

<div class="pgContent"><p>
   Créer une partition d'une table partitionnée par liste de valeur :
   </p></div>

```sql
CREATE TABLE cities_ab
    PARTITION OF cities (
    CONSTRAINT city_id_nonzero CHECK (city_id != 0)
) FOR VALUES IN ('a', 'b');
   
```

<div class="pgContent"><p>
   Créer une partition d'une table partitionnée par liste e valeur qui est
   elle-même partitionnée, puis y ajouter une partition :
   </p></div>

```sql
CREATE TABLE cities_ab
    PARTITION OF cities (
    CONSTRAINT city_id_nonzero CHECK (city_id != 0)
) FOR VALUES IN ('a', 'b') PARTITION BY RANGE (population);

CREATE TABLE cities_ab_10000_to_100000
    PARTITION OF cities_ab FOR VALUES FROM (10000) TO (100000);
   
```

<div class="pgContent"><p>
   Créer des partitions d'une table partitionnée par hachage :
   </p></div>

```sql
CREATE TABLE orders_p1 PARTITION OF orders
    FOR VALUES WITH (MODULUS 4, REMAINDER 0);
CREATE TABLE orders_p2 PARTITION OF orders
    FOR VALUES WITH (MODULUS 4, REMAINDER 1);
CREATE TABLE orders_p3 PARTITION OF orders
    FOR VALUES WITH (MODULUS 4, REMAINDER 2);
CREATE TABLE orders_p4 PARTITION OF orders
    FOR VALUES WITH (MODULUS 4, REMAINDER 3);
   
```

<div class="pgContent"><p>
   Créer une partition par défaut :
   </p></div>

```sql
CREATE TABLE cities_partdef
    PARTITION OF cities DEFAULT;
   
```

## Compatibilité { id="SQL-CREATETABLE-COMPATIBILITY" }

<div class="pgContent"><p>
   La commande <code class="command">CREATE TABLE</code> est conforme au standard
   <acronym class="acronym">SQL</acronym>, aux exceptions indiquées ci-dessous.
  </p></div>

### Tables temporaires { id="id-1.9.3.85.9.3" }

<div class="pgContent"><p>
    Bien que la syntaxe de <code class="literal">CREATE TEMPORARY TABLE</code> ressemble
    à celle du SQL standard, l'effet n'est pas le même. Dans le standard, les
    tables temporaires sont définies une seule fois et existent
    automatiquement (vide de tout contenu au démarrage) dans toute session les
    utilisant. <span class="productname">PostgreSQL</span>, au contraire, impose
    à chaque session de lancer une commande <code class="literal">CREATE TEMPORARY
     TABLE</code> pour chaque table temporaire utilisée. Cela permet à
    des sessions différentes d'utiliser le même nom de table temporaire dans des
    buts différents (le standard contraint toutes les
    instances d'une table temporaire donnée à pointer sur la même structure de
    table).
   </p><p>
    Le comportement des tables temporaires tel que défini par le standard est
    largement ignorée. Le comportement de <span class="productname">PostgreSQL</span>
    sur ce point est similaire à celui de nombreuses autres bases de données
    SQL.
   </p><p>
    Le standard SQL distingue aussi les tables temporaires globales et locales.
    Une table temporaire local a un contenu séparé pour chaque module SQL à
    l'intérieur de chaque session bien que sa définition est toujours partagée
    entre les sessions. Comme <span class="productname">PostgreSQL</span> ne supporte
    pas les modules SQL, la distinction n'a pas de raison d'être avec
    <span class="productname">PostgreSQL</span>.
   </p><p>
    Pour des raisons
    de compatibilité, <span class="productname">PostgreSQL</span> accepte
    néanmoins les mots-clés <code class="literal">GLOBAL</code> et <code class="literal">LOCAL</code>
    dans la définition d'une table temporaire, mais ils n'ont actuellement aucun effet.
    L'utilisation de ces mots clés n'est pas conseillée car les versions futures
    de <span class="productname">PostgreSQL</span> pourrait adopter une interprétation
    plus standard de leur signification.
   </p><p>
    La clause <code class="literal">ON COMMIT</code> sur les tables temporaires
    diffère quelque peu du standard SQL. Si la clause
    <code class="literal">ON COMMIT</code> est omise, SQL spécifie <code class="literal">ON COMMIT DELETE ROWS</code>
    comme comportement par défaut. <span class="productname">PostgreSQL</span> utilise
    <code class="literal">ON COMMIT PRESERVE ROWS</code> par défaut. De plus, l'option
    <code class="literal">ON COMMIT DROP</code> n'existe pas en SQL.
   </p></div>

### Contraintes d'unicité non déferrées { id="id-1.9.3.85.9.4" }

<div class="pgContent"><p>
    Quand une contrainte <code class="literal">UNIQUE</code> ou <code class="literal">PRIMARY
     KEY</code> est non déferrable, <span class="productname">PostgreSQL</span>
    vérifie l'unicité immédiatement après qu'une ligne soit insérée ou
    modifiée. Le standard SQL indique que l'unicité doit être forcée seulement
    à la fin de l'instruction ; ceci fait une différence quand, par
    exemple, une seule commande met à jour plusieurs valeurs de clés. Pour
    obtenir un comportement compatible au standard, déclarez la contrainte
    comme <code class="literal">DEFERRABLE</code> mais non déferrée (c'est-à-dire que
    <code class="literal">INITIALLY IMMEDIATE</code>). Faites attention que cela peut
    être beaucoup plus lent qu'une vérification d'unicité immédiate.
   </p></div>

### Contraintes de vérification de colonnes { id="id-1.9.3.85.9.5" }

<div class="pgContent"><p>
    Dans le standard, les contraintes de vérification <code class="literal">CHECK</code>
    de colonne ne peuvent faire référence qu'à la colonne à laquelle elles
    s'appliquent ; seules les contraintes <code class="literal">CHECK</code> de table
    peuvent faire référence à plusieurs colonnes.
    <span class="productname">PostgreSQL</span> n'impose pas cette restriction ;
    les contraintes de vérifications de colonnes et de table ont un traitement
    identique.
   </p></div>

### <code class="literal">EXCLUDE</code> Constraint { id="id-1.9.3.85.9.6" }

<div class="pgContent"><p>
    Le type de contrainte <code class="literal">EXCLUDE</code> est une extension
    <span class="productname">PostgreSQL</span>.
   </p></div>

### Contraintes de clé étrangère { id="id-1.9.3.85.9.7" }

<div class="pgContent"><p>
    La possibilité d'indiquer des listes de colonne dans les actions
    <code class="literal">SET DEFAULT</code> et <code class="literal">SET NULL</code> des clés
    étrangères est une extension <span class="productname">PostgreSQL</span>.
   </p><p>
    <span class="productname">PostgreSQL</span> étend la contrainte de clé étrangère
    en permettant de référencer les colonnes d'un index d'unicité au lieu des
    colonnes d'une clé primaire ou d'une contrainte d'unicité.
   </p></div>

### Contrainte <code class="literal">NULL</code> { id="id-1.9.3.85.9.8" }

<div class="pgContent"><p>
    La <span class="quote">« <span class="quote">contrainte</span> »</span> <code class="literal">NULL</code> (en fait, une
    non-contrainte) est une extension <span class="productname">PostgreSQL</span> au
    standard SQL, incluse pour des raisons de compatibilité avec d'autres
    systèmes de bases de données (et par symétrie avec la contrainte
    <code class="literal">NOT NULL</code>). Comme c'est la valeur par défaut de toute
    colonne, sa présence est un simple bruit.
   </p></div>

### Nommage de contrainte { id="id-1.9.3.85.9.9" }

<div class="pgContent"><p>
    Le standard SQL stipule que les contraintes de table et de domaine doivent
    avoir des noms uniques sur le schéma contenant la table ou le domaine.
    <span class="productname">PostgreSQL</span> est laxiste : il requiert
    seulement que le nom des contraintes soit unique parmi les contraintes
    attachées à une table ou un domaine particulier. Néanmoins, cette liberté
    supplémentaire n'existe pas pour les contraintes basées sur des index
    (contraintes <code class="literal">UNIQUE</code>, <code class="literal">PRIMARY KEY</code> et
    <code class="literal">EXCLUDE</code>) parce que l'index associé est nommé de la même
    façon que la contrainte, et les noms d'index doivent être uniques parmi
    toutes les relations du même schéma.
   </p></div>

### Héritage { id="id-1.9.3.85.9.10" }

<div class="pgContent"><p>
    L'héritage multiple via la clause <code class="literal">INHERITS</code> est une
    extension du langage <span class="productname">PostgreSQL</span>. SQL:1999 et
    les versions ultérieures définissent un héritage simple en utilisant une
    syntaxe et des sémantiques différentes. L'héritage style SQL:1999 n'est pas
    encore supporté par <span class="productname">PostgreSQL</span>.
   </p></div>

### Tables sans colonne { id="id-1.9.3.85.9.11" }

<div class="pgContent"><p>
    <span class="productname">PostgreSQL</span> autorise la création de tables sans
    colonne (par exemple, <code class="literal">CREATE TABLE foo();</code>). C'est une
    extension du standard SQL, qui ne le permet pas. Les tables sans colonne ne
    sont pas très utiles mais les interdire conduit à un comportement étrange de
    <code class="command">ALTER TABLE DROP COLUMN</code>. Il est donc plus sage
    d'ignorer simplement cette restriction.
   </p></div>

### Colonnes d'identités multiples { id="id-1.9.3.85.9.12" }

<div class="pgContent"><p>
    <span class="productname">PostgreSQL</span> autorise une table à avoir plus d'une
    colonne d'identité.  le standard spécifie qu'une table peut avoir au plus
    une colonne d'identité.  Cette règle est assouplie principalement pour
    donner plus de flexibilité pour effectuer des changements de schéma ou des
    migrations.  Veuillez noter que la commande <code class="command">INSERT</code>
    supporte uniquement une seule clause de surcharge qui s'appliquent à la
    commande entière, et donc avoir de multiples colonnes d'identités avec des
    comportements différents n'est pas bien supporté.
   </p></div>

### Generated Columns { id="id-1.9.3.85.9.13" }

<div class="pgContent"><p>
    Les options <code class="literal">STORED</code> et <code class="literal">VIRTUAL</code> ne sont
    pas standard mais sont également utilisées dans d'autres implémentations
    SQL. le standard SQL ne spécifie pas de clause de stockage pour les colonnes
    générées.
   </p></div>

### Clause <code class="literal">LIKE</code> { id="id-1.9.3.85.9.14" }

<div class="pgContent"><p>
    Alors qu'une clause <code class="literal">LIKE</code> existe dans le standard SQL,
    beaucoup des options acceptées par <span class="productname">PostgreSQL</span>
    ne sont pas dans le standard, et certaines options du standard ne sont pas
    implémentées dans <span class="productname">PostgreSQL</span>.
   </p></div>

### Clause <code class="literal">WITH</code> { id="id-1.9.3.85.9.15" }

<div class="pgContent"><p>
    La clause <code class="literal">WITH</code> est une extension
    <span class="productname">PostgreSQL</span> ; les paramètres de stockage
    ne sont pas dans le standard.
   </p></div>

### Tablespaces { id="id-1.9.3.85.9.16" }

<div class="pgContent"><p>
    Le concept <span class="productname">PostgreSQL</span> de tablespace n'est
    pas celui du standard. De ce fait, les clauses <code class="literal">TABLESPACE</code>
    et <code class="literal">USING INDEX TABLESPACE</code> sont des extensions.
   </p></div>

### Tables typées { id="id-1.9.3.85.9.17" }

<div class="pgContent"><p>
    Les tables typées implémentent un sous-ensemble du standard SQL. Suivant
    le standard, une table typée a des colonnes correspondant au type
    composite ainsi qu'une autre colonne qui est la <span class="quote">« <span class="quote">colonne
     auto-référente</span> »</span>. <span class="productname">PostgreSQL</span> ne supporte
    pas ces colonnes auto-référentes explicitement.
   </p></div>

### Clause <code class="literal">PARTITION BY</code> { id="id-1.9.3.85.9.18" }

<div class="pgContent"><p>
    La clause<code class="literal">PARTITION BY</code> est une extension
    <span class="productname">PostgreSQL</span> de la norme SQL.
   </p></div>

### Clause <code class="literal">PARTITION OF</code> { id="id-1.9.3.85.9.19" }

<div class="pgContent"><p>
    La clause <code class="literal">PARTITION OF</code> est une extension
    <span class="productname">PostgreSQL</span> de la norme SQL.
   </p></div>

## Voir aussi { id="id-1.9.3.85.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-altertable.html" title="ALTER TABLE"><span class="refentrytitle">ALTER TABLE</span></a>, <a class="xref" href="sql-droptable.html" title="DROP TABLE"><span class="refentrytitle">DROP TABLE</span></a>, <a class="xref" href="sql-createtableas.html" title="CREATE TABLE AS"><span class="refentrytitle">CREATE TABLE AS</span></a>, <a class="xref" href="sql-createtablespace.html" title="CREATE TABLESPACE"><span class="refentrytitle">CREATE TABLESPACE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE SUBSCRIPTION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-createtable.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createtableas.html" title="CREATE TABLE AS">CREATE TABLE AS <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-createtable.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_table.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
