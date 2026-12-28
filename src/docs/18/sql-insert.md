---
title: "INSERT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">INSERT</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-insert.html">17</a> / <a href="../16/sql-insert.html">16</a> / <a href="../15/sql-insert.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-importforeignschema.html" title="IMPORT FOREIGN SCHEMA"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> IMPORT FOREIGN SCHEMA</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-insert.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-listen.html" title="LISTEN">LISTEN <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-INSERT"></a><div class="titlepage"></div><a id="id-1.9.3.152.1" class="indexterm"></a></div>

## <span class="refentrytitle">INSERT</span>

<div class="pgContent"><p>INSERT — Insérer de nouvelles lignes dans une table</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">[ WITH [ RECURSIVE ] <em class="replaceable"><code>requête_with</code></em> [, ...] ]
INSERT INTO <em class="replaceable"><code>nom_table</code></em> [ AS <em class="replaceable"><code>alias</code></em> ] [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) ]
    [ OVERRIDING { SYSTEM | USER } VALUE ]
    { DEFAULT VALUES | VALUES ( { <em class="replaceable"><code>expression</code></em> | DEFAULT } [, ...] ) [, ...] | <em class="replaceable"><code>requête</code></em> }
    [ ON CONFLICT [ <em class="replaceable"><code>cible_conflit</code></em> ] <em class="replaceable"><code>action_conflit</code></em> ]
    [ RETURNING [ WITH ( { OLD | NEW } AS <em class="replaceable"><code>alias_sortie</code></em> [, ...] ) ]
                { * | <em class="replaceable"><code>expression_sortie</code></em> [ [ AS ] <em class="replaceable"><code>nom_sortie</code></em> ] } [, ...] ]

<span class="phrase">où <em class="replaceable"><code>cible_conflit</code></em> peut valoir :</span>

    ( { <em class="replaceable"><code>nom_colonne_index</code></em> | ( <em class="replaceable"><code>expression_index</code></em> ) } [ COLLATE <em class="replaceable"><code>collation</code></em> ] [ <em class="replaceable"><code>classe_operateur</code></em> ] [, ...] ) [ WHERE <em class="replaceable"><code>predicat_index</code></em> ]
    ON CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em>

<span class="phrase">et <em class="replaceable"><code>action_conflit</code></em> peut valoir :</span>

    DO NOTHING
    DO UPDATE SET { <em class="replaceable"><code>nom_colonne</code></em> = { <em class="replaceable"><code>expression</code></em> | DEFAULT } |
                    ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) = [ ROW ] ( { <em class="replaceable"><code>expression</code></em> | DEFAULT } [, ...] ) |
                    ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) = ( <em class="replaceable"><code>sous-SELECT</code></em> )
                  } [, ...]
              [ WHERE <em class="replaceable"><code>condition</code></em> ]
  </pre></div>

## Description { id="id-1.9.3.152.5" }

