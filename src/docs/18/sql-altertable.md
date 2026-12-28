---
title: "ALTER TABLE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER TABLE</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-altertable.html">17</a> / <a href="../16/sql-altertable.html">16</a> / <a href="../15/sql-altertable.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-altersystem.html" title="ALTER SYSTEM"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER SYSTEM</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-altertable.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altertablespace.html" title="ALTER TABLESPACE">ALTER TABLESPACE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERTABLE"></a><div class="titlepage"></div><a id="id-1.9.3.35.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER TABLE</span>

<div class="pgContent"><p>ALTER TABLE — Modifier la définition d'une table</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ALTER TABLE [ IF EXISTS ] [ ONLY ] <em class="replaceable"><code>nom</code></em> [ * ]
    <em class="replaceable"><code>action</code></em> [, ... ]
ALTER TABLE [ IF EXISTS ] [ ONLY ] <em class="replaceable"><code>nom</code></em> [ * ]
    RENAME [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> TO <em class="replaceable"><code>nouveau_nom_colonne</code></em>
ALTER TABLE [ IF EXISTS ] [ ONLY ] <em class="replaceable"><code>nom</code></em> [ * ]
    RENAME CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> TO <em class="replaceable"><code>nouveau_nom_contrainte</code></em>
ALTER TABLE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER TABLE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
ALTER TABLE ALL IN TABLESPACE <em class="replaceable"><code>nom</code></em> [ OWNED BY <em class="replaceable"><code>nom_rôle</code></em> [, ... ] ]
    SET TABLESPACE <em class="replaceable"><code>nouveau_tablespace</code></em> [ NOWAIT ]
ALTER TABLE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    ATTACH PARTITION <em class="replaceable"><code>nouvelle_partition</code></em> { FOR VALUES <em class="replaceable"><code>spec_limite_partition</code></em> | DEFAULT }
ALTER TABLE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    DETACH PARTITION <em class="replaceable"><code>nouvelle_partition</code></em> [ CONCURRENTLY | FINALIZE ]

<span class="phrase">où <em class="replaceable"><code>action</code></em> fait partie
de :</span>

    ADD [ COLUMN ] [ IF NOT EXISTS ] <em class="replaceable"><code>nom_colonne</code></em> <em class="replaceable"><code>type_donnée</code></em> [ COLLATE <em class="replaceable"><code>collation</code></em> ] [ <em class="replaceable"><code>contrainte_colonne</code></em> [ ... ] ]
    DROP [ COLUMN ] [ IF EXISTS ] <em class="replaceable"><code>nom_colonne</code></em> [ RESTRICT | CASCADE ]
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> [ SET DATA ] TYPE <em class="replaceable"><code>type_donnée</code></em> [ COLLATE <em class="replaceable"><code>collation</code></em> ] [ USING <em class="replaceable"><code>expression</code></em> ]
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET DEFAULT <em class="replaceable"><code>expression</code></em>
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> DROP DEFAULT
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> { SET | DROP } NOT NULL
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET EXPRESSION AS ( <em class="replaceable"><code>expression</code></em> )
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> DROP EXPRESSION [ IF EXISTS ]
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> ADD GENERATED { ALWAYS | BY DEFAULT } AS IDENTITY [ ( <em class="replaceable"><code>options_séquence</code></em> ) ]
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> { SET GENERATED { ALWAYS | BY DEFAULT } | SET <em class="replaceable"><code>option_séquence</code></em> | RESTART [ [ WITH ] <em class="replaceable"><code>valeur_redémarrage</code></em> ] } [...]
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> DROP IDENTITY [ IF EXISTS ]
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET STATISTICS { <em class="replaceable"><code>integer</code></em> | DEFAULT }
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET ( <em class="replaceable"><code>option_attribut</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] )
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> RESET ( <em class="replaceable"><code>option_attribut</code></em> [, ... ] )
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET STORAGE { PLAIN | EXTERNAL | EXTENDED | MAIN | DEFAULT }
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET COMPRESSION <em class="replaceable"><code>méthode_compression</code></em>
    ADD <em class="replaceable"><code>contrainte_table</code></em> [ NOT VALID ]
    ADD <em class="replaceable"><code>contrainte_table_utilisant_index</code></em>
    ALTER CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> [ DEFERRABLE | NOT DEFERRABLE ] [ INITIALLY DEFERRED | INITIALLY IMMEDIATE ] [ ENFORCED | NOT ENFORCED ]
    ALTER CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> [ INHERIT | NO INHERIT ]
    VALIDATE CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em>
    DROP CONSTRAINT [ IF EXISTS ]  <em class="replaceable"><code>nom_contrainte</code></em> [ RESTRICT | CASCADE ]
    DISABLE TRIGGER [ <em class="replaceable"><code>nom_trigger</code></em> | ALL | USER ]
    ENABLE TRIGGER [ <em class="replaceable"><code>nom_trigger</code></em> | ALL | USER ]
    ENABLE REPLICA TRIGGER <em class="replaceable"><code>nom_trigger</code></em>
    ENABLE ALWAYS TRIGGER <em class="replaceable"><code>nom_trigger</code></em>
    DISABLE RULE <em class="replaceable"><code>nom_règle_réécriture</code></em>
    ENABLE RULE <em class="replaceable"><code>nom_règle_réécriture</code></em>
    ENABLE REPLICA RULE <em class="replaceable"><code>nom_règle_réécriture</code></em>
    ENABLE ALWAYS RULE <em class="replaceable"><code>nom_règle_réécriture</code></em>
    DISABLE ROW LEVEL SECURITY
    ENABLE ROW LEVEL SECURITY
    FORCE ROW LEVEL SECURITY
    NO FORCE ROW LEVEL SECURITY
    CLUSTER ON <em class="replaceable"><code>nom_index</code></em>
    SET WITHOUT CLUSTER
    SET WITHOUT OIDS
    SET ACCESS METHOD { <em class="replaceable"><code>nouvelle_méthode_accès</code></em> | DEFAULT }
    SET TABLESPACE <em class="replaceable"><code>nouveau_tablespace</code></em>
    SET { LOGGED | UNLOGGED }
    SET ( <em class="replaceable"><code>paramètre_stockage</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )
    RESET ( <em class="replaceable"><code>paramètre_stockage</code></em> [, ... ] )
    INHERIT <em class="replaceable"><code>table_parent</code></em>
    NO INHERIT <em class="replaceable"><code>table_parent</code></em>
    OF <em class="replaceable"><code>nom_type</code></em>
    NOT OF
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
    REPLICA IDENTITY { DEFAULT | USING INDEX <em class="replaceable"><code>nom_index</code></em> | FULL | NOTHING }

<span class="phrase">et <em class="replaceable"><code>spec_limite_partition</code></em>
vaut :</span>

IN ( <em class="replaceable"><code>expr_limite_partition</code></em> [, ...] ) |
FROM ( { <em class="replaceable"><code>expr_limite_partition</code></em> | MINVALUE | MAXVALUE } [, ...] )
  TO ( { <em class="replaceable"><code>expr_limite_partition</code></em> | MINVALUE | MAXVALUE } [, ...] ) |
WITH ( MODULUS <em class="replaceable"><code>litéral_numérique</code></em>, REMAINDER <em class="replaceable"><code>litéral_numérique</code></em> )

<span class="phrase">et <em class="replaceable"><code>contrainte_colonne</code></em>
vaut :</span>

[ CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> ]
{ NOT NULL [ NO INHERIT ] |
  NULL |
  CHECK ( <em class="replaceable"><code>expression</code></em> ) [ NO INHERIT ] |
  DEFAULT <em class="replaceable"><code>expression_par_défaut</code></em> |
  GENERATED ALWAYS AS ( <em class="replaceable"><code>expr_génération</code></em> ) [ STORED | VIRTUAL ] |
  GENERATED { ALWAYS | BY DEFAULT } AS IDENTITY [ ( <em class="replaceable"><code>options_séquence</code></em> ) ] |
  UNIQUE [ NULLS [ NOT ] DISTINCT ] <em class="replaceable"><code>paramètres_index</code></em> |
  PRIMARY KEY <em class="replaceable"><code>paramètres_index</code></em> |
  REFERENCES <em class="replaceable"><code>table_référencée</code></em> [ ( <em class="replaceable"><code>colonne_référencée</code></em> ) ] [ MATCH FULL | MATCH PARTIAL | MATCH SIMPLE ]
    [ ON DELETE <em class="replaceable"><code>action_referentielle</code></em> ] [ ON UPDATE <em class="replaceable"><code>action_referentielle</code></em> ] }
[ DEFERRABLE | NOT DEFERRABLE ] [ INITIALLY DEFERRED | INITIALLY IMMEDIATE ] [ ENFORCED | NOT ENFORCED ]

<span class="phrase">et <em class="replaceable"><code>contrainte_table</code></em>
vaut :</span>

[ CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> ]
{ CHECK ( <em class="replaceable"><code>expression</code></em> ) [ NO INHERIT ] |
  NOT NULL <em class="replaceable"><code>nom_colonne</code></em> [ NO INHERIT ] |
  UNIQUE [ NULLS [ NOT ] DISTINCT ] ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] [, <em class="replaceable"><code>nom_colonne</code></em> WITHOUT OVERLAPS ] ) <em class="replaceable"><code>parametres_index</code></em> |
  PRIMARY KEY ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] [, <em class="replaceable"><code>nom_colonne</code></em> WITHOUT OVERLAPS ] ) <em class="replaceable"><code>parametres_index</code></em> |
  EXCLUDE [ USING <em class="replaceable"><code>méthode_index</code></em> ] ( <em class="replaceable"><code>élément_exclus</code></em> WITH <em class="replaceable"><code>opérateur</code></em> [, ... ] ) <em class="replaceable"><code>paramètres_index</code></em> [ WHERE ( <em class="replaceable"><code>prédicat</code></em> ) ] |
  FOREIGN KEY ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] [, PERIOD <em class="replaceable"><code>nom_colonne</code></em> ] ) REFERENCES <em class="replaceable"><code>table_ref</code></em> [ ( <em class="replaceable"><code>colonne_ref</code></em> [, ... ]  [, PERIOD <em class="replaceable"><code>colonne_ref</code></em> ] ) ]
    [ MATCH FULL | MATCH PARTIAL | MATCH SIMPLE ] [ ON DELETE <em class="replaceable"><code>action_referentielle</code></em> ] [ ON UPDATE <em class="replaceable"><code>action_referentielle</code></em> ] }
[ DEFERRABLE | NOT DEFERRABLE ] [ INITIALLY DEFERRED | INITIALLY IMMEDIATE ] [ ENFORCED | NOT ENFORCED ]

<span class="phrase">et <em class="replaceable"><code>contrainte_table_utilisant_index</code></em> vaut :</span>

    [ CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> ]
    { UNIQUE | PRIMARY KEY } USING INDEX <em class="replaceable"><code>nom_index</code></em>
    [ DEFERRABLE | NOT DEFERRABLE ] [ INITIALLY DEFERRED | INITIALLY IMMEDIATE ]

<span class="phrase"><em class="replaceable"><code>paramètres_index</code></em> dans les
contraintes <code class="literal">UNIQUE</code>, <code class="literal">PRIMARY KEY</code> et
<code class="literal">EXCLUDE</code> valent :</span>

[ INCLUDE ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] ) ]
[ WITH ( <em class="replaceable"><code>paramètre_stockage</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] ) ]
[ USING INDEX TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em> ]

<span class="phrase"><em class="replaceable"><code>élément_exclus</code></em> dans une
contrainte <code class="literal">EXCLUDE</code> vaut :</span>

{ <em class="replaceable"><code>nom_colonne</code></em> | ( <em class="replaceable"><code>expression</code></em> ) } [ <em class="replaceable"><code>opclass</code></em> ] [ ASC | DESC ] [ NULLS { FIRST | LAST } ]
{ <em class="replaceable"><code>nom_colonne</code></em> | ( <em class="replaceable"><code>expression</code></em> ) } [ COLLATE <em class="replaceable"><code>collation</code></em> ] [ <em class="replaceable"><code>opclass</code></em> [ ( <em class="replaceable"><code>parametre_opclass</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] ) ] ] [ ASC | DESC ] [ NULLS { FIRST | LAST } ]

