---
title: "CREATE FOREIGN TABLE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE FOREIGN TABLE</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-createforeigntable.html">17</a> / <a href="../16/sql-createforeigntable.html">16</a> / <a href="../15/sql-createforeigntable.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createforeigndatawrapper.html" title="CREATE FOREIGN DATA WRAPPER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE FOREIGN DATA WRAPPER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-createforeigntable.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createfunction.html" title="CREATE FUNCTION">CREATE FUNCTION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATEFOREIGNTABLE"></a><div class="titlepage"></div><a id="id-1.9.3.66.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE FOREIGN TABLE</span>

<div class="pgContent"><p>CREATE FOREIGN TABLE — crée une nouvelle table distante</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
CREATE FOREIGN TABLE [ IF NOT EXISTS ] <em class="replaceable"><code>nom_table</code></em> ( [
  { <em class="replaceable"><code>nom_colonne</code></em> <em class="replaceable"><code>type_donnee</code></em> [ OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [, ... ] ) ] [ COLLATE <em class="replaceable"><code>collation</code></em> ] [ <em class="replaceable"><code>contrainte_colonne</code></em> [ ... ] ]
    | <em class="replaceable"><code>contrainte_table</code></em>
    | LIKE <em class="replaceable"><code>table_source</code></em> [ <em class="replaceable"><code>option_like</code></em> ... ] }
    [, ... ]
] )
  SERVER <em class="replaceable"><code>nom_serveur</code></em>
[ OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [, ... ] ) ]

CREATE FOREIGN TABLE [ IF NOT EXISTS ] <em class="replaceable"><code>nom_table</code></em>
  PARTITION OF <em class="replaceable"><code>table_parente</code></em> [ (
  { <em class="replaceable"><code>nom_colonne</code></em> [ WITH OPTIONS ] [ <em class="replaceable"><code>contrainte_colonne</code></em> [ ... ] ]
    | <em class="replaceable"><code>contrainte_table</code></em> }
    [, ... ]
) ]
{ FOR VALUES <em class="replaceable"><code>spec_limites_partition</code></em> | DEFAULT }
  SERVER <em class="replaceable"><code>nom_serveur</code></em>
[ OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>value</code></em>' [, ... ] ) ]

<span class="phrase">where <em class="replaceable"><code>contrainte_colonne</code></em> is:</span>

[ CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> ]
{ NOT NULL [ NO INHERIT ] |
  NULL |
  CHECK ( <em class="replaceable"><code>expression</code></em> ) [ NO INHERIT ] |
  DEFAULT <em class="replaceable"><code>expr_defaut</code></em> |
  GENERATED ALWAYS AS ( <em class="replaceable"><code>generation_expr</code></em> ) [ STORED | VIRTUAL ] }
[ ENFORCED | NOT ENFORCED ]

<span class="phrase">et <em class="replaceable"><code>contrainte_table</code></em> vaut :</span>

[ CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> ]
{  NOT NULL <em class="replaceable"><code>nom_colonne</code></em> [ NO INHERIT ] |
   CHECK ( <em class="replaceable"><code>expression</code></em> ) [ NO INHERIT ] }
[ ENFORCED | NOT ENFORCED ]

<span class="phrase">et <em class="replaceable"><code>option_like</code></em> vaut :</span>

{ INCLUDING | EXCLUDING } { COMMENTS | CONSTRAINTS | DEFAULTS | GENERATED | STATISTICS | ALL }

<span class="phrase">et <em class="replaceable"><code>spec_limites_partition</code></em> vaut :</span>

IN ( <em class="replaceable"><code>expr_limites_partition</code></em> [, ...] ) |
FROM ( { <em class="replaceable"><code>expr_limites_partition</code></em> | MINVALUE | MAXVALUE } [, ...] )
  TO ( { <em class="replaceable"><code>expr_limites_partition</code></em> | MINVALUE | MAXVALUE } [, ...] ) |
WITH ( MODULUS <em class="replaceable"><code>literal_numeric</code></em>, REMAINDER <em class="replaceable"><code>literal_numeric</code></em> )
  </pre></div>

## Description { id="SQL-CREATEFOREIGNTABLE-DESCRIPTION" }

<div class="pgContent"><p>
   La commande <code class="command">CREATE FOREIGN TABLE</code> crée une nouvelle table distante
   dans la base de données courante. La table distante appartient à l'utilisateur qui
   exécute cette commande.
  </p><p>
   Si un nom de schema est spécifié (par exemple, <code class="literal">CREATE FOREIGN TABLE
    monschema.matable ...</code>), alors la table sera créée dans le schéma
   spécifié. Dans les autres cas, elle sera créée dans le schéma courant.
   Le nom de la table distante doit être différent du nom des autres relations
   (tables, séquences, index, vues, vues matérialisées ou tables distantes) du
   même schéma.
  </p><p>
   La commande <code class="command">CREATE FOREIGN TABLE</code> crée aussi automatiquement
   un type de donnée qui représente le type composite correspondant à une ligne
   de la table distante. En conséquence, une table distante ne peut pas avoir
   le même nom qu'un type de donnée existant dans le même schéma.
  </p><p>
   Si la clause <code class="literal">PARTITION OF</code> est spécifiée alors la table
   est crée comme une partition de <code class="literal">table_parente</code> avec les
   limites spécifiées.
  </p><p>
   Pour pouvoir créer une table distante, vous devez avoir le droit
   <code class="literal">USAGE</code> sur le serveur distant, ainsi que le droit
   <code class="literal">USAGE</code> sur tous les types de colonne utilisés dans la
   table.
  </p></div>

## Paramètres { id="id-1.9.3.66.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Permet de ne pas retourner d'erreur si une table distante de même nom existe déjà.
      Une simple notice est alors rapportée. À noter que la table distante existante
      n'a potentiellement aucun lien avec la table distante qui aurait pu être créée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom de la table distante à créer.
      Il est aussi possible de spécifier le schéma qui contient cette table.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
      Le nom de la colonne à créer dans cette nouvelle table distante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_donnee</code></em></span></dt><dd><p>
      le type de donnée de la colonne. cela peut inclure des spécificateurs
      de tableaux.
      pour plus d'information sur les types de données supportés par
      <span class="productname">postgresql</span>, se référer à <a class="xref" href="datatype.html" title="Chapitre 8. Types de données">Chapitre 8</a>.
     </p></dd><dt><span class="term"><code class="literal">COLLATE <em class="replaceable"><code>collation</code></em></code></span></dt><dd><p>
      La clause <code class="literal">COLLATE</code> affecte un collationnement à la
      colonne (qui doit être d'un type de données acceptant le
      collationnement). Si ce n'est pas spécifié, le collationnement par
      défaut du type de données de la colonne est utilisé.
     </p></dd><dt><span class="term"><code class="literal">INHERITS ( <em class="replaceable"><code>table_parent</code></em> [, ... ] )</code></span></dt><dd><p>
      La clause optionnelle <code class="literal">INHERITS</code> indique une liste de
      tables à partir desquelles la nouvelle table distante hérite
      automatiquement de toutes les colonnes. Les tables parents sont des
      tables simples ou des tables distantes. Voir la forme similaire de <a class="link" href="sql-createtable.html" title="CREATE TABLE"><code class="command">CREATE TABLE</code></a> pour plus de détails.
      Notez que ceci n'est pas accepté pour créer la table distante en tant
      que partition de la table parent s'il existe des index <code class="literal">UNIQUE</code>
      sur la table parent. (Voir aussi <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE ATTACH
        PARTITION</code></a>.)
     </p></dd><dt><span class="term"><code class="literal">PARTITION OF <em class="replaceable"><code>table_parent</code></em> { FOR VALUES <em class="replaceable"><code>spec_limites_partition</code></em> | DEFAULT }</code></span></dt><dd><p>
      Cette syntaxe peut être utilisée pour créer la table distante en tant
      que partition de la table parent indiquée avec les valeurs limites
      de la partition. Voir la syntaxe similaire de
      <a class="link" href="sql-createtable.html" title="CREATE TABLE"><code class="command">CREATE TABLE</code></a>
      pour plus de détails.
     </p></dd><dt><span class="term"><code class="literal">LIKE <em class="replaceable"><code>table_source</code></em> [ <em class="replaceable"><code>option_like</code></em> ... ]</code></span></dt><dd><p>
      La clause <code class="literal">LIKE</code> spécifie une table à partir de laquelle
      la nouvelle table copie automatiquement tous les noms de colonne, leurs
      types de données et leurs contraintes NOT NULL.
     </p><p>
      Contrairement à <code class="literal">INHERITS</code>, la nouvelle table et la table
      originale sont complètement découplées à la fin de la création. Les
      changements sur la table originale ne seront pas appliquées à la nouvelle
      table, et il n'est pas possible d'inclure des données de la nouvelle table
      dans des parcours de la table originale.
     </p><p>
      De plus, contrairement à <code class="literal">INHERITS</code>, les colonnes et
      contraintes copiées par <code class="literal">LIKE</code> ne sont pas fusionnées
      avec les colonnes et contraintes de nom similaire. Si le même nom est
      précisé explicitement ou dans une autre clause <code class="literal">LIKE</code>,
      une erreur est signalée.
     </p><p>
      Les clauses optionnelles <em class="replaceable"><code>option_like</code></em> indiquent
      les propriétés supplémentaires de la table originale copiée. Indiquer
      <code class="literal">INCLUDING</code> copie la propriété, indiquer
      <code class="literal">EXCLUDING</code> ignore la propriété.
      <code class="literal">EXCLUDING</code> est la valeur par défaut. Si plusieurs
      indications sont faites pour le même type d'objet, la dernière est
      utilisée. Les options disponibles sont :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">INCLUDING COMMENTS</code></span></dt><dd><p>
          Les commentaires des colonnes, contraintes et statistiques étendues
          seront copiés. Le comportement par défaut est d'exclure les
          commentaires. De ce fait, les objets concernés n'ont pas de
          commentaires.
         </p></dd><dt><span class="term"><code class="literal">INCLUDING CONSTRAINTS</code></span></dt><dd><p>
          Les contraintes <code class="literal">CHECK</code> seront copiées. Aucune
          distinction n'est faite entre les contraintes de colonne et les
          contraintes de table. Les contraintes NOT NULL sont toujours copiées
          dans la nouvelle table.
         </p></dd><dt><span class="term"><code class="literal">INCLUDING DEFAULTS</code></span></dt><dd><p>
          Les expressions par défaut pour les définitions des colonnes seront
          copiées. Sinon, les expressions par défaut ne sont pas copiés, ce qui
          se solderait par des colonnes copiées avec une valeur NULL par défaut.
          Notez que copier les valeurs par défaut qui appellent des fonctions de
          modification de la base, comme <code class="function">nextval</code>, pourrait
          créer un lien fonctionnel entre la table origine et la nouvelle table.
         </p></dd><dt><span class="term"><code class="literal">INCLUDING GENERATED</code></span></dt><dd><p>
          Toute expression générée d'une colonne copiée sera copiée. Par défaut,
          les nouvelles colonnes seront des colonnes standards.
         </p></dd><dt><span class="term"><code class="literal">INCLUDING STATISTICS</code></span></dt><dd><p>
          Les statistiques étendues sont copiées dans la nouvelle table.
         </p></dd><dt><span class="term"><code class="literal">INCLUDING ALL</code></span></dt><dd><p>
          <code class="literal">INCLUDING ALL</code> est une forme raccourcie
          correspondant à la sélection de toutes les options individuelles. (il
          pourrait être utile d'écrire les clauses <code class="literal">EXCLUDING</code>
          individuelles après <code class="literal">INCLUDING ALL</code> pour sélectionner
          toutes les options sauf quelques-unes.)
         </p></dd></dl></div><p>
     </p></dd><dt><span class="term"><code class="literal">CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em></code></span></dt><dd><p>
      Un nom optionnel pour une contrainte de colonne ou de table. Si la
      contrainte est violée, le nom de la contrainte est présent dans les
      messages d'erreur, donc des noms de contrainte comme <code class="literal">col doit
       être positif</code> peuvent être utilisés pour communiquer des
      informations intéressantes sur les contraintes aux applications
      clientes. (Les guillemets doubles sont nécessaires pour indiquer les
      noms de contraintes qui contiennent des espaces.) Si un nom de
      contrainte n'est pas indiqué, le système en génère un.
     </p></dd><dt><span class="term"><code class="literal">NOT NULL</code> [ NO INHERIT ]</span></dt><dd><p>
      Interdit des valeurs NULL dans la colonne.
     </p><p>
      Une contrainte marquée avec <code class="literal">NO INHERIT</code> ne se propagera
      pas aux tables filles.
     </p></dd><dt><span class="term"><code class="literal">NULL</code></span></dt><dd><p>
      Les valeurs NULL sont autorisées pour la colonne. il s'agit du comportement par défaut.
     </p><p>
      Cette clause n'est fournie que pour des raisons de compatibilité avec les bases de données
      SQL non standard. Son utilisation n'est pas encouragée dans les nouvelles applications.
     </p></dd><dt><span class="term"><code class="literal">CHECK ( <em class="replaceable"><code>expression</code></em> ) [ NO INHERIT ] </code></span></dt><dd><p>
      La clause <code class="literal">CHECK</code> précise une expression produisant un
      résultat booléen que chaque ligne de la table distante est attendu
      satisfaire. Autrement dit, l'expression doit renvoyer TRUE ou UNKNOWN,
      jamais FALSE, pour toutes les lignes de la table distante. Une
      contrainte de vérification spécifiée comme contrainte de colonne doit
      seulement référencer la valeur de la colonne alors qu'une expression
      apparaissant dans une contrainte de table peut référencer plusieurs
      colonnes.
     </p><p>
      Actuellement, les expressions <code class="literal">CHECK</code> ne peuvent pas
      contenir de sous-requêtes. Elles ne peuvent pas non plus faire référence
      à des variables autres que les colonnes de la ligne courante. La colonne
      système <code class="literal">tableoid</code> peut être référencée, mais aucune
      autre colonne système ne peut l'être.
     </p><p>
      Une contrainte marquée avec <code class="literal">NO INHERIT</code> ne sera pas
      propagée aux tables enfants.
     </p></dd><dt><span class="term"><code class="literal">DEFAULT
      <em class="replaceable"><code>expr_defaut</code></em></code></span></dt><dd><p>
      La clause <code class="literal">default</code> affecte une valeur par défaut pour
      la colonne dont il est l'objet. la valeur est toute expression sans
      variable (les sous-requêtes et les références croisées à d'autres colonnes
      de la même table ne sont pas autorisées). le type de données de l'expression
      doit correspondre au type de données de la colonne.
     </p><p>
      L'expression par défaut sera utilisée dans toute opération d'insertion
      qui n'indique pas de valeur pour la colonne. s'il n'y a pas de valeur par
      défaut pour une colonne, la valeur par défaut implicite est null.
     </p></dd><dt><span class="term"><code class="literal">GENERATED ALWAYS AS ( <em class="replaceable"><code>generation_expr</code></em> ) [ STORED | VIRTUAL ]</code><a id="id-1.9.3.66.6.2.14.1.2" class="indexterm"></a></span></dt><dd><p>
      Cette clause crée la colonne en tant que <em class="firstterm">colonne générée</em>.
      La colonne ne peut pas faire l'objet d'une écriture, et quand elle est lue, c'est
      le résultat de l'expression spécifiée qui est renvoyé.
     </p><p>
      Quand <code class="literal">VIRTUAL</code> est indiqué, la colonne sera calculée
      quand elle sera lue. (Le wrapper de données distantes la verra comme une 
      valeur NULL dans les nouvelles lignes, et pourrait l'enregistrer comme
      une valeur NULL ou l'ignorer.) Quand <code class="literal">STORED</code> est
      indiqué, la colonne sera calculée lors de son écriture. (La valeur
      calculée sera présentée au wrapper de données distante pour enregistrement
      et devra être renvoyée à la lecture.)
      <code class="literal">VIRTUAL</code> est la valeur par défaut.
     </p><p>
      L'expression de génération peut se référer à d'autres colonnes de la
      table, mais pas à d'autres colonnes générées. Toutes les fonctions et
      opérateurs qu'elle utilise doivent être immuables. Les références à
      d'autres tables ne sont pas autorisées.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_serveur</code></em></span></dt><dd><p>
      Le nom d'un serveur distant existant à utiliser pour la table distante.
      Pour les détails sur la définition d'un serveur, voir <a class="xref" href="sql-createserver.html" title="CREATE SERVER"><span class="refentrytitle">CREATE SERVER</span></a>.
     </p></dd><dt><span class="term"><code class="literal">OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [, ...] )</code></span></dt><dd><p>
      Options qui peuvent être associés à la nouvelle table distante ou à une de ses colonnes.
      Les noms des options autorisées et leurs valeurs sont spécifiques
      à chaque wrapper de données distantes et sont validées en utilisant
      la fonction de validation du wrapper de données distantes. L'utilisation répétée de la même option
      n'est pas autorisée (bien qu'il soit possible qu'une option de table et de colonne ait le même nom).
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.66.7" }

<div class="pgContent"><p>
   Les contraintes sur les tables distantes (comme les clauses
   <code class="literal">CHECK</code> ou <code class="literal">NOT NULL</code>) ne sont pas
   vérifiées par le système <span class="productname">PostgreSQL</span>, et la
   plupart des wrappers de données distantes ne cherchent pas non plus à les
   vérifier. La contrainte est supposée être vraie. Il y aurait peu de
   raisons de la vérifier car elles ne s'appliqueraient qu'aux lignes
   insérées ou mises à jour via la table distante, et pas aux lignes
   modifiées d'une autre façon, comme directement sur le serveur distant. À
   la place, une contrainte attachée à une table distante doit représenter
   une contrainte vérifiée par le serveur distant.
  </p><p>
   Certains wrappers de données distantes, dont le but est très spécifique,
   pourraient être le seul mécanisme d'accès aux données accédées. Dans ce
   cas, il pourrait être approprié au wrapper de données distantes de
   s'assurer de la vérification de la contrainte. Mais vous ne devez pas
   supposer qu'un wrapper le fait, sauf si sa documentation le précise.
  </p><p>
   Bien que <span class="productname">PostgreSQL</span> ne tente pas de vérifier
   les contraintes sur les tables distantes, il suppose qu'elles sont
   vérifiées et les utilise pour optimiser les requêtes. S'il y a des lignes
   visibles dans la table distante qui ne satisfont pas une contrainte
   déclarée, les requêtes sur la table pourraient produire des erreurs ou des réponses
   incorrectes. C'est de la responsabilité de l'utilisateur de s'assurer que
   la définition de la contrainte correspond à la réalité.
  </p><div class="caution"><h3 class="title">Attention</h3><p>
    Quand une table distante est utilisée comme partition d'une table
    partitionnée, il existe une contrainte implicite que son contenu doit
    satisfaire la règle de partitionnement. Là aussi, c'est de la responsabilité
    de l'utilisateur que de s'assurer que cela est vrai, ce qui se fait en
    installer une contrainte correspondante sur le serveur distant.
   </p></div><p>
   Dans une table partitionnée contenant des tables distantes comme partitions,
   une requête <code class="command">UPDATE</code> pouvant modifier la valeur de la clé de
   partitionnement peut causer le déplacement de la ligne d'une partition locale
   à une partition distante, à condition que le <span class="foreignphrase"><em class="foreignphrase">Foreign Data
   Wrapper</em></span> réalise le routage de la ligne. Néanmoins, il n'est
   actuellement pas possible de déplacer une ligne d'une partition distante vers
   une autre partition.  Une requête <code class="command">UPDATE</code> qui devra le
   faire échouera à cause de la contrainte de partitionnement, en supposant que
   c'est correctement assurée par le serveur distant.
  </p><p>
   Des considérations similaires s'appliquent aux colonnes générées. Les
   colonnes générées stockées sont calculées au moment de l'insertion
   et des mises à jour sur le serveur <span class="productname">PostgreSQL</span>
   local, et passés au wrapper de données distantes pour les écrire dans
   le stockage distant, mais il n'est pas garanti qu'une requête sur la
   table distante renvoie des valeurs pour les colonnes générées en cohérence
   avec l'expression de génération. A nouveau, cela peut engendrer des
   résultats de requête incorrects.
  </p></div>

## Exemples { id="SQL-CREATEFOREIGNTABLE-EXAMPLES" }

<div class="pgContent"><p>
   Créer une table distante <code class="structname">films</code> qui sera parcourue
   via le serveur <code class="structname">serveur_film</code> :

   </p></div>

```sql
CREATE FOREIGN TABLE films (
    code        char(5) NOT NULL,
    title       varchar(40) NOT NULL,
    did         integer NOT NULL,
    date_prod   date,
    kind        varchar(10),
    len         interval hour to minute
)
SERVER serveur_films;
   
```

<div class="pgContent"><p>
  </p><p>
   Créer une table distante <code class="structname">measurement_y2016m07</code>, qui
   sera accédée au travers du serveur <code class="structname">server_07</code>, comme
   une partition de la table partitionnée par intervalles
   <code class="structname">measurement</code> :

   </p></div>

```sql
CREATE FOREIGN TABLE measurement_y2016m07
    PARTITION OF measurement FOR VALUES FROM ('2016-07-01') TO ('2016-08-01')
    SERVER server_07;
   
```

## Compatibilité { id="SQL-CREATEFOREIGNTABLE-COMPATIBILITY" }

<div class="pgContent"><p>
   La commande <code class="command">CREATE FOREIGN TABLE</code> est conforme au standard
   <acronym class="acronym">SQL</acronym>. Toutefois, tout comme la commande
   <a class="link" href="sql-createtable.html" title="CREATE TABLE"><code class="command">CREATE TABLE</code></a>,
   l'usage de la contrainte <code class="literal">NULL</code> et des tables distantes
   sans colonnes sont autorisés. La possibilité de spécifier des valeurs par
   défaut pour les colonnes est aussi une extension de
   <span class="productname">PostgreSQL</span>. L'héritage de table, dans la forme
   définie par <span class="productname">PostgreSQL</span>, n'est pas standard.
   La clause <code class="literal">LIKE</code> de cette command n'est pas standard.
  </p></div>

## Voir aussi { id="id-1.9.3.66.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterforeigntable.html" title="ALTER FOREIGN TABLE"><span class="refentrytitle">ALTER FOREIGN TABLE</span></a>, <a class="xref" href="sql-dropforeigntable.html" title="DROP FOREIGN TABLE"><span class="refentrytitle">DROP FOREIGN TABLE</span></a>, <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a>, <a class="xref" href="sql-createserver.html" title="CREATE SERVER"><span class="refentrytitle">CREATE SERVER</span></a>, <a class="xref" href="sql-importforeignschema.html" title="IMPORT FOREIGN SCHEMA"><span class="refentrytitle">IMPORT FOREIGN SCHEMA</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createforeigndatawrapper.html" title="CREATE FOREIGN DATA WRAPPER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE FOREIGN DATA WRAPPER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-createforeigntable.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createfunction.html" title="CREATE FUNCTION">CREATE FUNCTION <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-createforeigntable.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_foreign_table.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