<div class="pgContent"><p>
   <code class="command">INSERT</code> insère de nouvelles lignes dans une
   table. Vous pouvez insérer une ou plusieurs lignes spécifiées
   par les expressions de valeur, ou zéro ou plusieurs lignes
   provenant d'une requête.
  </p><p>
   L'ordre des noms des colonnes n'a pas d'importance. Si
   aucune liste de noms de colonnes n'est donnée,
   toutes les colonnes de la table sont utilisée dans l'ordre de leur déclaration (les
   <em class="replaceable"><code>N</code></em> premiers noms de colonnes si seules <em class="replaceable"><code>N</code></em>
   valeurs de colonnes sont fournies dans la clause <code class="literal">VALUES</code> ou dans
   la <em class="replaceable"><code>requête</code></em>). Les valeurs fournies par la clause
   <code class="literal">VALUES</code> ou par la <em class="replaceable"><code>requête</code></em> sont associées à la
   liste explicite ou implicite des colonnes de gauche à droite.
  </p><p>
   Chaque colonne absente de la liste, implicite ou explicite, des colonnes se voit
   attribuer sa valeur par défaut, s'il y en a une, ou NULL dans le cas contraire.
  </p><p>
   Un transtypage automatique est entrepris lorsque l'expression d'une colonne ne correspond
   pas au type de donnée déclaré.
  </p><p>
   Des <code class="command">INSERT</code> dans des tables pour lesquelles il manque des
   index d'unicité ne seront pas bloqués par des activités concurrentes. Les
   tables avec des index d'unicité pourraient bloquer si des sessions
   concurrentes réalisent des actions qui verrouillent ou modifient des lignes
   correspondant aux valeurs en cours d'insertion dans l'index ; les
   détails sont disponibles dans <a class="xref" href="index-unique-checks.html" title="63.5. Vérification de l'unicité par les index">Section 63.5</a>.
   <code class="literal">ON CONFLICT</code> peut être utilisé pour indiquer une
   action alternative lorsqu'une erreur sur une contrainte unique ou une
   contrainte d'exclusion est levée (voir <a class="xref" href="sql-insert.html#SQL-ON-CONFLICT" title="Clause ON CONFLICT">Clause ON CONFLICT</a>
   ci-dessous).
  </p><p>
   La clause <code class="literal">RETURNING</code> optionnelle fait que
   <code class="command">INSERT</code> calcule et renvoie le(s) valeur(s)
   basée(s) sur chaque ligne en cours d'insertion (ou mises à jour
   si une clause <code class="literal">ON CONFLICT DO UPDATE </code> a été
   utilisée). C'est principalement utile pour obtenir les valeurs qui
   ont été fournies par défaut, comme un numéro de séquence.
   Néanmoins, toute expression utilisant les colonnes de la table
   est autorisée. La syntaxe de la liste <code class="literal">RETURNING</code>
   est identique à celle de la commande <code class="command">SELECT</code>. Seules
   les lignes qui ont été insérées ou mises à jour avec
   succès sont retournées. Par exemple, si une ligne a été
   verrouillée mais non mise à jour parce que la <em class="replaceable"><code>condition</code></em> de la clause <code class="literal">ON
    CONFLICT DO UPDATE ... WHERE</code> n'a pas été satisfaite,
   la ligne ne sera pas renvoyée.
  </p><p>
   Vous devez avoir le droit <code class="literal">INSERT</code> sur une
   table pour insérer des données dedans. Si <code class="literal">ON CONFLICT DO
    UPDATE</code> est indiqué, le droit <code class="literal">UPDATE</code>
   est aussi requis.
  </p><p>
   Si une liste de colonnes est indiquée, vous avez seulement besoin
   d'avoir le droit <code class="literal">INSERT</code> sur les colonnes
   spécifiées. De la même manière, lorsque <code class="literal">ON CONFLICT DO
    UPDATE</code> est indiqué, vous avez seulement besoin d'avoir
   le droit <code class="literal">UPDATE</code> sur les colonnes qui
   sont listées comme à mettre à jour. Cependant, toutes les formes de
   <code class="literal">ON CONFLICT</code> exigent également le droit
   <code class="literal">SELECT</code> sur toutes les colonnes dont les valeurs
   sont lues. Ceci inclut toute colonne mentionnée dans
   <em class="replaceable"><code>cible_conflit</code></em> (ainsi que les colonnes référencées
   par la contrainte arbitre), et toute colonne mentionnée dans une clause
   <code class="literal">ON CONFLICT DO UPDATE</code> <em class="replaceable"><code>expression</code></em>,
   ou dans une clause <code class="literal">WHERE</code> clause <em class="replaceable"><code>condition</code></em>.
  </p><p>
   L'utilisation de la clause <code class="literal">RETURNING</code> requiert
   le droit <code class="literal">SELECT</code> sur toutes les colonnes
   mentionnées dans <code class="literal">RETURNING</code>. Si vous utilisez la
   clause <em class="replaceable"><code>requête</code></em> pour
   insérer des lignes à partir d'une requête, vous avez bien sûr besoin
   d'avoir le droit <code class="literal">SELECT</code> sur toutes les
   tables ou colonnes référencées dans la requête.
  </p></div>

## Paramètres { id="id-1.9.3.152.6" }

### Insertion { id="SQL-INSERTING-PARAMS" }