<span class="phrase"><em class="replaceable"><code>referential_action</code></em> dans une
contrainte <code class="literal">FOREIGN
KEY</code>/<code class="literal">REFERENCES</code> vaut :</span>

{ NO ACTION | RESTRICT | CASCADE | SET NULL [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] ) ] | SET DEFAULT [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] ) ] }
  </pre></div>

## Description { id="id-1.9.3.35.5" }

<div class="pgContent"><p>

   <code class="command">ALTER TABLE</code> modifie la définition d'une table existante.
   Il existe plusieurs variantes décrites après. Il est à noter que le niveau de
   verrouillage requis peut changer pour chaque variante. Un verrou
   <code class="literal">ACCESS EXCLUSIVE</code> est utilisé à moins que le verrou ne soit
   explicitement noté. Quand de multiples sous-commandes sont listées, le
   verrou utilisé sera celui le plus strict requis pour l'ensemble des
   sous-commandes.

   </p><div class="variablelist"><dl class="variablelist"><dt id="SQL-ALTERTABLE-DESC-ADD-COLUMN"><span class="term"><code class="literal">ADD [ COLUMN ] [ IF NOT EXISTS ]</code></span> <a href="#SQL-ALTERTABLE-DESC-ADD-COLUMN" class="id_link">#</a></dt><dd><p>
       Ajoute une nouvelle colonne à la table en utilisant une syntaxe identique
       à celle de <a class="link" href="sql-createtable.html" title="CREATE TABLE"><code class="command">CREATE
       TABLE</code></a>. Si <code class="literal">IF NOT EXISTS</code> est précisée
       et qu'une colonne existe déjà avec ce nom, aucune erreur n'est renvoyée.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-DROP-COLUMN"><span class="term"><code class="literal">DROP [ COLUMN ] [ IF EXISTS ]</code></span> <a href="#SQL-ALTERTABLE-DESC-DROP-COLUMN" class="id_link">#</a></dt><dd><p>
       Supprime une colonne de la table. Les index et les contraintes de table
       référençant cette colonne sont automatiquement supprimés. Les
       statistiques multivarées référençant les colonnes supprimées seront
       également supprimées si la suppression de la colonne avait pour effet de
       réduire le nombre de colonnes dans la statistique à 1. L'option
       <code class="literal">CASCADE</code> doit être utilisée lorsque des objets en
       dehors de la table dépendent de cette colonne, comme par exemple des
       références de clés étrangères ou des vues. Si <code class="literal">IF
       EXISTS</code> est indiqué et que la colonne n'existe pas, aucune
       erreur n'est renvoyée. Dans ce cas, un message d'avertissement est envoyé
       à la place.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-DATA-TYPE"><span class="term"><code class="literal">SET DATA TYPE</code></span> <a href="#SQL-ALTERTABLE-DESC-SET-DATA-TYPE" class="id_link">#</a></dt><dd><p>
       Change le type d'une colonne de la table. Les index et les contraintes
       simples de table qui impliquent la colonne sont automatiquement convertis
       pour utiliser le nouveau type de la colonne en ré-analysant l'expression
       d'origine. La clause optionnelle <code class="literal">COLLATE</code> spécifie une
       collation pour la nouvelle colonne. Si elle est omise, la collation
       utilisée est la collation par défaut pour le nouveau type de la colonne.
       La clause optionnelle <code class="literal">USING</code> précise comment calculer
       la nouvelle valeur de la colonne à partir de l'ancienne ; en cas
       d'omission, la conversion par défaut est identique à une affectation de
       transtypage de l'ancien type vers le nouveau. Une clause
       <code class="literal">USING</code> doit être fournie s'il n'existe pas de
       conversion implicite ou d'assignement entre les deux types.
      </p><p>
       Quand cette clause est utilisée, les statistiques de la colonne sont
       supprimées donc exécuter un <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a> sur cette table
       est recommandé après avoir utilisé cette clause.
       Pour une colonne générée virtuelle, <code class="command">ANALYZE</code> n'est pas
       nécessaire car ces colonnes n'ont jamais de statistiques.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-DROP-DEFAULT"><span class="term"><code class="literal">SET</code>/<code class="literal">DROP DEFAULT</code></span> <a href="#SQL-ALTERTABLE-DESC-SET-DROP-DEFAULT" class="id_link">#</a></dt><dd><p>
       Ajoute ou supprime les valeurs par défaut d'une colonne (où la
       suppression est équivalente à ajouter une valeur par défaut à NULL). La
       nouvelle valeur par défaut s'appliquera uniquement aux prochaines
       requêtes <code class="command">INSERT</code> ou <code class="command">UPDATE</code>. Cela ne
       concerne donc pas les lignes déjà présentes dans la table.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-DROP-NOT-NULL"><span class="term"><code class="literal">SET</code>/<code class="literal">DROP NOT NULL</code></span> <a href="#SQL-ALTERTABLE-DESC-SET-DROP-NOT-NULL" class="id_link">#</a></dt><dd><p>
       Modifie l'autorisation de valeurs NULL.
      </p><p>
       <code class="literal">SET NOT NULL</code> ne peut être utilisé que sur une colonne
       ne comportant aucune valeur <code class="literal">NULL</code>. Normalement, cela
       entraîne une vérification par un parcours complet de la table ;
       cependant, si une contrainte <code class="literal">CHECK</code> valide existe
       prouvant l'impossibilité d'avoir de donnée <code class="literal">NULL</code> dans
       cette colonne, alors le parcours de table n'est pas effectué.
       Si une colonne a une contrainte non NULL invalide,
       <code class="literal">SET NOT NULL</code> la valide.
      </p><p>
       Si cette table est une partition, il n'est pas possible d'effectuer de
       <code class="literal">DROP NOT NULL</code> sur une colonne qui est marquée
       <code class="literal">NOT NULL</code> dans la table parente. Pour supprimer la
       contrainte <code class="literal">NOT NULL</code> de toutes les partitions,
       effectuez un <code class="literal">DROP NOT NULL</code> sur la table parente. Même
       s'il n'y a pas de contrainte <code class="literal">NOT NULL</code> sur la table
       parente, une telle contrainte peut quand même être ajoutée à des
       partitions individuelles, si l'on veut ; ainsi, les enfants peuvent
       refuser les valeurs NULL même si le parent les autorise, mais l'inverse
       n'est pas possible. Il est aussi possible de supprimer la contrainte
       <code class="literal">NOT NULL</code> de seulement (clause <code class="literal">ONLY</code>)
       la table parent, ce qui ne la supprime pas des tables enfants.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-EXPRESSION"><span class="term"><code class="literal">SET EXPRESSION AS</code></span> <a href="#SQL-ALTERTABLE-DESC-SET-EXPRESSION" class="id_link">#</a></dt><dd><p>
       Cette clause remplace l'expression d'une colonne générée. Les données
       existantes d'une colonne générée stockée sont réécrites et toutes
       les modifications futures appliqueront la nouvelle expression.
      </p><p>
       Quand cette forme est utilisée, les statistiques de la colonne
       sont supprimées, donc lancer <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a> sur la table
       est recommandé.
       Pour une colonne générée virtuelle, <code class="command">ANALYZE</code> n'est pas
       nécessaire parce que ces colonnes n'ont pas de statistiques.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-DROP-EXPRESSION"><span class="term"><code class="literal">DROP EXPRESSION [ IF EXISTS ]</code></span> <a href="#SQL-ALTERTABLE-DESC-DROP-EXPRESSION" class="id_link">#</a></dt><dd><p>
       Transforme une colonne générée stockée en une colonne de base. Les
       données existantes dans la colonne sont conservées mais les modifications
       futures n'appliqueront plus l'expression de génération.
      </p><p>
       Cette clause est actuellement uniquement pris en compte pour les
       colonnes générées stockées (pas les virtuelles).
      </p><p>
       Si <code class="literal">DROP EXPRESSION IF EXISTS</code> est spécifié et que la
       colonne n'est pas une colonne générée, aucune erreur ne sera
       remontée. Dans ce cas, un message de notification sera émis à la place.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-GENERATED-IDENTITY"><span class="term"><code class="literal">ADD GENERATED { ALWAYS | BY DEFAULT } AS IDENTITY</code><br /></span><span class="term"><code class="literal">SET GENERATED { ALWAYS | BY DEFAULT }</code><br /></span><span class="term"><code class="literal">DROP IDENTITY [ IF EXISTS ]</code></span> <a href="#SQL-ALTERTABLE-DESC-GENERATED-IDENTITY" class="id_link">#</a></dt><dd><p>
       Modifier une colonne en colonne d'identité ou changer les attributs de
       génération d'une colonne d'identité existante. Voir <a class="link" href="sql-createtable.html" title="CREATE TABLE"><code class="command">CREATE TABLE</code></a> pour
       plus de détails.  Comme pour le <code class="literal">SET DEFAULT</code>, cette
       modification s'appliquera uniquement aux prochaines requêtes
       <code class="command">INSERT</code> et <code class="command">UPDATE</code>. Cela ne concerne
       donc pas les lignes déjà présentes dans la table.
      </p><p>
       Si <code class="literal">DROP IDENTITY IF EXISTS</code> est spécifié et que la
       colonne n'est pas une colonne d'identité, aucune erreur n'est remontée.
       Dans ce cas, un message d'avertissement est affiché à la place.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-SEQUENCE-OPTION"><span class="term"><code class="literal">SET <em class="replaceable"><code>option_séquence</code></em></code><br /></span><span class="term"><code class="literal">RESTART</code></span> <a href="#SQL-ALTERTABLE-DESC-SET-SEQUENCE-OPTION" class="id_link">#</a></dt><dd><p>
       Modifie la séquence associée à une colonne d'identité existante.
       <em class="replaceable"><code>option_sequence</code></em> est une options supportée par
       <a class="link" href="sql-altersequence.html" title="ALTER SEQUENCE"><code class="command">ALTER
       SEQUENCE</code></a> tout comme <code class="literal">INCREMENT BY</code>.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-STATISTICS"><span class="term"><code class="literal">SET STATISTICS</code></span> <a href="#SQL-ALTERTABLE-DESC-SET-STATISTICS" class="id_link">#</a></dt><dd><p>
       Permet de modifier la cible de collecte de statistiques par colonne
       pour les opérations ultérieures de calcul statistiques sur les données
       (<a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a>).
       La cible prend une valeur entre 0 et 10000. La configurer à
       <code class="literal">DEFAULT</code> revient à utiliser la cible par défaut
       de l'instance (<a class="xref" href="runtime-config-query.html#GUC-DEFAULT-STATISTICS-TARGET">default_statistics_target</a>).
       (Configurer à la valeur -1 était l'ancienne façon de faire la même
       chose.) Pour plus d'informations sur
       l'utilisation des statistiques par le planificateur de requêtes de
       <span class="productname">PostgreSQL</span>, voir <a class="xref" href="planner-stats.html" title="14.2. Statistiques utilisées par le planificateur">Section 14.2</a>.
      </p><p>
       <code class="literal">SET STATISTICS</code> acquiert un verrou <code class="literal">SHARE
       UPDATE EXCLUSIVE</code>.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-ATTRIBUTE-OPTION"><span class="term"><code class="literal">SET ( <em class="replaceable"><code>option_attribut</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] )</code><br /></span><span class="term"><code class="literal">RESET ( <em class="replaceable"><code>option_attribut</code></em> [, ... ] )</code></span> <a href="#SQL-ALTERTABLE-DESC-SET-ATTRIBUTE-OPTION" class="id_link">#</a></dt><dd><p>
       Cette syntaxe permet de configurer ou de réinitialiser des propriétés.
       Actuellement, les seules propriétés acceptées sont
       <code class="literal">n_distinct</code> et <code class="literal">n_distinct_inherited</code>,
       qui surchargent l'estimation du nombre de valeurs distinctes calculé par
       <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a>.
       <code class="literal">n_distinct</code> affecte les
       statistiques de la table elle-même alors que
       <code class="literal">n_distinct_inherited</code> affecte les statistiques
       récupérées pour la table et les tables en héritant, ainsi que pour les
       statistiques récupérées sur les tables partitionnées. Si la valeur
       indiquée est une valeur positive, l'optimiseur de requêtes supposera que
       la colonne contient exactement le nombre spécifié de valeurs distinctes
       non NULL. Des valeurs non entières peuvent aussi être indiquées en
       utilisant des valeurs entre 0 et une valeur supérieure ou égale à -1. Ceci
       indique à l'optimiseur que l'estimation du nombre de valeurs distinctes se
       fait en multipliant la valeur absolue du nombre indique par le nombre
       estimé de lignes dans la table. Par exemple, une valeur de -1 indique que
       toutes les valeurs de la colonne sont distinctes alors qu'une valeur de
       -0,5 indique que chaque valeur apparaît deux fois en moyenne. Ceci peut
       être utile quand la taille d'une table change dans le temps. Pour plus
       d'informations sur l'utilisation des statistiques par l'optimiseur de
       requêtes de <span class="productname">PostgreSQL</span>, référez-vous à <a class="xref" href="planner-stats.html" title="14.2. Statistiques utilisées par le planificateur">Section 14.2</a>.
      </p><p>
       Changer les options d'une propriété nécessite un verrou <code class="literal">SHARE
       UPDATE EXCLUSIVE</code>.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-STORAGE"><span class="term"><code class="literal">SET STORAGE</code><br /></span><span class="term">
      <code class="literal">SET STORAGE { PLAIN | EXTERNAL | EXTENDED | MAIN | DEFAULT }</code>
      <a id="id-1.9.3.35.5.2.3.12.2.2" class="indexterm"></a>
     </span> <a href="#SQL-ALTERTABLE-DESC-SET-STORAGE" class="id_link">#</a></dt><dd><p>
       Modifie le mode de stockage pour une colonne. Cela permet de contrôler si
       cette colonne est conservée en ligne ou dans une deuxième table, appelée
       table TOAST, et si les données sont ou non compressées.
       <code class="literal">PLAIN</code>, en ligne, non compressé, est utilisé pour les
       valeurs de longueur fixe, comme les <code class="type">integer</code>.
       <code class="literal">MAIN</code> convient pour les données en ligne,
       compressibles. Écrire <code class="literal">DEFAULT</code> configure le mode de
       stockage au mode par défaut du type de données de la colonne.
       <code class="literal">EXTENDED</code> est la valeur par défaut pour la plupart des
       types de données qui acceptent un stockage différent de
       <code class="literal">PLAIN</code>. L'utilisation d'<code class="literal">EXTERNAL</code>
       permet d'accélérer les opérations d'extraction de sous-chaînes sur les
       très grosses valeurs de types <code class="type">text</code> et <code class="type">bytea</code>
       mais utilise plus d'espace de stockage. <code class="literal">ALTER TABLE ... SET
       STORAGE</code> ne
       modifie rien dans la table ; il configure la stratégie à poursuivre
       lors des mises à jour suivantes des tables. Voir <a class="xref" href="storage-toast.html" title="66.2. TOAST">Section 66.2</a> pour plus d'informations.
      </p><p>
       Bien que la plupart des formes de <code class="literal">ADD <em class="replaceable"><code>contrainte_table</code></em></code> nécessite un
       verrou <code class="literal">ACCESS EXCLUSIVE</code>, <code class="literal">ADD FOREIGN
       KEY</code> nécessite seulement un verrou <code class="literal">SHARE ROW
       EXCLUSIVE</code>. Notez que <code class="literal">ADD FOREIGN KEY</code>
       nécessite aussi un verrou <code class="literal">SHARE ROW EXCLUSIVE</code> sur la
       table référencée, en plus du verrou sur la table où la contrainte est
       déclarée.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-COMPRESSION"><span class="term">
     <code class="literal">SET COMPRESSION <em class="replaceable"><code>méthode_compression</code></em></code>
    </span> <a href="#SQL-ALTERTABLE-DESC-SET-COMPRESSION" class="id_link">#</a></dt><dd><p>
      Cette clause configure la méthode de compression pour une colonne,
      déterminant comment les valeurs insérées dans le futur seront compressées
      (si le mode de stockage permet la compression). Ceci ne cause pas la
      réécriture de la table, donc les données existantes pourraient toujours
      être compressées avec les autres méthodes de compression. Si la table est
      restaurée avec <span class="application">pg_restore</span>, alors toutes les
      valeurs sont réécrites avec la méthode de compression configurée.
      Néanmoins, quand les données sont insérées à partir d'une autre relation
      (par exemple par <code class="command">INSERT ... SELECT</code>), les valeurs de la
      table source ne sont pas forcément détoastées, donc toute donnée
      précédemment compressée pourrait conserver sa méthode de compression
      existante, plutôt que d'être recompressée avec la méthode de compression
      de la colonne cible. Les méthodes de compression supportées sont
      <code class="literal">pglz</code> et <code class="literal">lz4</code>.
      (<code class="literal">lz4</code> est disponible seulement si
      <code class="option">--with-lz4</code> a été utilisé lors de la compilation de
      <span class="productname">PostgreSQL</span>.) De plus, <em class="replaceable"><code>méthode_compression</code></em> peut valoir
      <code class="literal">default</code>, ce qui sélectionne le comportement par défaut
      consistant à lire la valeur du paramètre <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TOAST-COMPRESSION">default_toast_compression</a> lors de l'insertion de données
      pour déterminer la méthode à utiliser.
     </p></dd><dt id="SQL-ALTERTABLE-DESC-ADD-TABLE-CONSTRAINT"><span class="term"><code class="literal">ADD <em class="replaceable"><code>contrainte_table</code></em>
       [ NOT VALID ]</code></span> <a href="#SQL-ALTERTABLE-DESC-ADD-TABLE-CONSTRAINT" class="id_link">#</a></dt><dd><p>
       Ajoute une nouvelle contrainte à une table en utilisant une syntaxe
       identique à <a class="link" href="sql-createtable.html" title="CREATE TABLE"><code class="command">CREATE
       TABLE</code></a>, plus l'option <code class="literal">NOT VALID</code>, qui
       est actuellement seulement autorisée pour les contraintes de type clé
       étrangère, les contraintes <code class="literal">CHECK</code> et les contraintes
       NOT NULL.
      </p><p>
       Normalement, cette clause entraîne un parcours complet de la table pour
       vérifier que les lignes pré-existantes satisfont la nouvelle contrainte.
       Mais si l'option <code class="literal">NOT VALID</code> est utilisée, cette
       opération potentiellement longue n'est pas effectuée. Cette contrainte
       sera néanmoins toujours vérifiée pour les nouvelles insertions ou
       modifications de données (c'est-à-dire que ces ordres échoueront s'il n'y
       a pas de ligne correspondante dans la table de référence pour une clé
       étrangère ou si la nouvelle ligne ne satisfait pas la condition d'une
       contrainte de vérification). La base de données ne considérera pas la
       contrainte comme entièrement vérifiée pour toutes les lignes tant qu'une
       validation effectuée par l'ordre <code class="literal">VALIDATE CONSTRAINT</code>
       n'aura pas été effectuée. Voir <a class="xref" href="sql-altertable.html#SQL-ALTERTABLE-NOTES" title="Notes">Notes</a>
       ci-dessous pour plus d'informations sur l'utilisation de l'option
       <code class="literal">NOT VALID</code>.
      </p><p>
       L'ajout d'une contrainte de clé étrangère requiert un verrou
       <code class="literal">SHARE ROW EXCLUSIVE</code> sur la table référencée, en plus
       du verrou sur la table bénéficiant de la nouvelle contrainte.
      </p><p>
       Des restrictions supplémentaires s'appliquent quand des contraintes
       d'unicité ou des clés primaires sont ajoutées à des tables partitionnées.
       Voir <a class="link" href="sql-createtable.html" title="CREATE TABLE"><code class="command">CREATE
       TABLE</code></a>.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-ADD-TABLE-CONSTRAINT-USING-INDEX"><span class="term"><code class="literal">ADD <em class="replaceable"><code>contrainte_table_utilisant_index</code></em></code></span> <a href="#SQL-ALTERTABLE-DESC-ADD-TABLE-CONSTRAINT-USING-INDEX" class="id_link">#</a></dt><dd><p>
       Cette forme ajoute une nouvelle contrainte <code class="literal">PRIMARY KEY</code>
       ou <code class="literal">UNIQUE</code> sur une table, basée sur un index unique
       existant auparavant. Toutes les colonnes de l'index sont incluses dans la
       contrainte.
      </p><p>
       Cet index ne peut pas être un index partiel, ni être sur des expressions
       de colonnes. De plus, il doit être un index b-tree avec un ordre de tri
       par défaut. Ces restrictions assurent que cet index soit équivalent à un
       index qui aurait été créé par une commande standard <code class="literal">ADD PRIMARY
       KEY</code> ou <code class="literal">ADD UNIQUE</code>.
      </p><p>
       Si vous précisez <code class="literal">PRIMARY KEY</code>, et que les colonnes de
       l'index ne sont pas déjà spécifiées comme <code class="literal">NOT NULL</code>,
       alors la commande va tenter d'appliquer la commande <code class="literal">ALTER COLUMN
       SET NOT NULL</code> sur chacune de ces colonnes. Cela nécessite un
       parcours complet de la table pour vérifier que la ou les colonne(s) ne
       contiennent pas de NULL. Dans tous les autres cas, c'est une opération
       rapide.
      </p><p>
       Si un nom de contrainte est fourni, alors l'index sera renommé afin de
       correspondre au nom de la contrainte. Sinon la contrainte sera nommée
       comme l'index.
      </p><p>
       Une fois que la commande est exécutée, l'index est <span class="quote">« <span class="quote">possédé</span> »</span>
       par la contrainte, comme si l'index avait été construit par une commande
       <code class="literal">ADD PRIMARY KEY</code> ou <code class="literal">ADD UNIQUE</code>
       ordinaire. En particulier, supprimer la contrainte fait également
       disparaître l'index.
      </p><p>
       Cette syntaxe n'est actuellement pas supportée sur les tables
       partitionnées.
      </p><div class="note"><h3 class="title">Note</h3><p>
        Ajouter une contrainte en utilisant un index existant peut être utile
        dans les situations où il faut ajouter une nouvelle contrainte, sans
        bloquer les mises à jour de table trop longtemps. Pour faire cela, créez
        l'index avec <code class="command">CREATE UNIQUE INDEX CONCURRENTLY</code>, puis
        convertissez-la en une contrainte en utilisant cette
        syntaxe. Voir l'exemple ci-dessous.
       </p></div></dd><dt id="SQL-ALTERTABLE-DESC-ALTER-CONSTRAINT"><span class="term"><code class="literal">ALTER CONSTRAINT</code></span> <a href="#SQL-ALTERTABLE-DESC-ALTER-CONSTRAINT" class="id_link">#</a></dt><dd><p>
       Cette forme modifie les propriétés d'une contrainte précédemment créée.
       Pour le moment, seules les contraintes de clés étrangères peuvent être
       modifiées de cette façon, mais voir plus bas.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-ALTER-CONSTRAINT-INHERIT"><span class="term"><code class="literal">ALTER CONSTRAINT ... INHERIT</code><br /></span><span class="term"><code class="literal">ALTER CONSTRAINT ... NO INHERIT</code></span> <a href="#SQL-ALTERTABLE-DESC-ALTER-CONSTRAINT-INHERIT" class="id_link">#</a></dt><dd><p>
       Ces formes modifient une contrainte héritable pour qu'elle devienne
       non héritable, et inversement. Seules les contraintes NOT NULL peuvent
       être modifiées de cette façon actuellement. En plus de changer le
       statut d'héritage de la contrainte, dans le cas où une contrainte non
       héritable est marquée comme héritable, si la table a des enfants, une
       contrainte équivalent leur sera ajoutée. Si une contrainte héritable est
       marquée non héritable sur une table avec des enfants, la contrainte
       correspondante sur les enfants sera marquée comme plus héritée, mais pas
       supprimée.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-VALIDATE-CONSTRAINT"><span class="term"><code class="literal">VALIDATE CONSTRAINT</code></span> <a href="#SQL-ALTERTABLE-DESC-VALIDATE-CONSTRAINT" class="id_link">#</a></dt><dd><p>
       Cette forme valide une contrainte de type clé étrangère, une contrainte
       CHECK ou une contrainte NOT NULL, qui a été précédemment créée avec la
       clause <code class="literal">NOT
       VALID</code>. Elle le fait en parcourant la table pour s'assurer
       qu'il n'existe aucune ligne pour laquelle la contrainte n'est pas
       la contrainte est déjà marquée valide, cette clause ne
       fait rien. (Voir <a class="xref" href="sql-altertable.html#SQL-ALTERTABLE-NOTES" title="Notes">Notes</a> ci-dessous pour
       une explication sur l'utilisation de cette commande.)
      </p><p>
       Cette commande récupère un verrou de type <code class="literal">SHARE UPDATE
       EXCLUSIVE</code>.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-DROP-CONSTRAINT"><span class="term"><code class="literal">DROP CONSTRAINT [ IF EXISTS ]</code></span> <a href="#SQL-ALTERTABLE-DESC-DROP-CONSTRAINT" class="id_link">#</a></dt><dd><p>
       Supprime la contrainte de table précisée, ainsi que tout index
       sous-jacent de la contrainte. Si <code class="literal">IF EXISTS</code> est
       précisé et que la contrainte n'existe pas, aucune erreur n'est renvoyée.
       Par contre, un message d'avertissement est lancé.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-DISABLE-ENABLE-TRIGGER"><span class="term"><code class="literal">DISABLE</code>/<code class="literal">ENABLE [ REPLICA | ALWAYS ] TRIGGER</code></span> <a href="#SQL-ALTERTABLE-DESC-DISABLE-ENABLE-TRIGGER" class="id_link">#</a></dt><dd><p>
       Configure l'exécution des triggers définis sur la table. Un trigger
       désactivé est toujours connu par le système mais n'est plus exécuté
       lorsque l'événement trigger survient. Pour un trigger retardé, le
       statut d'activité est vérifié au moment où survient l'événement, et non
       quand la fonction du trigger est réellement exécutée. Il est possible de
       désactiver ou d'activer un trigger spécifique (précisé par son nom), tous
       les triggers d'une table ou seulement les triggers utilisateur de cette
       table (cette option exclut les triggers générés en interne pour gérer les
       contraintes comme ceux utilisés pour implanter les contraintes de clés
       étrangères ou les contraintes déferrés uniques ou d'exclusion).
       Désactiver ou activer les triggers implicites de contraintes requiert des
       droits de superutilisateur ; cela doit se faire avec précaution car
       l'intégrité de la contrainte ne peut pas être garantie si les triggers ne
       sont pas exécutés.
      </p><p>
       Le mécanisme de déclenchement des triggers est aussi affecté par la
       variable de configuration <a class="xref" href="runtime-config-client.html#GUC-SESSION-REPLICATION-ROLE">session_replication_role</a>.
       Les triggers activés (<code class="literal">ENABLE</code>, par défaut) se
       déclencheront quand le rôle de réplication est <span class="quote">« <span class="quote">origin</span> »</span> (la
       valeur par défaut) ou <span class="quote">« <span class="quote">local</span> »</span>. Les triggers configurés
       <code class="literal">ENABLE REPLICA</code> se déclencheront seulement si la
       session est en mode <span class="quote">« <span class="quote">replica</span> »</span> et les triggers
       <code class="literal">ENABLE ALWAYS</code> se déclencheront à chaque fois, quelque
       soit le rôle de réplication.
      </p><p>
       L'effet de ce mécanisme est que, dans la configuration par défaut, les
       triggers ne se déclenchent pas sur les replicas. Ceci est utile parce que
       si un trigger est utilisé sur l'origine pour propager des données entre
       des tables, alors le système de réplication va aussi répliquer les
       données propagées, et le trigger ne devrait pas être exécuté une deuxième
       fois sur le serveur secondaire car cela amènerait à une duplication.
       Néanmoins, si un trigger est utilisé pour une autre raison comme la
       création d'alertes externes, il pourrait être approprié de le configurer
       à <code class="literal">ENABLE ALWAYS</code> pour qu'il puisse être exécuté sur les
       serveurs secondaires.
      </p><p>
       Quand cette commande s'applique à une table partitionnée, les états des
       triggers clones correspondant dans les partitions sont aussi mis à jour,
       sauf si <code class="literal">ONLY</code> est indiqué.
      </p><p>
       Cette commande acquiert un verrou <code class="literal">SHARE ROW EXCLUSIVE</code>.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-DISABLE-ENABLE-RULE"><span class="term"><code class="literal">DISABLE</code>/<code class="literal">ENABLE [ REPLICA | ALWAYS ] RULE</code></span> <a href="#SQL-ALTERTABLE-DESC-DISABLE-ENABLE-RULE" class="id_link">#</a></dt><dd><p>
       Ces formes configurent le déclenchement des règles de réécriture
       appartenant à la table. Une règle désactivée est toujours connue par le
       système mais non appliquée lors de la réécriture de la requête. La
       sémantique est identique celles des triggers activés/désactivés. Cette
       configuration est ignorée pour les règles <code class="literal">ON SELECT</code>
       qui sont toujours appliqués pour conserver le bon fonctionnement des vues
       même si la session actuelle n'est pas dans le rôle de réplication par
       défaut.
      </p><p>
       Le mécanisme d'exécution d'une règle est aussi affecté par la variable de
       configuration <a class="xref" href="runtime-config-client.html#GUC-SESSION-REPLICATION-ROLE">session_replication_role</a>, de façon
       identique aux triggers comme décrit ci-dessus.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-DISABLE-ENABLE-ROW-LEVEL-SECURITY"><span class="term"><code class="literal">DISABLE</code>/<code class="literal">ENABLE ROW LEVEL SECURITY</code></span> <a href="#SQL-ALTERTABLE-DESC-DISABLE-ENABLE-ROW-LEVEL-SECURITY" class="id_link">#</a></dt><dd><p>
       Ces clauses contrôlent l'application des politiques de sécurité de lignes
       appartenant à la table. Si activé et qu'aucune politique n'existe pour la
       table, alors une politique de refus est appliqué par défaut. Notez que
       les politiques peuvent exister pour une table même si la sécurité niveau
       ligne est désactivée. Dans ce cas, les politiques ne seront
       <span class="emphasis"><em>pas</em></span> appliquées, elles seront ignorées. Voir aussi
       <a class="link" href="sql-createpolicy.html" title="CREATE POLICY"><code class="command">CREATE POLICY</code></a>.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-FORCE-ROW-LEVEL-SECURITY"><span class="term"><code class="literal">NO FORCE</code>/<code class="literal">FORCE ROW LEVEL SECURITY</code></span> <a href="#SQL-ALTERTABLE-DESC-FORCE-ROW-LEVEL-SECURITY" class="id_link">#</a></dt><dd><p>
       Ces clauses contrôlent l'application des politiques de sécurité niveau
       ligne appartenant à la table quand l'utilisateur est le propriétaire de
       la table. Si activé, les politiques de sécurité au niveau ligne seront
       appliquées quand l'utilisateur est le propriétaire de la table. S'il est
       désactivé (ce qui est la configuration par défaut), alors la sécurité
       niveau ligne ne sera pas appliquée quand l'utilisateur est le
       propriétaire de la table. Voir aussi <a class="link" href="sql-createpolicy.html" title="CREATE POLICY"><code class="command">CREATE POLICY</code></a>.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-CLUSTER-ON"><span class="term"><code class="literal">CLUSTER ON</code></span> <a href="#SQL-ALTERTABLE-DESC-CLUSTER-ON" class="id_link">#</a></dt><dd><p>
       Sélectionne l'index par défaut pour les prochaines opérations <a class="link" href="sql-cluster.html" title="CLUSTER"><code class="command">CLUSTER</code></a>. La table n'est
       pas réorganisée.
      </p><p>
       Changer les options de cluster nécessite un verrou <code class="literal">SHARE UPDATE
       EXCLUSIVE</code>.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-WITHOUT-CLUSTER"><span class="term"><code class="literal">SET WITHOUT CLUSTER</code></span> <a href="#SQL-ALTERTABLE-DESC-SET-WITHOUT-CLUSTER" class="id_link">#</a></dt><dd><p>
       Supprime de la table la spécification d'index <a class="link" href="sql-cluster.html" title="CLUSTER"><code class="command">CLUSTER</code></a> la plus récemment
       utilisée. Cela agit sur les opérations de réorganisation suivantes qui ne
       spécifient pas d'index.
      </p><p>
       Changer les options de cluster nécessite un verrou <code class="literal">SHARE UPDATE
       EXCLUSIVE</code>.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-WITHOUT-OIDS"><span class="term"><code class="literal">SET WITHOUT OIDS</code></span> <a href="#SQL-ALTERTABLE-DESC-SET-WITHOUT-OIDS" class="id_link">#</a></dt><dd><p>
       Cette syntaxe permet de supprimer les colonnes système
       <code class="literal">oid</code>. Comme les colonnes système
       <code class="literal">oid</code> ne peuvent plus être ajoutées, cette clause n'a
       aucun effet.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-ACCESS-METHOD"><span class="term"><code class="literal">SET ACCESS METHOD</code></span> <a href="#SQL-ALTERTABLE-DESC-SET-ACCESS-METHOD" class="id_link">#</a></dt><dd><p>
       Cette clause modifie la méthode d'accès de la table en la réécrivant
       en utilisant la méthode d'accès indiquée ; indiquer
       <code class="literal">DEFAULT</code> sélectionne la méthode d'accès configurée
       avec le paramètre <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TABLE-ACCESS-METHOD">default_table_access_method</a>.
       Voir <a class="xref" href="tableam.html" title="Chapitre 62. Définition de l'interface des méthodes d'accès aux tables">Chapitre 62</a> pour plus d'informations.
      </p><p>
       Quand c'est utilisée sur une table partitionnée, il n'y a pas de
       données à réécrire, mais les partitions créées après utiliseront par
       défaut la méthode d'accès indiquée, sauf si elle est surchargée avec
       une clause <code class="literal">USING</code>. Indiquer
       <code class="varname">DEFAULT</code> supprime la valeur précédente, les futures
       partitions utilisant alors la valeur configurée avec
       <code class="varname">default_table_access_method</code>.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-TABLESPACE"><span class="term"><code class="literal">SET TABLESPACE</code></span> <a href="#SQL-ALTERTABLE-DESC-SET-TABLESPACE" class="id_link">#</a></dt><dd><p>
       Cette clause remplace le tablespace de la table par le tablespace
       indiqué, et déplace les fichiers de données associés à la table vers le
       nouveau tablespace. Les index de la table, s'il y en a, ne sont pas
       déplacés mais ils peuvent l'être avec des commandes <code class="literal">SET
       TABLESPACE</code> séparées. Quand cette clause est appliquée à une
       table partitionnée, aucune partition pré-existante n'est déplacée.
       Cependant, toute partition créée ensuite avec l'ordre <code class="command">CREATE
       TABLE PARTITION OF</code> utilisera ce tablespace, à moins qu'une
       autre clause <code class="literal">TABLESPACE</code> ne soit utilisée pour la
       remplacer.
      </p><p>
       Toutes les tables de la base de donnée d'un tablespace peuvent être
       déplacées en utilisant la clause <code class="literal">ALL IN TABLESPACE</code>, ce
       qui verrouillera toutes les tables pour les déplacer une par une. Cette
       clause supporte aussi <code class="literal">OWNED BY</code>, qui déplacera
       seulement les tables appartenant aux rôles spécifiées. Si l'option
       <code class="literal">NOWAIT</code> est précisée, alors la commande échouera si
       elle est incapable d'acquérir tous les verrous requis immédiatement.
       Notez que les catalogues systèmes ne sont pas déplacés par cette
       commande, donc utilisez <code class="command">ALTER DATABASE</code> ou des appels
       explicites à <code class="command">ALTER TABLE</code> si désiré. Les tables du
       schéma <code class="literal">information_schema</code> ne sont pas considérées
       comme faisant partie des catalogues systèmes et seront donc déplacées.
       Voir aussi <a class="link" href="sql-createtablespace.html" title="CREATE TABLESPACE"><code class="command">CREATE
       TABLESPACE</code></a>.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-LOGGED-UNLOGGED"><span class="term"><code class="literal">SET { LOGGED | UNLOGGED }</code></span> <a href="#SQL-ALTERTABLE-DESC-SET-LOGGED-UNLOGGED" class="id_link">#</a></dt><dd><p>
       Cette clause modifie le statut journalisé/non journalisé d'une table
       (voir <a class="xref" href="sql-createtable.html#SQL-CREATETABLE-UNLOGGED"><code class="literal">UNLOGGED</code></a>). Cela ne peut pas
       s'appliquer à une table temporaire.
      </p><p>
       Ceci modifie aussi la persistance de toute séquence liée à la table (pour
       des colonnes d'identité ou des colonnes de type serial). Néanmoins, il
       est aussi possible de modifier la persistance de telles séquences
       séparément.
      </p><p>
       Cette forme n'est pas prise en compte pour les tables partitionnées.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-STORAGE-PARAMETER"><span class="term"><code class="literal">SET ( <em class="replaceable"><code>paramètre_stockage</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )</code></span> <a href="#SQL-ALTERTABLE-DESC-SET-STORAGE-PARAMETER" class="id_link">#</a></dt><dd><p>
       Cette forme modifie un ou plusieurs paramètres de stockage pour la table.
       Voir <a class="xref" href="sql-createtable.html#SQL-CREATETABLE-STORAGE-PARAMETERS" title="Paramètres de stockage">Paramètres de stockage</a> dans la
       documentation de <a class="link" href="sql-createtable.html" title="CREATE TABLE"><code class="command">CREATE
       TABLE</code></a> pour les détails sur les paramètres disponibles.
       Le contenu de la table ne sera pas modifié immédiatement par cette
       commande ; en fonction du paramètre, il pourra s'avérer nécessaire
       de réécrire la table pour obtenir les effets désirés. Ceci peut se faire
       avec <a class="link" href="sql-vacuum.html" title="VACUUM"><code class="command">VACUUM FULL</code></a>,
       <a class="link" href="sql-cluster.html" title="CLUSTER"><code class="command">CLUSTER</code></a> ou une des
       formes d'<code class="command">ALTER TABLE</code> qui force une réécriture de la
       table. Pour les paramètres liés à l'optimiseur, les changements prendront
       effet à partir de la prochaine fois que la table est verrouillée, donc
       les requêtes en cours d'exécution ne seront pas affectées.
      </p><p>
       Un verrou de type <code class="literal">SHARE UPDATE EXCLUSIVE</code> sera acquis
       pour les paramètre de stockage fillfactor, toast et autovacuum, ainsi que
       le paramètre lié à l'optimiseur <code class="varname">parallel_workers</code>.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-RESET-STORAGE-PARAMETER"><span class="term"><code class="literal">RESET ( <em class="replaceable"><code>paramètre_stockage</code></em> [, ... ] )</code></span> <a href="#SQL-ALTERTABLE-DESC-RESET-STORAGE-PARAMETER" class="id_link">#</a></dt><dd><p>
       Cette forme réinitialise un ou plusieurs paramètres de stockage à leur
       valeurs par défaut. Comme avec <code class="literal">SET</code>, une réécriture de
       table pourrait être nécessaire pour mettre à jour entièrement la table.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-INHERIT"><span class="term"><code class="literal">INHERIT <em class="replaceable"><code>table_parent</code></em></code></span> <a href="#SQL-ALTERTABLE-DESC-INHERIT" class="id_link">#</a></dt><dd><p>
       Cette forme ajoute la table cible comme nouvel enfant à la table parent
       indiquée. En conséquence, les requêtes concernant le parent ajouteront
       les enregistrements de la table cible. Pour être ajoutée en tant
       qu'enfant, la table cible doit déjà contenir toutes les colonnes de la
       table parent (elle peut avoir des colonnes supplémentaires). Les colonnes
       doivent avoir des types qui correspondent.
      </p><p>
       De plus, toutes les contraintes, <code class="literal">CHECK</code> et
       <code class="literal">NOT NULL</code> sur le parent doivent aussi exister sur
       l'enfant, sauf celles marquées non héritables (autrement dit, créer avec
       <code class="literal">ALTER TABLE ... ADD CONSTRAINT ... NO INHERIT</code>), qui
       sont ignorées. Toutes les contraintes sur les tables filles ne doivent
       pas être marquées comme non héritables. Actuellement,
       les contraintes <code class="literal">UNIQUE</code>, <code class="literal">PRIMARY KEY</code>
       et <code class="literal">FOREIGN KEY</code> ne sont pas prises en compte mais ceci
       pourrait changer dans le futur.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-NO-INHERIT"><span class="term"><code class="literal">NO INHERIT <em class="replaceable"><code>table_parent</code></em></code></span> <a href="#SQL-ALTERTABLE-DESC-NO-INHERIT" class="id_link">#</a></dt><dd><p>
       Cette forme supprime une table cible de la liste des enfants de la table
       parent indiquée. Les requêtes envers la table parent n'incluront plus
       les enregistrements de la table cible.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-OF"><span class="term"><code class="literal">OF <em class="replaceable"><code>nom_type</code></em></code></span> <a href="#SQL-ALTERTABLE-DESC-OF" class="id_link">#</a></dt><dd><p>
       Cette forme lie la table à un type composite comme si la commande
       <code class="command">CREATE TABLE OF</code> l'avait créée. La liste des noms de
       colonnes et leurs types doivent correspondre précisément à ceux du type
       composite. La table ne doit pas hériter d'une autre table. Ces
       restrictions garantissent que la commande <code class="command">CREATE TABLE
       OF</code> pourrait permettre la définition d'une table équivalente.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-NOT-OF"><span class="term"><code class="literal">NOT OF</code></span> <a href="#SQL-ALTERTABLE-DESC-NOT-OF" class="id_link">#</a></dt><dd><p>
       Cette forme dissocie une table typée de son type.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-OWNER-TO"><span class="term"><code class="literal">OWNER</code></span> <a href="#SQL-ALTERTABLE-DESC-OWNER-TO" class="id_link">#</a></dt><dd><p>
       Change le propriétaire d'une table, d'une séquence, d'une vue, d'une vue
       matérialisée ou d'une table distante. Le nouveau propriétaire est celui
       passé en paramètre.
      </p></dd><dt id="SQL-ALTERTABLE-REPLICA-IDENTITY"><span class="term"><code class="literal">REPLICA IDENTITY</code></span> <a href="#SQL-ALTERTABLE-REPLICA-IDENTITY" class="id_link">#</a></dt><dd><p>
       Cette forme change l'information écrite dans les journaux de transactions
       permettant d'identifier les lignes qui sont mises à jour ou supprimées.
       Dans la plupart des cas, l'ancienne valeur de chaque colonne ne sera
       enregistrée que si elle diffère de la nouvelle valeur ; néanmoins,
       si l'ancienne valeur est enregistrée extérieurement, elle est toujours
       tracée qu'elle soit modifiée ou pas. Cette option n'a pas d'effet quand
       la réplication logique est utilisée.

       </p><div class="variablelist"><dl class="variablelist"><dt id="SQL-ALTERTABLE-REPLICA-IDENTITY-DEFAULT"><span class="term"><code class="literal">DEFAULT</code></span> <a href="#SQL-ALTERTABLE-REPLICA-IDENTITY-DEFAULT" class="id_link">#</a></dt><dd><p>
           Enregistre les anciennes valeurs de toutes les colonnes de la clé
           primaire. C'est la valeur par défaut pour les tables
           non systèmes.
           Quand il n'y a plus de clé primaire, le comportement est
          identique à <code class="literal">NOTHING</code>.
          </p></dd><dt id="SQL-ALTERTABLE-REPLICA-IDENTITY-USING-INDEX"><span class="term"><code class="literal">USING INDEX <em class="replaceable"><code>nom_index</code></em></code></span> <a href="#SQL-ALTERTABLE-REPLICA-IDENTITY-USING-INDEX" class="id_link">#</a></dt><dd><p>
           Enregistre les anciennes valeurs des colonnes couvertes par l'index
           nommé, qui doit être d'unicité, non partiel, non déferrable, et
           inclure seulement des colonnes marquées <code class="literal">NOT NULL</code>.
           Si cet index est supprimé, le comportement est identique à
           <code class="literal">NOTHING</code>.
          </p></dd><dt id="SQL-ALTERTABLE-REPLICA-IDENTITY-FULL"><span class="term"><code class="literal">FULL</code></span> <a href="#SQL-ALTERTABLE-REPLICA-IDENTITY-FULL" class="id_link">#</a></dt><dd><p>
           Enregistre les anciennes valeurs de toutes les colonnes de la ligne.
          </p></dd><dt id="SQL-ALTERTABLE-REPLICA-IDENTITY-NOTHING"><span class="term"><code class="literal">NOTHING</code></span> <a href="#SQL-ALTERTABLE-REPLICA-IDENTITY-NOTHING" class="id_link">#</a></dt><dd><p>
           N'enregistre aucune information sur l'ancienne ligne. C'est la valeur
           par défaut pour les tables systèmes.
          </p></dd></dl></div><p>
      </p></dd><dt id="SQL-ALTERTABLE-DESC-RENAME"><span class="term"><code class="literal">RENAME</code></span> <a href="#SQL-ALTERTABLE-DESC-RENAME" class="id_link">#</a></dt><dd><p>
       Change le nom d'une table (ou d'un index, d'une séquence, d'une vue,
       d'une vue matérialisée ou d'une table distante) ou le nom d'une colonne
       individuelle de la table ou le nom d'une contrainte de la table. Lors du
       renommage d'une contrainte qui dispose d'un index sous-jacent, l'index
       est aussi renommé. Cela n'a aucun effet sur la donnée stockée.
      </p></dd><dt id="SQL-ALTERTABLE-DESC-SET-SCHEMA"><span class="term"><code class="literal">SET SCHEMA</code></span> <a href="#SQL-ALTERTABLE-DESC-SET-SCHEMA" class="id_link">#</a></dt><dd><p>
       Déplace la table dans un autre schéma. Les index, les contraintes et les
       séquences utilisées dans les colonnes de table sont également déplacés.
      </p></dd><dt id="SQL-ALTERTABLE-ATTACH-PARTITION"><span class="term"><code class="literal">ATTACH PARTITION <em class="replaceable"><code>nom_partition</code></em> { FOR VALUES <em class="replaceable"><code>spec_limite_partition</code></em> | DEFAULT }</code></span> <a href="#SQL-ALTERTABLE-ATTACH-PARTITION" class="id_link">#</a></dt><dd><p>
       Attache une table existante (qui peut elle-même être partitionnée) comme
       une partition de la table cible. La table peut être attachée comme
       partition pour des valeurs spécifiques en utilisant <code class="literal">FOR
       VALUES</code> ou comme partition par défaut en utilisant
       <code class="literal">DEFAULT</code>. Pour chaque index de la table cible, si un
       index équivalent valide existe dans la partition, il sera attaché à
       l'index de la table cible, comme si ALTER INDEX ATTACH PARTITION avait
       été exécuté ; sinon un nouvel index correspondant sera créé. Les
       index invalides sur la partition sont ignorés. Notez
       que si la table existante est une table distante, il n'est actuellement
       pas autorisé d'attacher la table comme partition de la table cible s'il
       existe des index <code class="literal">UNIQUE</code> sur la table cible (voir aussi
       <a class="xref" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><span class="refentrytitle">CREATE FOREIGN TABLE</span></a>). Pour chaque trigger de niveau
       ligne défini par l'utilisateur existant dans la table cible, un trigger
       correspondant est créé dans la table attachée.
      </p><p>
       Une partition utilisant <code class="literal">FOR VALUES</code> utilise la même
       syntaxe pour <em class="replaceable"><code>spec_limite_partition</code></em> que <a class="link" href="sql-createtable.html" title="CREATE TABLE"><code class="command">CREATE TABLE</code></a>. La
       spécification de limite de partition doit correspondre à la stratégie de
       partitionnement et à la clé de partition de la table cible. La table qui
       doit être attachée doit avoir la totalité des colonnes identiques à la
       table cible et ne doit pas en avoir plus ; de plus, les types de
       colonnes doivent également correspondre.  De plus, elle doit avoir toutes
       les contraintes <code class="literal">NOT NULL</code> et <code class="literal">CHECK</code>
       de la table cible, non marquées
       <code class="literal">NO INHERIT</code>. Pour le moment, les contraintes <code class="literal">FOREIGN
       KEY</code> ne sont pas considérées. Les contraintes
       <code class="literal">UNIQUE</code> et <code class="literal">PRIMARY KEY</code> de la table
       parent seront créées dans la partition si elles n'existent pas déjà.
      </p><p>
       Si la nouvelle partition est une table standard, un parcours complet de
       la table est effectué pour vérifier que les lignes existantes ne violent
       pas la contrainte de partition. Il est possible d'éviter ce parcours en
       ajoutant une contrainte <code class="literal">CHECK</code> valide à la table qui
       n'autoriserait que les lignes satisfaisant la contrainte de partition
       désirée avant de lancer cette commande. La contrainte
       <code class="literal">CHECK</code> sera utilisée pour déterminer si le parcours de
       la table est nécessaire pour valider la contrainte de partition.
       Cependant, cela ne fonctionne pas si l'une des clés de la partition est
       une expression et que la partition n'accepte pas de valeurs
       <code class="literal">NULL</code>. Si une partition de type liste qui n'accepte
       pas de valeurs <code class="literal">NULL</code> est attachée, ajoutez également
       une contrainte <code class="literal">NOT NULL</code> à la colonne de la clé de
       partition, à moins qu'il s'agisse d'une expression.
      </p><p>
       Si la nouvelle partition est une table distante, rien ne sera fait pour
       vérifier que toutes les lignes de la table distante obéissent à la
       contrainte de partition. (Voir la discussion dans <a class="xref" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><span class="refentrytitle">CREATE FOREIGN TABLE</span></a> sur les contraintes sur les tables
       distantes.)
      </p><p>
       Quand une table a une partition par défaut, définir une nouvelle
       partition modifie la contrainte de la partition par défaut. Cette
       dernière ne peut pas contenir de lignes qui devraient être déplacées dans
       la nouvelle partition. Ce cas sera vérifié. Ce parcours, tout comme le
       parcours de la nouvelle partition, peut être évité si une contrainte
       <code class="literal">CHECK</code> appropriée est présente. De plus, comme pour le
       parcours de la nouvelle partition, c'est toujours ignoré quand la
       partition par défaut est une table distante.
      </p><p>
       Attacher une partition nécessite l'acquisition d'un verrou <code class="literal">SHARE
       UPDATE EXCLUSIVE</code> sur la table parent, en plus des verrous
       <code class="literal">ACCESS EXCLUSIVE</code> sur la table à attacher et sur la
       partition par défaut (s'il y en a une).
      </p><p>
       D'autres verrous pourraient être détenus sur toutes les sous-partitions
       si la table en cours d'attachement est elle-même une table partitionnée.
       Pareil si la partition est elle-même une table partitionnée. Le
       verrouillage des sous-partitions peut être évité en ajoutant une
       contrainte <code class="literal">CHECK</code> comme décrit dans <a class="xref" href="ddl-partitioning.html#DDL-PARTITIONING-DECLARATIVE-MAINTENANCE" title="5.12.2.2. Maintenance des partitions">Section 5.12.2.2</a>.
      </p></dd><dt id="SQL-ALTERTABLE-DETACH-PARTITION"><span class="term"><code class="literal">DETACH PARTITION <em class="replaceable"><code>nom_partition</code></em> [ CONCURRENTLY | FINALIZE ]</code></span> <a href="#SQL-ALTERTABLE-DETACH-PARTITION" class="id_link">#</a></dt><dd><p>
       Cette syntaxe détache la partition spécifiée de la table cible. La
       partition détachée continue d'exister comme une table standard, mais n'a
       plus aucun lien avec la table dont elle vient d'être détachée. Tout index
       attaché aux index de la table cible est détaché. Tous les triggers créés
       comme clones de ceux disponibles dans la table cible sont supprimés. Un
       verrou <code class="literal">SHARE</code> est obtenu sur toute table qui référence
       cette table partitionnée dans les contraintes de type clé étrangère.
      </p><p>
       Si <code class="literal">CONCURRENTLY</code> est précisé, cela fonctionne en
       utilisant un niveau de verrou réduit pour éviter de bloquer les autres
       sessions qui pourraient être en train d'accéder à la table partitionnée.
       Dans ce mode, deux transactions sont utilisées en interne. Lors de la
       première transaction, un verrou <code class="literal">SHARE UPDATE EXCLUSIVE</code>
       est pris à la fois sur la table parent et sur la partition, et la
       partition est marquée comme en cours de détachement ; à ce moment
       là, la transaction est validée et la commande est en attente de toutes
       les autres transactions utilisant la table partitionnée. Une fois que
       toutes ces transactions ont terminé, la deuxième transaction acquiert un
       verrou <code class="literal">SHARE UPDATE EXCLUSIVE</code> sur la table
       partitionnée et un verrou <code class="literal">ACCESS EXCLUSIVE</code> sur la
       partition, et le processus de détachement se termine. Une contrainte
       <code class="literal">CHECK</code> qui duplique la contrainte de partitionnement
       est ajoutée à la partition. <code class="literal">CONCURRENTLY</code> ne peut pas
       être utilisé dans un bloc de transaction et n'est pas autorisé si la
       table partitionnée contient une partition par défaut.
      </p><p>
       Si <code class="literal">FINALIZE</code> est indiqué, un appel précédent à
       <code class="literal">DETACH CONCURRENTLY</code> qui a été annulé ou interrompu est
       terminé. Au plus une partition dans une table partitionnée peut être en
       attente de détachement.
      </p></dd></dl></div><p>
  </p><p>
   Toutes les formes d'<code class="command">ALTER TABLE</code> qui agissent sur une seule
   table, à
   l'exception de <code class="literal">RENAME</code>, <code class="literal">SET SCHEMA</code>,
   <code class="literal">ATTACH PARTITION</code> et <code class="literal">DETACH PARTITION</code>
   peuvent être combinées dans une liste de plusieurs altérations à appliquer en
   parallèle. Par exemple, il est possible d'ajouter plusieurs colonnes et/ou de
   modifier le type de plusieurs colonnes en une seule commande. Ceci est
   particulièrement utile avec les grosses tables car une seule passe sur la
   table est alors nécessaire.
  </p><p>
   Il faut être propriétaire de la table pour utiliser <code class="command">ALTER
   TABLE</code>. Pour modifier le schéma ou le tablespace d'une table, le
   droit <code class="literal">CREATE</code> sur le nouveau schéma est requis. Pour
   ajouter la table en tant que nouvel enfant d'une table parent, vous devez
   aussi être propriétaire de la table parent. De plus, pour attacher une table
   en tant que nouvelle partition de la table, vous devez être le propriétaire
   de la table qui est attachée. Pour modifier le propriétaire, vous devez être
   capable d'utiliser <code class="literal">SET ROLE</code> vers le nouveau rôle
   propriétaire et ce rôle doit avoir le droit <code class="literal">CREATE</code> sur
   le schéma de la table.
   (Ces restrictions assurent que la modification du propriétaire ne diffère en
   rien de ce qu'il est possible de faire par la suppression et la recréation de
   la table. Néanmoins, un superutilisateur peut modifier le propriétaire de
   n'importe quelle table.) Pour ajouter une colonne ou modifier un type de
   colonne ou utiliser la clause <code class="literal">OF</code>, vous devez avoir le
   droit <code class="literal">USAGE</code> sur le type de la donnée.
  </p></div>

## Paramètres { id="id-1.9.3.35.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="SQL-ALTERTABLE-PARMS-IF-EXISTS"><span class="term"><code class="literal">IF EXISTS</code></span> <a href="#SQL-ALTERTABLE-PARMS-IF-EXISTS" class="id_link">#</a></dt><dd><p>
      Ne renvoie pas une erreur si la table n'existe pas. Un message
      d'avertissement est renvoyé dans ce cas.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-NAME"><span class="term"><em class="replaceable"><code>nom</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-NAME" class="id_link">#</a></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de la table à modifier.
      Si <code class="literal">ONLY</code> est indiqué avant le nom de la table, seule
      cette table est modifiée. Dans le cas contraire, la table et toutes ses
      tables filles (s'il y en a) sont modifiées. En option,
      <code class="literal">*</code> peut être ajouté après le nom de la table pour
      indiquer explicitement que les tables filles doivent être inclues.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-COLUMN-NAME"><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-COLUMN-NAME" class="id_link">#</a></dt><dd><p>
      Le nom d'une colonne, existante ou nouvelle.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-NEW-COLUMN-NAME"><span class="term"><em class="replaceable"><code>nouveau_nom_colonne</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-NEW-COLUMN-NAME" class="id_link">#</a></dt><dd><p>
      Le nouveau nom d'une colonne existante.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-NEW-NAME"><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-NEW-NAME" class="id_link">#</a></dt><dd><p>
      Le nouveau nom de la table.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-DATA-TYPE"><span class="term"><em class="replaceable"><code>type_données</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-DATA-TYPE" class="id_link">#</a></dt><dd><p>
      Le type de données de la nouvelle colonne, ou le nouveau type de données
      d'une colonne existante.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-TABLE-CONSTRAINT"><span class="term"><em class="replaceable"><code>contraintedetable</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-TABLE-CONSTRAINT" class="id_link">#</a></dt><dd><p>
      Une nouvelle contrainte de table pour la table.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-CONSTRAINT-NAME"><span class="term"><em class="replaceable"><code>nomdecontrainte</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-CONSTRAINT-NAME" class="id_link">#</a></dt><dd><p>
      Le nom d'une nouvelle contrainte ou d'une contrainte existante à
      supprimer.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-CASCADE"><span class="term"><code class="literal">CASCADE</code></span> <a href="#SQL-ALTERTABLE-PARMS-CASCADE" class="id_link">#</a></dt><dd><p>
      Les objets qui dépendent de la colonne ou de la contrainte supprimée sont
      automatiquement supprimés (par exemple, les vues référençant la colonne),
      ainsi que tous les objets dépendants de ces objets (voir <a class="xref" href="ddl-depend.html" title="5.15. Gestion des dépendances">Section 5.15</a>).
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-RESTRICT"><span class="term"><code class="literal">RESTRICT</code></span> <a href="#SQL-ALTERTABLE-PARMS-RESTRICT" class="id_link">#</a></dt><dd><p>
      La colonne ou la contrainte n'est pas supprimée si des objets en
      dépendent. C'est le comportement par défaut.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-TRIGGER-NAME"><span class="term"><em class="replaceable"><code>nom_trigger</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-TRIGGER-NAME" class="id_link">#</a></dt><dd><p>
      Le nom d'un trigger isolé à désactiver ou activer.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-ALL"><span class="term"><code class="literal">ALL</code></span> <a href="#SQL-ALTERTABLE-PARMS-ALL" class="id_link">#</a></dt><dd><p>
      Désactiver ou activer tous les triggers appartenant à la table.  (Les
      droits de superutilisateur sont nécessaires si l'un des triggers est un
      trigger interne pour la gestion d'une contrainte comme ceux utilisés pour
      implanter les contraintes de type clés étrangères ou les contraintes
      déferrables comme les contraintes uniques et d'exclusion.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-USER"><span class="term"><code class="literal">USER</code></span> <a href="#SQL-ALTERTABLE-PARMS-USER" class="id_link">#</a></dt><dd><p>
      Désactiver ou activer tous les triggers appartenant à la table sauf les
      triggers systèmes permettant de gérer en interne certaines contraintes,
      comme celles utilisées pour implanter les contraintes de type clés
      étrangères ou les contraintes déferrables comme les contraintes uniques et
      d'exclusion.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-INDEX-NAME"><span class="term"><em class="replaceable"><code>nomindex</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-INDEX-NAME" class="id_link">#</a></dt><dd><p>
      Le nom d'un index existant.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-STORAGE-PARAMETER"><span class="term"><em class="replaceable"><code>paramètre_stockage</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-STORAGE-PARAMETER" class="id_link">#</a></dt><dd><p>
      Le nom d'un paramètre de stockage de la table.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-VALUE"><span class="term"><em class="replaceable"><code>valeur</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-VALUE" class="id_link">#</a></dt><dd><p>
      La nouvelle valeur d'un paramètre de stockage de la table. Cela peut être
      un nombre ou un mot suivant le paramètre.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-PARENT-TABLE"><span class="term"><em class="replaceable"><code>table_parent</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-PARENT-TABLE" class="id_link">#</a></dt><dd><p>
      Une table parent à associer ou dissocier de cette table.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-NEW-OWNER"><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-NEW-OWNER" class="id_link">#</a></dt><dd><p>
      Le nom du nouveau propriétaire de la table.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-NEW-ACCESS-METHOD"><span class="term"><em class="replaceable"><code>nouvelle_methode_acces</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-NEW-ACCESS-METHOD" class="id_link">#</a></dt><dd><p>
      Le nom de la méthode d'accès dans laquelle la table sera convertie.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-NEW-TABLESPACE"><span class="term"><em class="replaceable"><code>nouveau_tablespace</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-NEW-TABLESPACE" class="id_link">#</a></dt><dd><p>
      Le nom du tablespace où déplacer la table.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-NEW-SCHEMA"><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-NEW-SCHEMA" class="id_link">#</a></dt><dd><p>
      Le nom du schéma où déplacer la table.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-PARTITION-NAME"><span class="term"><em class="replaceable"><code>nom_partition</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-PARTITION-NAME" class="id_link">#</a></dt><dd><p>
      Le nom de la table à attacher comme nouvelle partition ou à détacher de
      cette table.
     </p></dd><dt id="SQL-ALTERTABLE-PARMS-PARTITION-BOUND-SPEC"><span class="term"><em class="replaceable"><code>spec_limite_partition</code></em></span> <a href="#SQL-ALTERTABLE-PARMS-PARTITION-BOUND-SPEC" class="id_link">#</a></dt><dd><p>
      La spécification de limite de partition pour une nouvelle partition. Se
      référer à <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a> pour plus de détails sur la
      syntaxe.
     </p></dd></dl></div></div>

## Notes { id="SQL-ALTERTABLE-NOTES" }

<div class="pgContent"><p>
   Le mot clé <code class="literal">COLUMN</code> n'est pas nécessaire. Il peut être omis.
  </p><p>
   Quand une colonne est ajoutée avec <code class="literal">ADD COLUMN</code> et qu'un
   <code class="literal">DEFAULT</code> non volatile est spécifié, la valeur par défaut
   est évaluée au moment de la requête et le résultat stocké dans les
   méta-données de la table, où elle sera retournée quand toutes les lignes
   existantes sont accédées. La valeur sera seulement appliquée quand la table
   est réécrite, rendant <code class="command">ALTER TABLE</code> très rapide y compris
   sur des tables volumineuses. Si aucune contrainte de colonne n'est indiquée,
   NULL est utilisé par défaut. Quelque soit le cas, il n'est pas nécessaire de
   réécrire la table.
  </p><p>
   Ajouter une colonne avec comme valeur par défaut une fonction volatile
   (par exemple <code class="function">clock_timestamp()</code>), une colonne générée
   stockée, une colonne identité ou une colonne avec un type de données domaine
   qui a des contraintes causera la rééecriture complète de la table et de ses
   index. Ajouter une colonne générée virtuelle ne requiert jamais une
   réécriture.
  </p><p>
   Modifier le type d'une colonne existante causera normalement la réécriture
   complète de la table et de ses index. Il existe une exception. Lors du
   changement du type d'une colonne existante, si la clause
   <code class="literal">USING</code> ne modifie pas le contenu d'une colonne et que
   l'ancien type de données est soit compatible binairement avec le nouveau
   type ou un domaine sans contrainte sur le nouveau type, la réécriture de la
   table n'est pas nécessaire. Néanmoins, les index devront être reconstruits
   sauf si le système peut vérifier que le nouvel index sera équivalent
   logiquement à l'index existant. Par exemple, si la collation pour une colonne
   a été modifiée, une reconstruction de l'index est requise parce que le
   nouvel ordre de tri pourrait être différent. Néanmoins, en l'absence d'une
   modification de la collation, une colonne peut être changée de
   <code class="type">text</code> à <code class="type">varchar</code> (ou vice versa) sans reconstruire
   les index parce que ces types de données exécutent les tris de la même
   façon.
  </p><p>
   La reconstruction d'une table et/ou des index peut durer très longtemps
   pour une table volumineuse, et demandera temporairement au pire le double
   d'espace disque.
  </p><p>
   Ajouter une contrainte <code class="literal">CHECK</code> ou <code class="literal">NOT
   NULL</code> requiert de parcourir la table pour vérifier que les lignes
   existantes respectent cette contrainte, mais ne requiert par une ré-écriture
   de la table. Si une contrainte <code class="literal">CHECK</code> est ajoutée avec
   <code class="literal">NOT ENFORCED</code>, aucune vérification ne sera réalisée.
  </p><p>
   Pareillement, quand une nouvelle partition est attachée, elle pourrait être
   parcourue pour vérifier que les lignes existantes vérifient la contrainte de
   partition.
  </p><p>
   La raison principale de la possibilité de spécifier des changements multiples
   à l'aide d'une seule commande <code class="command">ALTER TABLE</code> est la
   combinaison en une seule passe sur la table de plusieurs parcours et
   réécritures.
  </p><p>
   Le parcours d'une grosse table pour vérifier une nouvelle contrainte de clé
   étrangère, une nouvelle contrainte de vérification ou une nouvelle
   contrainte NOT NULL peut prendre beaucoup de
   temps, et toute modification de données est bloquée tant que la commande
   <code class="command">ALTER TABLE ADD CONSTRAINT</code> n'est pas validée.  Le but
   principal de l'option <code class="literal">NOT VALID</code> est de réduire l'impact de
   l'ajout d'une nouvelle contrainte sur les demandes de modifications
   concurrentes. Avec la clause <code class="literal">NOT VALID</code>, la commande
   <code class="command">ADD CONSTRAINT</code> n'effectue pas de parcours complet de la
   table et peut donc être validée instantanément. Ensuite, une commande
   <code class="literal">VALIDATE CONSTRAINT</code> peut être lancée pour vérifier que les
   lignes existantes satisfont la contrainte. L'étape de validation ne nécessite
   pas de verrou empêchant les modifications concurrentes car la contrainte sera
   vérifiée pour les lignes insérées ou modifiées ; seules les lignes
   antérieures à l'ajout de la contrainte doivent être vérifiées. Ainsi, la
   validation ne nécessite qu'un verrou <code class="literal">SHARE UPDATE
   EXCLUSIVE</code> sur la table indiquée. (Si la contrainte est une
   contrainte de clé étrangère, alors un verrou <code class="literal">ROW SHARE</code> est
   aussi nécessaire sur la table référencée par la contrainte.) En plus
   d'améliorer la gestion de la concurrence des accès, on peut utiliser la
   clause <code class="literal">NOT VALID</code> suivie d'un <code class="literal">VALIDATE
   CONSTRAINT</code> dans le cas où des violations de cette contrainte sont
   connues. Une fois que la contrainte est en place, aucune nouvelle violation
   ne pourra avoir lieu et le problème préexistant pourra être géré plus tard
   pour qu'enfin une commande <code class="literal">VALIDATE CONSTRAINT</code> puisse
   finalement aboutir.
  </p><p>
   La forme <code class="literal">DROP COLUMN</code> ne supprime pas physiquement la
   colonne, mais la rend simplement invisible aux opérations SQL. Par la suite,
   les ordres d'insertion et de mise à jour sur cette table stockent une valeur
   NULL pour la colonne. Ainsi, supprimer une colonne ne réduit pas
   immédiatement la taille de la table sur disque car l'espace occupé par la
   colonne n'est pas récupéré. Cet espace est récupéré au fur et à mesure des
   mises à jour des lignes de la table.
  </p><p>
   Pour forcer une réécriture immédiate de la table, vous pouvez utiliser <a class="link" href="sql-vacuum.html" title="VACUUM">VACUUM FULL</a>, <a class="xref" href="sql-cluster.html" title="CLUSTER"><span class="refentrytitle">CLUSTER</span></a> ou
   bien une des formes de la commande ALTER TABLE qui force une réécriture. Ceci
   ne cause pas de modifications visibles dans la table, mais élimine des
   données qui ne sont plus utiles.
  </p><p>
   Les formes d'<code class="command">ALTER TABLE</code> qui ré-écrivent la table ne sont
   pas sûres au niveau MVCC. Après une ré-écriture de la table, elle apparaitra
   vide pour les transactions concurrentes si elles ont utilisé une image de la
   base prise avant la ré-écriture de la table. Voir <a class="xref" href="mvcc-caveats.html" title="13.6. Avertissements">Section 13.6</a> pour plus de détails.
  </p><p>
   L'option <code class="literal">USING</code> de <code class="literal">SET DATA TYPE</code> peut en
   fait utiliser une expression qui implique d'anciennes valeurs de la
   ligne ; c'est-à-dire qu'il peut être fait référence aussi bien aux
   autres colonnes qu'à celle en cours de conversion. Cela permet d'effectuer
   des conversions très générales à l'aide de la syntaxe <code class="literal">SET DATA
   TYPE</code>. À cause de cette flexibilité, l'expression
   <code class="literal">USING</code> n'est pas appliquée à la valeur par défaut de la
   colonne (s'il y en a une) : le résultat pourrait ne pas être une
   expression constante requise pour une valeur par défaut. Lorsqu'il n'existe
   pas de transtypage, implicite ou d'affectation, entre les deux types,
   <code class="literal">SET DATA TYPE</code> peut échouer à convertir la valeur par
   défaut alors même que la clause <code class="literal">USING</code> est spécifiée. Dans
   de ce cas, il convient de supprimer la valeur par défaut avec <code class="literal">DROP
   DEFAULT</code>, d'exécuter <code class="literal">ALTER TYPE</code> et enfin
   d'utiliser <code class="literal">SET DEFAULT</code> pour ajouter une valeur par défaut
   appropriée. Des considérations similaires s'appliquent aux index et
   contraintes qui impliquent la colonne.
  </p><p>
   Si une table a des tables descendantes, il n'est pas permis d'ajouter,
   renommer ou changer le type d'une colonne dans la table parente sans faire la
   même chose sur tous les descendants. Cela permet de s'assurer que les
   descendants ont toujours des colonnes qui correspondent au parent. De la même
   façon, une contrainte <code class="literal">CHECK</code> ne peut pas être renommée dans
   la table parente sans également la renommer dans tous les descendants, afin
   que toutes les contraintes <code class="literal">CHECK</code> soient également en
   correspondance avec celles du parent et de ses descendants. (Néanmoins, cette
   restriction ne s'applique pas aux contraintes basées sur des index.) De plus,
   puisque la sélection de ligne de la table parente sélectionne également des
   lignes de ses descendants, une contrainte sur le parent ne peut pas être
   marquée comme valide à moins qu'elle ne le soit également sur tous les
   descendants. Dans tous ces cas, <code class="command">ALTER TABLE ONLY</code> sera
   rejeté.
  </p><p>
   Un appel récursif à <code class="literal">DROP COLUMN</code> supprime la colonne d'une
   table descendante si et seulement si cette table n'hérite pas de cette
   colonne d'une autre table et que la colonne n'y a pas été définie
   indépendamment de tout héritage.  Une suppression non récursive de colonne
   (<code class="command">ALTER TABLE ONLY ... DROP COLUMN</code>) ne supprime jamais les
   colonnes descendantes ; elles sont marquées comme définies de manière
   indépendante, plutôt qu'héritées. Une commande <code class="literal">DROP COLUMN</code>
   non récursive échouera pour une table partitionnée, puisque toutes les
   partitions d'une table doivent avoir les même colonnes que la racine de
   partitionnement.
  </p><p>
   Les actions pour les colonnes d'identité (<code class="literal">ADD GENERATED</code>,
   <code class="literal">SET</code> etc., <code class="literal">DROP IDENTITY</code>), ainsi que les
   actions <code class="literal">CLUSTER</code>,
   <code class="literal">OWNER</code> et <code class="literal">TABLESPACE</code> ne sont jamais
   appelées récursivement sur les tables descendantes ; c'est-à-dire
   qu'elles agissent comme si <code class="literal">ONLY</code> est spécifié.
   Les actions affectant les états de trigger s'exécutent récursivement aux
   partitions des tables partitionnées (sauf si <code class="literal">ONLY</code> est
   spécifié), mais jamais aux descendants d'un partitionnement par héritage.
   Seules les
   contraintes <code class="literal">CHECK</code> sont propagées, et uniquement si elles
   ne sont pas marquées <code class="literal">NO INHERIT</code>.
  </p><p>
   Tout changement sur une table du catalogue système est interdit.
  </p><p>
   Voir la commande <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a> pour avoir une description
   plus complète des paramètres valides.  <a class="xref" href="ddl.html" title="Chapitre 5. Définition des données">Chapitre 5</a> fournit de plus
   amples informations sur l'héritage.
  </p></div>

## Exemples { id="id-1.9.3.35.8" }

<div class="pgContent"><p>
   Ajouter une colonne de type <code class="type">varchar</code> à une table :
   </p></div>

```sql
ALTER TABLE distributeurs ADD COLUMN adresse varchar(30);
   
```

<div class="pgContent"><p>
   Cette requête entraînera le remplissage par des valeurs NULL de toutes les
   lignes existantes de la table pour cette nouvelle colonne.
  </p><p>
   Pour ajouter une colonne avec une valeur par défaut non NULL :
   </p></div>

```sql
ALTER TABLE measurements
  ADD COLUMN mtime timestamp with time zone DEFAULT now();
   
```

<div class="pgContent"><p>
   Les lignes existantes seront remplies avec la date actuelle comme valeur de
   la nouvelle colonne, puis les nouvelles lignes recevront l'heure de leur
   insertion.
  </p><p>
   Pour ajouter une colonne avec une valeur par défaut différente entre les
   anciennes lignes et les nouvelles :
   </p></div>

```sql
ALTER TABLE transactions
  ADD COLUMN status varchar(30) DEFAULT 'ancien',
  ALTER COLUMN status SET default 'nouveau';
   
```

<div class="pgContent"><p>
   Les lignes existantes seront remplies avec la valeur
   <code class="literal">ancien</code>, mais ensuite la valeur par défaut pour les
   requêtes suivantes sera <code class="literal">nouveau</code>. L'effet est le même que
   si deux sous-commandes avaient été émises par des requêtes <code class="command">ALTER
   TABLE</code> séparées.
  </p><p>
   Supprimer une colonne de table :
   </p></div>

```sql
ALTER TABLE distributeurs DROP COLUMN adresse RESTRICT;
   
```

<div class="pgContent"><p>
  </p><p>
   Changer les types de deux colonnes en une seule opération :
   </p></div>

```sql
ALTER TABLE distributeurs
    ALTER COLUMN adresse TYPE varchar(80),
    ALTER COLUMN nom TYPE varchar(100);
   
```

<div class="pgContent"><p>
  </p><p>
   Convertir une colonne de type integer (entier) contenant une estampille
   temporelle UNIX en <code class="type">timestamp with time zone</code> à l'aide d'une
   clause <code class="literal">USING</code> :
   </p></div>

```sql
ALTER TABLE truc
    ALTER COLUMN truc_timestamp SET DATA TYPE timestamp with time zone
    USING
        timestamp with time zone 'epoch' + truc_timestamp * interval '1 second';
   
```

<div class="pgContent"><p>
  </p><p>
   La même, quand la colonne a une expression par défaut qui ne sera pas
   convertie automatiquement vers le nouveau type de données :
   </p></div>

```sql
ALTER TABLE truc
    ALTER COLUMN truc_timestamp DROP DEFAULT,
    ALTER COLUMN truc_timestamp TYPE timestamp with time zone
    USING
        timestamp with time zone 'epoch' + truc_timestamp * interval '1 second',
    ALTER COLUMN truc_timestamp SET DEFAULT now();
   
```

<div class="pgContent"><p>
  </p><p>
   Renommer une colonne existante :
   </p></div>

```sql
ALTER TABLE distributeurs RENAME COLUMN adresse TO ville;
   
```

<div class="pgContent"><p>
  </p><p>
   Renommer une table existante :
   </p></div>

```sql
ALTER TABLE distributeurs RENAME TO fournisseurs;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour renommer une contrainte existante :
   </p></div>

```sql
ALTER TABLE distributeurs RENAME CONSTRAINT verif_cp TO verif_code_postal;
   
```

<div class="pgContent"><p>
  </p><p>
   Ajouter une contrainte NOT NULL à une colonne :
   </p></div>

```sql
ALTER TABLE distributeurs ALTER COLUMN rue SET NOT NULL;
   
```

<div class="pgContent"><p>
   Supprimer la contrainte NOT NULL d'une colonne :
   </p></div>

```sql
ALTER TABLE distributeurs ALTER COLUMN rue DROP NOT NULL;
   
```

<div class="pgContent"><p>
  </p><p>
   Ajouter une contrainte de vérification sur une table et tous ses
   enfants :
   </p></div>

```sql
ALTER TABLE distributeurs ADD CONSTRAINT verif_cp CHECK (char_length(code_postal) = 5);
   
```

<div class="pgContent"><p>
  </p><p>
   Pour ajouter une contrainte <code class="literal">CHECK</code> à une table, mais pas à
   ses filles :
   </p></div>

```sql
ALTER TABLE distributeurs ADD CONSTRAINT verif_cp CHECK (char_length(code_postal) = 5) NO INHERIT;
   
```

<div class="pgContent"><p>
   (La contrainte de vérification ne sera également pas héritée par les futures
   filles.)
  </p><p>
   Supprimer une contrainte de vérification d'une table et de toutes ses tables
   filles :
   </p></div>

```sql
ALTER TABLE distributeurs DROP CONSTRAINT verif_cp;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour enlever une contrainte de vérification d'une table seule (pas sur ses
   enfants)
   </p></div>

```sql
ALTER TABLE ONLY distributeurs DROP CONSTRAINT verif_cp;
   
```

<div class="pgContent"><p>
   (La contrainte de vérification reste en place pour toutes les tables filles).
  </p><p>
   Ajouter une contrainte de clé étrangère à une table :
   </p></div>

```sql
ALTER TABLE distributeurs ADD CONSTRAINT dist_fk FOREIGN KEY (adresse) REFERENCES adresses (adresse);
   
```

<div class="pgContent"><p>
  </p><p>
   Pour ajouter une contrainte de clé étrangère à une table avec le moins
   d'impact sur le reste de l'activité 
   </p></div>

```sql
ALTER TABLE distributeurs ADD CONSTRAINT distfk FOREIGN KEY (address) REFERENCES adresses (adresse) NOT VALID;
ALTER TABLE distributeurs VALIDATE CONSTRAINT distfk;
   
```

<div class="pgContent"><p>
  </p><p>
   Ajouter une contrainte unique (multicolonnes) à une table :
   </p></div>

```sql
ALTER TABLE distributeurs ADD CONSTRAINT dist_id_codepostal_key UNIQUE (dist_id, code_postal);
   
```

<div class="pgContent"><p>
  </p><p>
   Ajouter une clé primaire nommée automatiquement à une table. Une table ne
   peut jamais avoir qu'une seule clé primaire.
   </p></div>

```sql
ALTER TABLE distributeurs ADD PRIMARY KEY (dist_id);
   
```

<div class="pgContent"><p>
  </p><p>
   Déplacer une table dans un tablespace différent :
   </p></div>

```sql
ALTER TABLE distributeurs SET TABLESPACE tablespacerapide;
   
```

<div class="pgContent"><p>
  </p><p>
   Déplacer une table dans un schéma différent :
   </p></div>

```sql
ALTER TABLE mon_schema.distributeurs SET SCHEMA votre_schema;
   
```

<div class="pgContent"><p>
  </p><p>
   Recréer une contrainte de clé primaire sans bloquer les mises à jour pendant
   la reconstruction de l'index :
   </p></div>

```sql
CREATE UNIQUE INDEX CONCURRENTLY dist_id_temp_idx ON distributeurs (dist_id);
ALTER TABLE distributeurs DROP CONSTRAINT distributeurs_pkey,
    ADD CONSTRAINT distributeurs_pkey PRIMARY KEY USING INDEX dist_id_temp_idx;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour attacher une partition à une table partitionnée par intervalles :
   </p></div>

```sql
ALTER TABLE measurement
    ATTACH PARTITION measurement_y2016m07 FOR VALUES FROM ('2016-07-01') TO ('2016-08-01');
   
```

<div class="pgContent"><p>
   Pour attacher une partition à une table partitionnée par liste :
   </p></div>

```sql
ALTER TABLE cities
    ATTACH PARTITION cities_ab FOR VALUES IN ('a', 'b');
   
```

<div class="pgContent"><p>
   Pour attacher une partition à une table partitionnée par hachage :
   </p></div>

```sql
ALTER TABLE orders
    ATTACH PARTITION orders_p4 FOR VALUES WITH (MODULUS 4, REMAINDER 3);
   
```

<div class="pgContent"><p>
   Pour attacher une partition par défaut à une table partitionnée :
   </p></div>

```sql
ALTER TABLE cities
    ATTACH PARTITION cities_partdef DEFAULT;
   
```

<div class="pgContent"><p>
   Pour détacher une partition d'une table partitionnée :
   </p></div>

```sql
ALTER TABLE measurement
    DETACH PARTITION measurement_y2015m12;
   
```

## Compatibilité { id="id-1.9.3.35.9" }

<div class="pgContent"><p>
   Les formes <code class="literal">ADD [COLUMN]</code>
   <code class="literal">DROP [COLUMN]</code>, <code class="literal">DROP IDENTITY</code>,
   <code class="literal">valeur_redémarrage</code>, <code class="literal">SET DEFAULT</code>,
   <code class="literal">SET DATA TYPE</code> (sans <code class="literal">USING</code>),
   <code class="literal">SET GENERATED</code>, et <code class="literal">SET
   <em class="replaceable"><code>option_sequence</code></em></code> se conforment au
   standard SQL.
   La forme <code class="literal">ADD <em class="replaceable"><code>table_constraint</code></em></code>
   est conforme au standard SQL quand les clauses <code class="literal">USING INDEX</code> et
   <code class="literal">NOT VALID</code> sont omises et que le type de contrainte est
   <code class="literal">CHECK</code>, <code class="literal">UNIQUE</code>, <code class="literal">PRIMARY KEY</code>,
   ou <code class="literal">REFERENCES</code>.
   Les autres formes sont des extensions
   <span class="productname">PostgreSQL</span>, tout comme la possibilité de spécifier
   plusieurs manipulations en une seule commande <code class="command">ALTER TABLE</code>.
  </p><p>
   <code class="command">ALTER TABLE DROP COLUMN</code> peut être utilisé pour supprimer
   la seule colonne d'une table, laissant une table dépourvue de colonne. C'est
   une extension au SQL, qui n'autorise pas les tables sans colonne.
  </p></div>

## Voir aussi { id="id-1.9.3.35.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-altersystem.html" title="ALTER SYSTEM"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER SYSTEM</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-altertable.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-altertablespace.html" title="ALTER TABLESPACE">ALTER TABLESPACE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-altertable.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_table.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