<div class="pgContent"><p>
    Cette section concerne les paramètres qui peuvent être utilisés
    lors de l'insertion de nouvelles lignes. Les paramètres
    <span class="emphasis"><em>exclusivement</em></span> utilisés avec la clause
    <code class="literal">ON CONFLICT</code> sont décrits séparément.
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>requête_with</code></em></span></dt><dd><p>
       La clause <code class="literal">WITH</code> vous permet de spécifier une
       ou plusieurs sous-requêtes qui peuvent être référencées
       par leur nom dans la commande <code class="command">INSERT</code>. Voir
       <a class="xref" href="queries-with.html" title="7.8. Requêtes WITH (Common Table Expressions)">Section 7.8</a> et <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>
       pour les détails.
      </p><p>
       Il est possible que la <em class="replaceable"><code>requête</code></em> (commande
       <code class="command">SELECT</code>) contienne également une
       clause <code class="literal">WITH</code>. Dans un tel cas, les deux
       ensembles de <em class="replaceable"><code>requête_with</code></em>
       peuvent être référencés à l'intérieur de <em class="replaceable"><code>requête</code></em>, mais le second prime
       dans la mesure où il est plus proche.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
       Le nom (éventuellement préfixé du schéma) d'une table existante.
      </p></dd><dt><span class="term"><em class="replaceable"><code>alias</code></em></span></dt><dd><p>
       Un nom de substitution pour <em class="replaceable"><code>nom_table</code></em>. Lorsqu'un alias est
       indiqué, il masque complètement le nom actuel de la table. Ceci
       est particulièrement utile lorsque <code class="literal">ON CONFLICT DO
        UPDATE</code> fait référence à une table nommée
       <code class="varname">excluded</code>, puisque sinon ce nom serait utilisé pour
       le nom de la table spéciale représentant la ligne proposée à
       l'insertion.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
       Le nom d'une colonne dans la table nommée par <em class="replaceable"><code>nom_table</code></em>. Le nom de la colonne
       peut être qualifié avec un nom de sous-champ ou un indice
       de tableau, si besoin. (L'insertion uniquement dans certains
       champs d'une colonne composite positionne les autres champs à
       NULL.) Lorsque vous référencez une colonne avec <code class="literal">ON
        CONFLICT DO UPDATE</code>, n'incluez pas le nom de la table
       dans la spécification de la colonne. Par exemple, <code class="literal">INSERT
        INTO nom_table ... ON CONFLICT DO UPDATE tab SET nom_table.col = 1</code>
       est invalide (ceci est conforme au comportement général pour
       la commande <code class="command">UPDATE</code>).
      </p></dd><dt><span class="term"><code class="literal">OVERRIDING SYSTEM VALUE</code></span></dt><dd><p>
       Si cette clause est indiquée, alors toutes les valeurs fournies par
       les colonnes d'identité surchargeront les valeurs par défaut générées
       par les séquences.
      </p><p>
       Pour une colonne d'identité définie comme <code class="literal">GENERATED
        ALWAYS</code>, insérer une valeur explicite (autre que
       <code class="literal">DEFAULT</code>) sans préciser soit <code class="literal">OVERRIDING
        SYSTEM VALUE</code> soit <code class="literal">OVERRIDING USER VALUE</code>
       est considéré comme une erreur. (Pour une colonne d'identité définie
       comme <code class="literal">GENERATED BY DEFAULT</code>, <code class="literal">OVERRIDING
        SYSTEM VALUE</code> est le comportement normal et le préciser ne
       change rien mais <span class="productname">PostgreSQL</span> l'autorise
       comme extension.)
      </p></dd><dt><span class="term"><code class="literal">OVERRIDING USER VALUE</code></span></dt><dd><p>
       Si cette clause est spécifiée, alors toute valeur fournir pour les
       colonnes d'identité sont ignorées et les valeurs par défaut générée
       par la séquence sont appliquées.
      </p><p>
       Cette clause est utile par exemple lors de la copie de valeur entre
       des tables. Écrire <code class="literal">INSERT INTO tbl2 OVERRIDING USER VALUE
        SELECT * FROM tbl1</code> copiera de <code class="literal">tbl1</code> toutes
       les colonnes de <code class="literal">tbl2</code> qui ne sont pas des colonnes
       d'identité dans <code class="literal">tbl2</code> alors que des valeurs pour les
       colonnes d'identité dans <code class="literal">tbl2</code> seront générées par
       les séquences associées avec <code class="literal">tbl2</code>.
      </p></dd><dt><span class="term"><code class="literal">DEFAULT VALUES</code></span></dt><dd><p>
       Toutes les colonnes seront remplies avec leur valeur par défaut, comme
       si <code class="literal">DEFAULT</code> était indiqué explicitement pour chaque
       colonne. (Une clause <code class="literal">OVERRIDING</code> n'est pas permise
       dans cette forme.)
      </p></dd><dt><span class="term"><em class="replaceable"><code>expression</code></em></span></dt><dd><p>
       Une expression ou valeur à assigner à la colonne correspondante.
      </p></dd><dt><span class="term"><code class="literal">DEFAULT</code></span></dt><dd><p>
       La colonne correspondante sera remplie avec sa valeur par défaut. Une
       colonne d'identité sera remplie avec une nouvelle valeur générée par
       la séquence associée. Pour une colonne générée, l'indiquer est permis
       mais ne fait que préciser le comportement normal du calcul de la
       colonne à partir de son expression de génération.
      </p></dd><dt><span class="term"><em class="replaceable"><code>requête</code></em></span></dt><dd><p>
       Une requête (commande <code class="command">SELECT</code>) qui fournit
       les lignes à insérer. Référez-vous à la commande <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a> pour une description de la syntaxe.
      </p></dd><dt><span class="term"><em class="replaceable"><code>alias_sortie</code></em></span></dt><dd><p>
       Un nom optionnel de substitut pour les lignes <code class="literal">OLD</code> ou
       <code class="literal">NEW</code> dans la liste <code class="literal">RETURNING</code>.
      </p><p>
       Par défaut, les anciennes valeurs de la table cible peuvent être
       renvoyées en écrivant <code class="literal">OLD.<em class="replaceable"><code>nom_colonne</code></em></code> ou
       <code class="literal">OLD.*</code>, et les nouvelles valeurs peuvent être renvoyées
       en écrivant <code class="literal">NEW.<em class="replaceable"><code>nom_colonne</code></em></code> or
       <code class="literal">NEW.*</code>. Quand un alias est fourni, ces noms sont cachés
       et les lignes anciennes et nouvelles doivent être référencées en utilisant
       l'alias. Par exemple <code class="literal">RETURNING WITH (OLD AS o, NEW AS n) o.*,
       n.*</code>.
      </p></dd><dt><span class="term"><em class="replaceable"><code>expression_sortie</code></em></span></dt><dd><p>
       Une expression à calculer et à retourner par la
       commande <code class="command">INSERT</code> après que chaque
       ligne soit insérée ou mise à jour. L'expression peut
       utiliser n'importe quel nom de colonnes de la table nommée
       <em class="replaceable"><code>nom_table</code></em>. Écrivez
       <code class="literal">*</code> pour renvoyer toutes les colonnes de(s)
       ligne(s) insérée(s) ou mise(s) à jour.
      </p><p>
       Un nom de colonne ou <code class="literal">*</code> doit être qualifié en utilisant
       <code class="literal">OLD</code> ou <code class="literal">NEW</code> ou le <em class="replaceable"><code>alias_sortie</code></em> pour <code class="literal">OLD</code>
       ou <code class="literal">NEW</code>, pour que les anciennes et nouvelles valeurs
       soient renvoyées. Un nom de colonne non qualifié ou <code class="literal">*</code>,
       ou un nom de colonne ou <code class="literal">*</code> qualifié en utilisant le nom
       de la table cible ou l'alias renverra les nouvelles valeurs.
      </p><p>
       Pour un simple <code class="command">INSERT</code>, toutes les anciennes valeurs
       seront <code class="literal">NULL</code>. Néanmoins, pour un <code class="command">INSERT</code>
       avec une clause <code class="literal">ON CONFLICT DO UPDATE</code>, les anciennes
       lignes pourraient ne pas être <code class="literal">NULL</code>.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_sortie</code></em></span></dt><dd><p>
       Un nom à utiliser pour une colonne renvoyée.
      </p></dd></dl></div></div>

### Clause <code class="literal">ON CONFLICT</code> { id="SQL-ON-CONFLICT" }

<div class="pgContent"><a id="id-1.9.3.152.6.3.2" class="indexterm"></a><a id="id-1.9.3.152.6.3.3" class="indexterm"></a><p>
    La clause optionelle <code class="literal">ON CONFLICT</code> indique une
    action alternative lors d'une erreur de violation d'une contrainte
    unique ou d'exclusion. Pour chaque ligne individuelle proposée
    pour l'insertion, soit l'insertion est effectuée, soit si une
    contrainte <span class="emphasis"><em>arbitrale</em></span> ou un index indiqué par
    <em class="parameter"><code>cible_conflit</code></em> est violé, l'action alternative
    <em class="parameter"><code>cible_conflit</code></em> est effectuée. <code class="literal">ON
     CONFLICT DO NOTHING</code> évite simplement d'insérer une ligne
    comme action alternative. Comme action alternative, <code class="literal">ON
     CONFLICT DO UPDATE</code> met à jour la ligne existante en
    conflit avec la ligne proposée pour l'insertion.
   </p><p>
    <em class="parameter"><code>cible_conflit</code></em> peut effectuer une
    <span class="emphasis"><em>inférence d'un index unique</em></span>. L'inférence
    consiste à indiquer un ou plusieurs <em class="replaceable"><code>nom_colonne_index</code></em> et/ou <em class="replaceable"><code>expression_index</code></em>. Tous les index
    uniques de <em class="replaceable"><code>nom_table</code></em>
    qui, indépendamment de l'ordre, contiennent exactement les
    colonnes/expressions <em class="parameter"><code>cible_conflit</code></em> spécifiées
    sont inférés (choisis) comme index arbitraux. Si un <em class="replaceable"><code>predicat_index</code></em> est indiqué, il doit,
    comme une condition supplémentaire pour l'inférence, satisfaire
    les index arbitraux. Notez que cela signifie qu'un index unique
    non partiel (un index unique sans prédicat) sera inféré (et
    donc utilisé par <code class="literal">ON CONFLICT</code>) si un tel index
    remplissant l'ensemble des autres critères est disponible. Si une
    tentative d'inférence est impossible, une erreur est levée.
   </p><p>
    <code class="literal">ON CONFLICT DO UPDATE</code> garantit un traitement
    atomique de <code class="command">INSERT</code> ou de <code class="command">UPDATE</code> ;
    dans la mesure où il n'y a pas d'erreur indépendante,
    l'un de ces deux traitements est garanti, y compris en
    cas d'accès concurrents. Ceci est aussi connu sous le nom
    d'<em class="firstterm">UPSERT</em> (<span class="quote">« <span class="quote">UPDATE ou INSERT</span> »</span>).
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>cible_conflit</code></em></span></dt><dd><p>
       Indique les conflits <code class="literal">ON CONFLICT</code>
       entrainant l'action alternative en choisissant les
       <em class="firstterm">index arbitraux</em>. Soit effectue
       l'<span class="emphasis"><em>inférence d'un index unique</em></span>,
       soit nomme une contrainte explicitement. Pour
       <code class="literal">ON CONFLICT DO NOTHING</code>, l'indication de
       <em class="parameter"><code>cible_conflit</code></em> est facultatif ; s'il est
       omis, les conflits avec toutes les contraintes utilisables
       (et index uniques) sont retenus. Pour <code class="literal">ON CONFLICT
        DO UPDATE</code>, <em class="parameter"><code>cible_conflit</code></em>
       <span class="emphasis"><em>doit</em></span> être indiqué.
      </p></dd><dt><span class="term"><em class="replaceable"><code>action_conflit</code></em></span></dt><dd><p>
       <em class="parameter"><code>action_conflit</code></em> indique une action
       alternative à <code class="literal">ON CONFLICT</code>. Elle peut
       être soit une clause <code class="literal">DO NOTHING</code>, soit une clause
       <code class="literal">DO UPDATE</code> indiquant le détail exact de l'action
       <code class="literal">UPDATE</code> à effectuer en cas de conflit. Les
       clauses <code class="literal">SET</code> et <code class="literal">UPDATE</code>
       dans <code class="literal">ON CONFLICT DO UPDATE</code> ont accès à la
       ligne existante en utilisant le nom de la table (ou un alias),
       et à la ligne proposée à l'insertion en utilisant la table
       spéciale de nom <code class="varname">excluded</code>. Le droit
       <code class="literal">SELECT</code> est requis sur l'ensemble des
       colonnes de la table cible où les colonnes correspondantes de
       <code class="varname">excluded</code> sont lues.
      </p><p>
       Notez que les effets de tous les trigegrs par ligne
       <code class="literal">BEFORE INSERT</code> sont reflétés dans les valeurs
       de <code class="varname">excluded</code>, dans la mesure où ces effets
       peuvent avoir contribués à la ligne exclue de l'insertion.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne_index</code></em></span></dt><dd><p>
       Le nom d'une colonne de <em class="replaceable"><code>nom_table</code></em>. Utilisé pour
       inférer les index arbitraux. Suit le format de <code class="command">CREATE
        INDEX</code>. Le droit <code class="literal">SELECT</code> sur
       <em class="replaceable"><code>nom_colonne_index</code></em>
       est nécessaire.
      </p></dd><dt><span class="term"><em class="replaceable"><code>expression_index</code></em></span></dt><dd><p>
       Similaire à <em class="replaceable"><code>nom_colonne_index</code></em>, mais utilisé
       pour inférer les expressions sur les colonnes de <em class="replaceable"><code>nom_table</code></em> apparaissant dans
       les définitions de l'index (pas de simples colonnes). Suit
       le format de <code class="command">CREATE INDEX</code>. Le droit
       <code class="literal">SELECT</code> sur toutes les colonnes apparaissant
       dans <em class="replaceable"><code>expression_index</code></em>
       est nécessaire.
      </p></dd><dt><span class="term"><em class="replaceable"><code>collation</code></em></span></dt><dd><p>
       Lorsque mentionné, indique que la colonne <em class="replaceable"><code>nom_colonne_index</code></em>
       correspondante ou <em class="replaceable"><code>expression_index</code></em>
       utilise une collation particulière pour être mis en
       correspondance durant l'inférence. Typiquement, ceci est
       omis, dans la mesure où les collations n'ont généralement
       pas d'incidence sur la survenu ou non d'une violation de
       contrainte.
       Suit le format de <code class="command">CREATE INDEX</code>.
      </p></dd><dt><span class="term"><em class="replaceable"><code>classe_operateur</code></em></span></dt><dd><p>
       Lorsque mentionné, elle indique que la colonne <em class="replaceable"><code>nom_colonne_index</code></em> correspondante
       ou <em class="replaceable"><code>expression_index</code></em>
       utilise une classe d'opérateurs en particulier pour être
       mis en correspondance durant l'inférence. Typiquement,
       ceci est omis, dans la mesure où les sémantiques
       d'<span class="emphasis"><em>égalité</em></span> sont souvent équivalentes entre
       les différents types de classes d'opérateurs, ou parce qu'il est
       suffisant de s'appuyer sur le fait que les définitions d'index
       uniques ont une définition pertinente de l'égalité. Suit le
       format de <code class="command">CREATE INDEX</code>.
      </p></dd><dt><span class="term"><em class="replaceable"><code>predicat_index</code></em></span></dt><dd><p>
       Utilisé pour permettre l'inférence d'index uniques
       partiels. Tous les index qui satisfont le prédicat
       (qui ne sont pas nécessairement des index partiels)
       peuvent être inférés. Suit le format de <code class="command">CREATE
        INDEX</code>. Le droit <code class="literal">SELECT</code>
       sur toutes les colonnes apparaissant dans <em class="replaceable"><code>predicat_index</code></em> est nécessaire.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_contrainte</code></em></span></dt><dd><p>
       Spécifie explicitement une <span class="emphasis"><em>contrainte</em></span>
       arbitrale par nom, plutôt que d'inférer une contrainte par
       nom ou index.
      </p></dd><dt><span class="term"><em class="replaceable"><code>condition</code></em></span></dt><dd><p>
       Une expression qui renvoie une valeur de type
       <code class="type">boolean</code>. Seules les lignes pour lesquelles cette
       expression renvoie <code class="literal">true</code> seront mises à jour,
       bien que toutes les lignes seront verrouillées lorsque l'action
       <code class="literal">ON CONFLICT DO UPDATE</code> est prise. Notez que
       <em class="replaceable"><code>condition</code></em> est évaluée en dernier, après
       qu'un conflit ait été identifié comme un candidat à la mise
       à jour.
      </p></dd></dl></div><p>
    Notez que les contraintes d'exclusion ne sont pas supportées comme
    arbitres avec <code class="literal">ON CONFLICT DO UPDATE</code>. Dans tous
    les cas, seules les contraintes <code class="literal">NOT DEFERRABLE</code>
    et les index uniques sont supportés comme arbitres.
   </p><p>
    La commande <code class="command">INSERT</code> avec une clause <code class="literal">ON
     CONFLICT DO UPDATE</code> est une instruction déterministe. Ceci
    signifie que la commande ne sera pas autorisée à modifier n'importe
    quelle ligne individuelle plus d'une fois ; une erreur de violation
    de cardinalité sera levée si cette situation arrive. Les lignes
    proposées à l'insertion ne devraient pas avoir de duplication les
    unes par rapport aux autres relativement aux attributs contraints
    par un index arbitral ou une contrainte.
   </p><p>
    Notez qu'il n'y a pas de support d'une clause <code class="literal">ON CONFLICT DO
     UPDATE</code> d'un <code class="command">INSERT</code> appliquée à une table
    partitionnée pour mettre à jour la clé de partitionnement d'une ligne en
    conflit qui causerait le déplacement de la ligne dans une nouvelle
    partition.
   </p><div class="tip"><h3 class="title">Astuce</h3><p>
     Il est souvent préférable d'utiliser l'inférence d'un
     index unique plutôt que de nommer une contrainte directement en
     utilisant <code class="literal">ON CONFLICT ON CONSTRAINT</code> <em class="replaceable"><code>nom_contrainte</code></em>. L'inférence
     continuera de fonctionner correctement lorsque l'index sous-jacent
     est remplacé par un autre plus ou moins équivalent de manière
     recouvrante, par exemple en utilisant <code class="literal">CREATE UNIQUE INDEX
      ... CONCURRENTLY</code> avant de supprimer l'index remplacé.
    </p></div><div class="warning"><h3 class="title">Avertissement</h3><p>
      Alors que <code class="command">CREATE INDEX CONCURRENTLY</code> ou <code class="command">REINDEX
      CONCURRENTLY</code> s'exécute sur un index d'unicité, les instructions
      <code class="command">INSERT ... ON CONFLICT</code> sur la même table peuvent échouer
      de façon inattendue sur une violation d'unicité.
    </p></div></div>

## Sorties { id="id-1.9.3.152.7" }

<div class="pgContent"><p>
   En cas de succès, la commande <code class="command">INSERT</code> renvoie un code de
   la forme </p><pre class="screen">INSERT <em class="replaceable"><code>oid</code></em> <em class="replaceable"><code>nombre</code></em> </pre><p> <em class="replaceable"><code>nombre</code></em> correspond au nombre de lignes
   insérées ou mises à jour. <em class="replaceable"><code>oid</code></em> vaut toujours 0
   (il s'agissait de l'<acronym class="acronym">OID</acronym> affecté à la ligne insérée si
   <em class="replaceable"><code>count</code></em> valait exactement 1 et que la table cible
   était déclarée <code class="literal">WITH OIDS</code> et 0 dans les autres cas, mais
   créer une table <code class="literal">WITH OIDS</code> n'est plus supporté).
  </p><p>
   Si la commande <code class="command">INSERT</code> contient une clause
   <code class="literal">RETURNING</code>, le résultat sera similaire à celui d'une
   instruction <code class="command">SELECT</code> contenant les colonnes et les valeurs
   définies dans la liste <code class="literal">RETURNING</code>, à partir de la liste
   des lignes insérées ou mises à jour par la commande.
  </p></div>

## Notes { id="id-1.9.3.152.8" }

<div class="pgContent"><p>
   Si la table spécifiée est une table partitionnée, chaque ligne est redirigée
   vers la partition appropriée et insérée dedans.  Si la table spécifiée est
   une partition, une erreur sera remontée si une des lignes en entrée viole la
   contrainte de partition.
  </p><p>
   Vous pouvez aussi considérer l'utilisation de <code class="command">MERGE</code>, vu
   qu'elle mixe des commandes <code class="command">INSERT</code>,
   <code class="command">UPDATE</code> et <code class="command">DELETE</code> en une seule
   instruction. Voir <a class="xref" href="sql-merge.html" title="MERGE"><span class="refentrytitle">MERGE</span></a>.
  </p></div>

## Exemples { id="id-1.9.3.152.9" }

<div class="pgContent"><p>
   Insérer une ligne dans la table <code class="literal">films</code> :

   </p></div>

```sql
INSERT INTO films
	VALUES ('UA502', 'Bananas', 105, '1971-07-13', 'Comédie', '82 minutes');
   
```

<div class="pgContent"><p>
  </p><p>
   Dans l'exemple suivant, la colonne <code class="literal">longueur</code> est omise et
   prend donc sa valeur par défaut :

   </p></div>

```sql
INSERT INTO films (code, titre, did, date_prod, genre)
    VALUES ('T_601', 'Yojimbo', 106, '1961-06-16', 'Drame');
   
```

<div class="pgContent"><p>
  </p><p>
   L'exemple suivant utilise la clause <code class="literal">DEFAULT</code> pour les
   colonnes date plutôt qu'une valeur précise :

   </p></div>

```sql
INSERT INTO films VALUES
    ('UA502', 'Bananas', 105, DEFAULT, 'Comédie', '82 minutes');
INSERT INTO films (code, titre, did, date_prod, genre)
    VALUES ('T_601', 'Yojimbo', 106, DEFAULT, 'Drame');
   
```

<div class="pgContent"><p>
  </p><p>
   Insérer une ligne constituée uniquement de valeurs par défaut :

   </p></div>

```sql
INSERT INTO films DEFAULT VALUES;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour insérer plusieurs lignes en utilisant la syntaxe multi-lignes
   <code class="command">VALUES</code> :

   </p></div>

```sql
INSERT INTO films (code, titre, did, date_prod, genre) VALUES
    ('B6717', 'Tampopo', 110, '1985-02-10', 'Comedy'),
    ('HG120', 'The Dinner Game', 140, DEFAULT, 'Comedy');
   
```

<div class="pgContent"><p>
  </p><p>
   Insérer dans la table <code class="literal">films</code> des lignes extraites de la table
   <code class="literal">tmp_films</code> (la disposition des colonnes est identique dans les deux tables) :

   </p></div>

```sql
INSERT INTO films SELECT * FROM tmp_films WHERE date_prod < '2004-05-07';
   
```

<div class="pgContent"><p>
  </p><p>
   Insérer dans des colonnes de type tableau :
   </p></div>

```sql
-- Créer un jeu de 3 cases sur 3
INSERT INTO tictactoe (game, board[1:3][1:3])
    VALUES (1, '{{" "," "," "},{" "," "," "},{" "," "," "}}');
-- Les indices de l'exemple ci-dessus ne sont pas vraiment nécessaires
INSERT INTO tictactoe (game, board)
    VALUES (2, '{{X," "," "},{" ",O," "},{" ",X," "}}');
   
```

<div class="pgContent"><p>
  </p><p>
   Insérer une ligne simple dans la table <code class="literal">distributeurs</code>, en
   renvoyant le numéro de séquence généré par la clause
   <code class="literal">DEFAULT</code> :

   </p></div>

```sql
INSERT INTO distributeurs (did, dnom) VALUES (DEFAULT, 'XYZ Widgets')
   RETURNING did;
   
```

<div class="pgContent"><p>
  </p><p>
   Augmenter le nombre de ventes du vendeur qui gère le compte Acme
   Corporation, et enregistrer la ligne complètement mise à jour avec l'heure
   courante dans une table de traçage :
   </p></div>

```sql
WITH upd AS (
  UPDATE employees SET sales_count = sales_count + 1 WHERE id =
    (SELECT sales_person FROM accounts WHERE name = 'Acme Corporation')
    RETURNING *
)
INSERT INTO employees_log SELECT *, current_timestamp FROM upd;
   
```

<div class="pgContent"><p>
  </p><p>
   Insérer ou mettre à jour de nouveaux distributeurs comme
   approprié. Suppose qu'un index unique a été défini qui contraint les
   valeurs apparaissant dans la colonne <code class="literal">did</code>. Notez
   que la table spéciale <code class="varname">excluded</code> est utilisée pour
   référencer les valeurs proposées à l'origine pour l'insertion :
   </p></div>

```sql
INSERT INTO distributeurs (did, dnom)
    VALUES (5, 'Gizmo Transglobal'), (6, 'Associated Computing, Inc')
    ON CONFLICT (did) DO UPDATE SET dnom = EXCLUDED.dnom;
   
```

<div class="pgContent"><p>
  </p><p>
   Insérer ou mettre à jour les nouveaux distributeurs comme ci-dessus, en
   renvoyant des informations sur les valeurs existantes qui sont mises à jour
   avec les nouvelles données insérées. Notez que les valeurs renvoyées pour
   <code class="literal">old_did</code> et and <code class="literal">old_dname</code> seront
   <code class="literal">NULL</code> pour les lignes sans conflit :
   </p></div>

```sql
   INSERT INTO distributors (did, dname)
       VALUES (5, 'Gizmo Transglobal'), (6, 'Associated Computing, Inc')
       ON CONFLICT (did) DO UPDATE SET dname = EXCLUDED.dname
       RETURNING old.did AS old_did, old.dname AS old_dname,
                 new.did AS new_did, new.dname AS new_dname;
   
```

<div class="pgContent"><p>
  </p><p>
   Insérer un distributeur, ou ne fait rien pour les lignes proposées
   à l'insertion lorsqu'une ligne existante, exclue (une ligne avec une
   contrainte correspondante sur une ou plusieurs colonnes après que les
   triggers après ou avant se soient déclenchés) existe. L'exemple
   suppose qu'un index unique a été défini qui contraint les valeurs
   apparaissant dans la colonne <code class="literal">did</code> :
   </p></div>

```sql
INSERT INTO distributeurs (did, dnom) VALUES (7, 'Redline GmbH')
    ON CONFLICT (did) DO NOTHING;
   
```

<div class="pgContent"><p>
  </p><p>
   Insérer ou mettre à jour de nouveaux distributeurs comme
   approprié. L'exemple suppose qu'un index unique a été
   défini qui contraint les valeurs apparaissant dans la colonne
   <code class="literal">did</code>. La clause <code class="literal">WHERE</code> est
   utilisée pour limiter les lignes mises à jour (toutes les lignes
   existantes non mises à jour seront tout de même verrouillées) :
   </p></div>

```sql
-- Ne pas mettre à jour les distributeurs existants avec un certain code postal
INSERT INTO distributeurs AS d (did, dnom) VALUES (8, 'Anvil Distribution')
    ON CONFLICT (did) DO UPDATE
    SET dnom = EXCLUDED.dnom || ' (précédemment ' || d.dnom || ')'
    WHERE d.code_postal <> '21201';

-- Nomme une contrainte directement dans l'instruction (utilise
-- l'index associé pour décider de prendre l'action DO NOTHING)
INSERT INTO distributeurs (did, dnom) VALUES (9, 'Antwerp Design')
    ON CONFLICT ON CONSTRAINT distributeurs_pkey DO NOTHING;
   
```

<div class="pgContent"><p>
  </p><p>
   Insérer un nouveau distributeur si possible ; sinon <code class="literal">DO
    NOTHING</code>. L'exemple suppose qu'un index unique a été
   défini qui contraint les valeurs apparaissant dans la colonne
   <code class="literal">did</code> à un sous-ensemble des lignes où la
   colonne booléenne <code class="literal">est_actif</code> est évaluée à
   <code class="literal">true</code> :
   </p></div>

```sql
-- Cette instruction pourrait inférer un index unique partiel sur "did"
-- avec un prédicat de type "WHERE est_actif", mais il pourrait aussi
-- juste utiliser une contrainte unique régulière sur "did"
INSERT INTO distributeurs (did, dnom) VALUES (10, 'Conrad International')
    ON CONFLICT (did) WHERE est_actif DO NOTHING;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.152.10" }

<div class="pgContent"><p>
   <code class="command">INSERT</code> est conforme au standard SQL, sauf la clause
   <code class="literal">RETURNING</code> qui est une extension
   <span class="productname">PostgreSQL</span>, comme la possibilité d'utiliser la
   clause <code class="literal">WITH</code> avec l'instruction <code class="command">INSERT</code>,
   et de spécifier une action alternative avec <code class="literal">ON CONFLICT</code>.
   Le standard n'autorise toutefois pas l'omission de la liste des noms de
   colonnes alors qu'une valeur n'est pas affectée à chaque colonne, que ce soit
   à l'aide de la clause <code class="literal">VALUES</code> ou à partir de la
   <em class="replaceable"><code>requête</code></em>.  Si vous préférez une instruction plus
   conforme au standard SQL que <code class="literal">ON CONFLICT</code>, voir <a class="xref" href="sql-merge.html" title="MERGE"><span class="refentrytitle">MERGE</span></a>.
  </p><p>
   Le standard SQL spécifie que <code class="literal">OVERRIDING SYSTEM VALUE</code>
   ne peut être spécifié que si une colonne d'identité qui est toujours générée
   existe. PostgreSQL autorise cette clause dans tous les cas et l'ignore si
   elle ne s'applique pas.
  </p><p>
   Les limitations possibles de la clause <em class="replaceable"><code>requête</code></em>
   sont documentées sous <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-importforeignschema.html" title="IMPORT FOREIGN SCHEMA"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> IMPORT FOREIGN SCHEMA</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-insert.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-listen.html" title="LISTEN">LISTEN <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-insert.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/insert.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
