---
title: "CREATE INDEX"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE INDEX</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createindex.html">18</a> / <strong>17</strong> / <a href="../16/sql-createindex.html">16</a> / <a href="../15/sql-createindex.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-creategroup.html" title="CREATE GROUP"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE GROUP</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createindex.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createlanguage.html" title="CREATE LANGUAGE">CREATE LANGUAGE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATEINDEX"></a><div class="titlepage"></div><a id="id-1.9.3.69.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE INDEX</span>

<div class="pgContent"><p>CREATE INDEX — Définir un nouvel index</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE [ UNIQUE ] INDEX [ CONCURRENTLY ] [ [ IF NOT EXISTS ] <em class="replaceable"><code>nom</code></em> ] ON [ ONLY ] <em class="replaceable"><code>nom_table</code></em> [ USING <em class="replaceable"><code>méthode</code></em> ]
    ( { <em class="replaceable"><code>nom_colonne</code></em> | ( <em class="replaceable"><code>expression</code></em> ) } [ COLLATE <em class="replaceable"><code>collation</code></em> ] [ <em class="replaceable"><code>classeop</code></em> [ ( <em class="replaceable"><code>parametre_classeop</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] ) ] ] [ ASC | DESC ] [ NULLS { FIRST | LAST } ] [, ...] )
    [ INCLUDE ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) ]
    [ NULLS [ NOT ] DISTINCT ]
    [ WITH ( <em class="replaceable"><code>parametre_stockage</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] ) ]
    [ TABLESPACE <em class="replaceable"><code>nom_espacelogique</code></em> ]
    [ WHERE <em class="replaceable"><code>prédicat</code></em> ]
  </pre></div>

## Description { id="id-1.9.3.69.5" }

<div class="pgContent"><p>
   <code class="command">CREATE INDEX</code> construit un index sur le (ou les)
   colonne(s) spécifiée(s) de la relation spécifiée, qui peut être une table ou
   une vue matérialisée. Les index
   sont principalement utilisés pour améliorer les performances de la base de
   données (bien qu'une utilisation inappropriée puisse produire l'effet inverse).
  </p><p>
   Les champs clé pour l'index sont spécifiés à l'aide de noms des colonnes ou
   par des expressions écrites entre parenthèses. Plusieurs champs peuvent
   être spécifiés si la méthode d'indexation supporte les index multi-colonnes.
  </p><p>
   Un champ d'index peut être une expression calculée à partir des valeurs d'une
   ou plusieurs colonnes de la ligne de table. Cette fonctionnalité peut être
   utilisée pour obtenir un accès rapide à des données obtenues par
   transformation des données basiques. Par exemple, un index calculé sur
   <code class="literal">upper(col)</code> autorise la clause
   <code class="literal">WHERE upper(col) = 'JIM'</code> à utiliser un index.
  </p><p>
   <span class="productname">PostgreSQL</span> fournit les méthodes d'indexation
   B-tree (NDT : arbres balancés), hash (NDT : hachage),
   GiST (NDT : arbres de recherche généralisés), SP-GiST, GIN et BRIN.
   Il est possible, bien que compliqué,
   de définir des méthodes d'indexation utilisateur.
  </p><p>
   Lorsque la clause <code class="literal">WHERE</code> est présente, un
   <em class="firstterm">index partiel</em> est créé. Un index partiel est un index
   ne contenant des entrées que pour une portion d'une table, habituellement
   la portion sur laquelle l'indexation est la plus utile. Par
   exemple, si une table contient des ordres facturés et d'autres qui ne le sont pas,
   et que les ordres non facturés n'occupent qu'une petite fraction du total de
   la table, qui plus est fréquemment utilisée, les performances sont
   améliorées par la création d'un index sur cette portion. Une
   autre application possible est l'utilisation de la clause <code class="literal">WHERE</code>
   en combinaison avec <code class="literal">UNIQUE</code> pour assurer l'unicité sur un sous-ensemble
   d'une table. Voir <a class="xref" href="indexes-partial.html" title="11.8. Index partiels">Section 11.8</a> pour plus de renseignements.
  </p><p>
   L'expression utilisée dans la clause <code class="literal">WHERE</code> peut ne
   faire référence qu'à des colonnes de la table sous-jacente, mais elle peut
   utiliser toutes les colonnes, pas uniquement celles indexées.
   Actuellement, les sous-requêtes et les expressions d'agrégats sont aussi
   interdites dans la clause <code class="literal">WHERE</code>. Les mêmes restrictions
   s'appliquent aux champs d'index qui sont des expressions.
  </p><p>
   Toutes les fonctions et opérateurs utilisés dans la définition d'index
   doivent être <span class="quote">« <span class="quote">immutable</span> »</span> (NDT : immuable), c'est-à-dire que leur résultat ne doit
   dépendre que de leurs arguments et jamais d'une influence externe
   (telle que le contenu d'une autre table ou l'heure). Cette
   restriction permet de s'assurer que le comportement de l'index est strictement
   défini. Pour utiliser une fonction utilisateur dans une
   expression d'index ou dans une clause <code class="literal">WHERE</code>, cette fonction
   doit être marquée immutable lors de sa création.
  </p></div>

## Paramètres { id="id-1.9.3.69.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">UNIQUE</code></span></dt><dd><p>
      Le système vérifie la présence de valeurs dupliquées dans la table à la
      création de l'index (si des données existent déjà) et à chaque fois
      qu'une donnée est ajoutée. Les tentatives d'insertion ou de mises à jour
      qui résultent en des entrées dupliquées engendrent une erreur.
     </p><p>
      Des restrictions supplémentaires s'appliquent quand des index uniques
      sont appliquées aux tables partitionnées. Voir <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a>.
     </p></dd><dt><span class="term"><code class="literal">CONCURRENTLY</code></span></dt><dd><p>
      Quand cette option est utilisée, <span class="productname">PostgreSQL</span>
      construira l'index sans prendre de verrous qui bloquent les insertions,
      mises à jour, suppression en parallèle sur cette table ;
      la construction d'un index standard verrouille les écritures (mais pas
      les lectures) sur la table jusqu'à la fin de la construction. Il
      est nécessaire d'avoir quelques connaissances avant d'utiliser
      cette option  --  voir <a class="xref" href="sql-createindex.html#SQL-CREATEINDEX-CONCURRENTLY" title="Construire des index en parallèle">Construire des index en parallèle</a>.
     </p><p>
      Pour les tables temporaires, <code class="command">CREATE INDEX</code> est toujours
      non concurrent car aucune autre session n'y a accès, et la création d'index
      non concurrent est moins coûteuse.
     </p></dd><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Ne renvoie pas une erreur si une relation existe avec le même nom. Un
      message est renvoyé dans ce cas. Notez qu'il n'existe pas de garantie
      que l'index existant ressemble à celui qui aurait été créé. Le nom
      d'index est requis quand <code class="literal">IF NOT EXISTS</code> est spécifié.
     </p></dd><dt><span class="term"><code class="literal">INCLUDE</code></span></dt><dd><p>
      La clause optionnelle <code class="literal">INCLUDE</code> indique une liste de
      colonnes qui seront incluses dans l'index comme des colonnes
      <em class="firstterm">non clés</em>. Une colonne non clé ne peut pas être
      utilisée dans la qualification d'une recherche par parcours d'index, et
      elle est ignorée pour la contrainte d'unicité ou d'exclusion assurée par
      l'index. Néanmoins, un parcours d'index couvrant peut renvoyer le
      contenu des colonnes non clés sans avoir à visiter la table de l'index
      car il est directement disponible dans l'index. De façon, l'ajout de
      colonnes non clés autorise l'utilisation de parcours d'index couvrants
      pour les requêtes qui, autrement, ne les auraient pas utilisés.
     </p><p>
      Il est conseillé de rester prudent sur l'ajout de colonnes non clés dans
      un index, tout spécialement pour les colonnes larges. Si un
      enregistrement d'un index dépasse la taille maximale autorisée pour le
      type de l'index l'insertion de données échouera. Dans tous les cas, les
      colonnes non clés dupliquent les données de la table et augmentent la
      taille de l'index, ralentissant potentiellement les recherches.
      De plus, la déduplication des index B-tree n'est jamais utilisé avec les
      index qui ont une colonne qui ne fait partie de la clé.
     </p><p>
      Les colonnes listées dans la clause <code class="literal">INCLUDE</code> n'ont pas
      besoin de classes d'opérateurs appropriées. La clause peut contenir les
      colonnes dont les types de données n'ont pas de classes d'opérateurs
      définis pour une méthode d'accès donnée.
     </p><p>
      Les expressions ne sont pas supportées comme colonnes incluses car elles
      ne peuvent pas être utilisées dans des parcours d'index couvrants.
     </p><p>
      Actuellement, seules les méthodes d'accès B-tree, GiST et SP-GiST tirent
      parti de cette fonctionnalité.
      Pour ces index, les valeurs des colonnes listées dans la clause
      <code class="literal">INCLUDE</code> sont incluses dans les enregistrements feuilles qui
      correspondent à des enregistrements de lignes de table, mais ne sont pas incluses
      dans les enregistrements de plus haut niveau.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de l'index à créer. Aucun nom de schéma ne peut être inclus
      ici ; l'index est toujours créé dans le même schéma que sa table
      parent.
      Le nom de l'index doit être distinct du nom de toute autre relation
      (table, séquence, index, vue, vue matérialisée, ou table distante)
      pour ce schéma.
      Si le nom est omis, <span class="productname">PostgreSQL</span>
      choisit un nom convenable basé sur le nom de la table parent et celui
      des colonnes indexées.
     </p></dd><dt><span class="term"><code class="literal">ONLY</code></span></dt><dd><p>
      Indique de ne pas faire de récursion pour la création des index sur les
      partitions si la table est partitionnée. Par défaut, la récursion a
      lieu.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom de la table à indexer (éventuellement qualifié du nom du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>méthode</code></em></span></dt><dd><p>
      Le nom de la méthode à utiliser pour l'index. Les choix sont
      <code class="literal">btree</code>, <code class="literal">hash</code>,
      <code class="literal">gist</code>, <code class="literal">spgist</code>,
      <code class="literal">gin</code> et <code class="literal">brin</code>.
      ou les méthodes d'accès installées par l'utilisateur comme
      <a class="link" href="bloom.html" title="F.6. bloom -- méthode d'accès aux index pour des filtres bloom">bloom</a>.
      La méthode par défaut est <code class="literal">btree</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
      Le nom d'une colonne de la table.
     </p></dd><dt><span class="term"><em class="replaceable"><code>expression</code></em></span></dt><dd><p>
      Une expression basée sur une ou plusieurs colonnes de la table.
      L'expression doit habituellement être écrite entre
      parenthèses, comme la syntaxe le précise. Néanmoins, les parenthèses
      peuvent être omises si l'expression a la forme d'un appel de
      fonction.
     </p></dd><dt><span class="term"><em class="replaceable"><code>collation</code></em></span></dt><dd><p>
      Le nom du collationnement à utiliser pour l'index. Par défaut, l'index
      utilise le collationnement déclaré pour la colonne à indexer ou
      le collationnement résultant de l'expression à indexer. Les index
      avec des collationnements spécifiques peuvent être utiles pour les
      requêtes qui impliquent des expressions utilisant des collationnements
      spécifiques.
     </p></dd><dt><span class="term"><em class="replaceable"><code>classeop</code></em></span></dt><dd><p>
      Le nom d'une classe d'opérateurs. Voir plus bas pour les détails.
     </p></dd><dt><span class="term"><em class="replaceable"><code>opclass_parameter</code></em></span></dt><dd><p>
      The name of an operator class parameter. See below for details.
     </p></dd><dt><span class="term"><code class="literal">ASC</code></span></dt><dd><p>
      Spécifie un ordre de tri ascendant (valeur par défaut).
     </p></dd><dt><span class="term"><code class="literal">DESC</code></span></dt><dd><p>
      Spécifie un ordre de tri descendant.
     </p></dd><dt><span class="term"><code class="literal">NULLS FIRST</code></span></dt><dd><p>
      Spécifie que les valeurs NULL sont présentées avant les valeurs non
      NULL. Ceci est la valeur par défaut quand <code class="literal">DESC</code> est
      indiqué.
     </p></dd><dt><span class="term"><code class="literal">NULLS LAST</code></span></dt><dd><p>
      Spécifie que les valeurs NULL sont présentées après les valeurs non
      NULL. Ceci est la valeur par défaut quand <code class="literal">ASC</code> est
      indiqué.
     </p></dd><dt><span class="term"><code class="literal">NULLS DISTINCT</code><br /></span><span class="term"><code class="literal">NULLS NOT DISTINCT</code></span></dt><dd><p>
      Spécifique pour un index d'unicité si les valeurs NULL doivent être
      considérées comme distinctes (différentes). Par défaut, elles sont
      considérées distinctes, pour qu'un index d'unicité permette de stocker
      plusieurs valeurs NULL dans la colonne associée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>paramètre_stockage</code></em></span></dt><dd><p>
      Le nom d'un paramètre de stockage spécifique à la méthode d'indexage.
      Voir <a class="xref" href="sql-createindex.html#SQL-CREATEINDEX-STORAGE-PARAMETERS" title="Paramètres de stockage des index">Paramètres de stockage des index</a> pour les
      détails.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_espacelogique</code></em></span></dt><dd><p>
      Le tablespace dans lequel créer l'index. S'il n'est pas précisé,
      <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TABLESPACE">default_tablespace</a> est consulté, sauf
      si la table est temporaire auquel cas <a class="xref" href="runtime-config-client.html#GUC-TEMP-TABLESPACES">temp_tablespaces</a>
      est utilisé.
     </p></dd><dt><span class="term"><em class="replaceable"><code>prédicat</code></em></span></dt><dd><p>
      L'expression de la contrainte pour un index partiel.
     </p></dd></dl></div></div>

### Paramètres de stockage des index { id="SQL-CREATEINDEX-STORAGE-PARAMETERS" }

<div class="pgContent"><p>
    La clause <code class="literal">WITH</code> optionnelle spécifie des
    <em class="firstterm">paramètres de stockage</em> pour l'index. Chaque méthode
    d'indexage peut avoir son propre ensemble de paramètres de stockage. Les
    méthodes d'index B-tree, hash, GiST et SP-GiST acceptent toutes ce
    paramètre :
   </p><div class="variablelist"><dl class="variablelist"><dt id="INDEX-RELOPTION-FILLFACTOR"><span class="term"><code class="literal">fillfactor</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.69.6.3.3.1.1.3" class="indexterm"></a>
     </span> <a href="#INDEX-RELOPTION-FILLFACTOR" class="id_link">#</a></dt><dd><p>
       Le facteur de remplissage pour un index est un pourcentage qui détermine
       à quel point les pages d'index seront remplies par la méthode
       d'indexage. Pour les B-tree, les pages enfants sont remplies jusqu'à ce
       pourcentage lors de la construction initiale de l'index, et aussi lors
       de l'extension de l'index sur la droite (ajoutant les valeurs de clé les
       plus importantes). Si les pages deviennent ensuite totalement remplies,
       elles seront partagées, amenant une fragmentation de la structure sur disque
       de l'index. Les arbres B-tree utilisent un facteur de remplissage de 90%
       par défaut mais toute valeur entière comprise entre 10 et 100 peut être
       choisie.
      </p><p>
       Les index B-tree sur des tables où de nombreuses insertions et/ou mises
       à jour sont prévues peuvent bénéficier d'un facteur de remplissage
       plus bas lors du <code class="command">CREATE INDEX</code> (suivant le
       chargement en masse dans la table). Les valeurs dans l'intervalle 50 -
       90 peut utilement <span class="quote">« <span class="quote">diminuer</span> »</span> le <span class="emphasis"><em>taux</em></span>
       de division de blocs au début de la vie de l'index B-tree
       (baisser ainsi le facteur de remplissage peut même diminuer le nombre
       absolu de divisions de blocs, bien que cet effet est fortement
       dépendant de la charge de travail). La technique de suppression de
       l'index B-Tree du bas vers le haut décrite dans <a class="xref" href="btree.html#BTREE-DELETION" title="64.1.4.2. Suppression ascendante d'index">Section 64.1.4.2</a> est dépendent sur la place
       <span class="quote">« <span class="quote">supplémentaire</span> »</span> disponible dans les blocs pour des
       versions <span class="quote">« <span class="quote">supplémentaires</span> »</span> de lignes, et ainsi peut être
       affectée par le facteur de remplissage (bien que l'effet n'est
       habituellement pas significatif).
      </p><p>
       Dans les autres cas spécifiques, il pourrait être utile d'augmenter le
       facteur de remplissage à 100 au moment du <code class="command">CREATE
       INDEX</code> comme moyen de maximiser l'utilisation de l'espace.
       Vous devez seulement le considérer quand vous êtes complètement sûr
       que la table est statique (autrement dit qu'elle ne sera jamais
       affectée par des insertions ou des mises à jour). Une configuration du
       facteur de remplissage à 100 risque autrement de
       <span class="emphasis"><em>baisser</em></span> les performances : même un petit
       nombre de mises à jour ou d'insertions peut causer une soudaine
       explosion des divisions de blocs.
      </p><p>
       Les autres méthodes d'index utilisent le facteur de remplissage de
       façon différente mais grossièrement identique ; le facteur de
       remplissage par défaut varie suivant les méthodes.
      </p></dd></dl></div><p>
    Les index B-tree acceptent aussi ce paramètre :
   </p><div class="variablelist"><dl class="variablelist"><dt id="INDEX-RELOPTION-DEDUPLICATE-ITEMS"><span class="term"><code class="literal">deduplicate_items</code> (<code class="type">boolean</code>)
      <a id="id-1.9.3.69.6.3.5.1.1.3" class="indexterm"></a>
     </span> <a href="#INDEX-RELOPTION-DEDUPLICATE-ITEMS" class="id_link">#</a></dt><dd><p>
       Contrôle l'utilisation de la technique de déduplication pour les
       index B-tree décrite dans <a class="xref" href="btree.html#BTREE-DEDUPLICATION" title="64.1.4.3. Dédoublement">Section 64.1.4.3</a>. Configurer
       à <code class="literal">ON</code> ou <code class="literal">OFF</code> pour activer ou
       désactiver l'optimisation. (Les écritures alternatives de
       <code class="literal">ON</code> et <code class="literal">OFF</code> sont autorisées
       comme décrit dans <a class="xref" href="config-setting.html" title="19.1. Paramètres de configuration">Section 19.1</a>.) La valeur par
       défaut est <code class="literal">ON</code>.
      </p><div class="note"><h3 class="title">Note</h3><p>
        Configurer <code class="literal">deduplicate_items</code> à off via
	<code class="command">ALTER INDEX</code> empêche le déclenchement de
	la déduplication pour les insertions futures, mais cela
	ne change pas le contenu actuel de l'index.
       </p></div></dd></dl></div><p>
    Les index GiST acceptent en option ce paramètre :
   </p><div class="variablelist"><dl class="variablelist"><dt id="INDEX-RELOPTION-BUFFERING"><span class="term"><code class="literal">buffering</code> (<code class="type">enum</code>)
      <a id="id-1.9.3.69.6.3.7.1.1.3" class="indexterm"></a>
     </span> <a href="#INDEX-RELOPTION-BUFFERING" class="id_link">#</a></dt><dd><p>
       Détermine si la technique de construction par tampon décrite dans <a class="xref" href="gist.html#GIST-BUFFERING-BUILD" title="64.2.4.1. Méthodes de construction d'index GiST">Section 64.2.4.1</a> est utilisé pour construire l'index.
       À <code class="literal">OFF</code>, cette technique est désactivée. À
       <code class="literal">ON</code>, elle est activée. À <code class="literal">AUTO</code>,
       elle est initialement désactivée mais peut être activée quand la
       taille de l'index atteint <a class="xref" href="runtime-config-query.html#GUC-EFFECTIVE-CACHE-SIZE">effective_cache_size</a>.
       La valeur par défaut est <code class="literal">AUTO</code>. Notez que si la
       construction triée est possible, elle sera utilisée à la place de la
       construction par tampon à moins que <code class="literal">buffering=ON</code> ne
       soit spécifié.
      </p></dd></dl></div><p>
    Les index GIN acceptent plusieurs paramètres supplémentaires :
   </p><div class="variablelist"><dl class="variablelist"><dt id="INDEX-RELOPTION-FASTUPDATE"><span class="term"><code class="literal">fastupdate</code> (<code class="type">boolean</code>)
      <a id="id-1.9.3.69.6.3.9.1.1.3" class="indexterm"></a>
     </span> <a href="#INDEX-RELOPTION-FASTUPDATE" class="id_link">#</a></dt><dd><p>
       Ce paramètre régit l'utilisation de la technique de mise à jour rapide
       décrite dans <a class="xref" href="gin.html#GIN-FAST-UPDATE" title="64.4.4.1. Technique GIN de mise à jour rapide">Section 64.4.4.1</a>. C'est un paramètre
       booléen : <code class="literal">ON</code> active la mise à jour rapide,
       <code class="literal">OFF</code> la désactive. La valeur par défaut est
       <code class="literal">ON</code>.
      </p><div class="note"><h3 class="title">Note</h3><p>
        Désactiver <code class="literal">fastupdate</code> via <code class="command">ALTER
         INDEX</code> empêche les insertions futures d'aller dans la liste
        d'entrées d'index à traiter, mais ne nettoie pas les entrées précédentes
        de cette liste. Vous voudrez peut être ensuite exécuter un
        <code class="command">VACUUM</code> sur la table ou exécuter la fonction
        <code class="function">gin_clean_pending_list</code>, afin de garantir que
        la liste à traiter soit vidée.
       </p></div></dd><dt id="INDEX-RELOPTION-GIN-PENDING-LIST-LIMIT"><span class="term"><code class="literal">gin_pending_list_limit</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.69.6.3.9.2.1.3" class="indexterm"></a>
     </span> <a href="#INDEX-RELOPTION-GIN-PENDING-LIST-LIMIT" class="id_link">#</a></dt><dd><p>
       Personnalise le paramètre <a class="xref" href="runtime-config-client.html#GUC-GIN-PENDING-LIST-LIMIT">gin_pending_list_limit</a>.
       Cette valeur est spécifiée en ko.
      </p></dd></dl></div><p>
    Les index <acronym class="acronym">BRIN</acronym> acceptent différents paramètres :
   </p><div class="variablelist"><dl class="variablelist"><dt id="INDEX-RELOPTION-PAGES-PER-RANGE"><span class="term"><code class="literal">pages_per_range</code> (<code class="type">integer</code>)
      <a id="id-1.9.3.69.6.3.11.1.1.3" class="indexterm"></a>
     </span> <a href="#INDEX-RELOPTION-PAGES-PER-RANGE" class="id_link">#</a></dt><dd><p>
       Définit le nombre de blocs de table qui sera résumé en un intervalle de
       blocs pour chaque entrée dans un index <acronym class="acronym">BRIN</acronym> (voir
       <a class="xref" href="brin.html#BRIN-INTRO" title="64.5.1. Introduction">Section 64.5.1</a> pour plus de détails). La valeur par
       défaut est <code class="literal">128</code>.
      </p></dd><dt id="INDEX-RELOPTION-AUTOSUMMARIZE"><span class="term"><code class="literal">autosummarize</code> (<code class="type">boolean</code>)
      <a id="id-1.9.3.69.6.3.11.2.1.3" class="indexterm"></a>
     </span> <a href="#INDEX-RELOPTION-AUTOSUMMARIZE" class="id_link">#</a></dt><dd><p>
       Définit si le lancement d'un calcul de résumé doit être mis en queue pour
       l'intervalle de blocs précédent chaque fois qu'une insertion est détectée
       sur l'intervalle suivant.
       Voir <a class="xref" href="brin.html#BRIN-OPERATION" title="64.5.1.1. Maintenance de l'index">Section 64.5.1.1</a> pour plus de détails.
       La valeur par défaut est <code class="literal">off</code>.
      </p></dd></dl></div><p>
    Les index GiST acceptent en plus ce paramètre :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">buffering</code></span></dt><dd><p>
       Détermine si la technique de construction avec tampons décrite dans
       <a class="xref" href="gist.html#GIST-BUFFERING-BUILD" title="64.2.4.1. Méthodes de construction d'index GiST">Section 64.2.4.1</a> est utilisée pour construire l'index.
       À <code class="literal">OFF</code>, cette technique n'est pas utilisée. À
       <code class="literal">ON</code>, elle est utilisée. À <code class="literal">AUTO</code>, elle
       est au départ désactivée mais elle est activée une fois que la taille de
       l'index atteint <a class="xref" href="runtime-config-query.html#GUC-EFFECTIVE-CACHE-SIZE">effective_cache_size</a>. La valeur
       par défaut est <code class="literal">AUTO</code>.
      </p></dd></dl></div></div>

### Construire des index en parallèle { id="SQL-CREATEINDEX-CONCURRENTLY" }

<div class="pgContent"><a id="id-1.9.3.69.6.4.2" class="indexterm"></a><p>
    Créer un index peut interférer avec les opérations normales d'une base de
    données. Habituellement, <span class="productname">PostgreSQL</span> verrouille
    la table à indexer pour la protéger des écritures et construit l'index
    complet avec un seul parcours de la table. Les autres transactions peuvent
    toujours lire la table mais s'ils essaient d'insérer, mettre à jour,
    supprimer des lignes dans la table, elles seront bloquées jusqu'à la fin
    de la construction de l'index. Ceci peut avoir un effet sérieux si le
    système est une base en production. Les très grosses tables peuvent demander
    plusieurs heures pour être indexées. Même pour les petites tables, une
    construction d'index peut bloquer les processus qui voudraient écrire
    dans la table pendant des périodes longues sur un système de production.
   </p><p>
    <span class="productname">PostgreSQL</span> supporte la construction des index
    sans verrouillage des écritures. Cette méthode est appelée en précisant
    l'option <code class="literal">CONCURRENTLY</code> de <code class="command">CREATE INDEX</code>.
    Quand cette option est utilisée, <span class="productname">PostgreSQL</span>
    doit réaliser deux parcours de table et, en plus, il doit attendre que toutes
    les transactions existantes qui peuvent modifier ou utiliser cet index se terminent.
    Du coup, cette méthode requiert
    plus de temps qu'une construction standard de l'index et est bien plus
    longue à se terminer. Néanmoins, comme cela autorise la poursuite des
    opérations pendant la construction de l'index, cette méthode est utile
    pour ajouter de nouveaux index dans un environnement en production. Bien
    sûr, la charge CPU et I/O supplémentaire imposée par la création de l'index
    peut ralentir les autres opérations.
   </p><p>
    Dans la construction en parallèle d'un index, l'index est enregistré sous
    la forme d'un index <span class="quote">« <span class="quote">invalide</span> »</span> dans
    les catalogues systèmes dans une transaction, puis les deux parcours de
    table interviennent dans deux transactions supplémentaires. Avant chaque
    parcours de table, la construction de l'index doit attendre la fin des
    transactions en cours qui ont modifié la table. Après le deuxième
    parcours, la construction doit attendre la fin de toute transactions
    ayant une image de base (un snapshot, voir <a class="xref" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">Chapitre 13</a>) datant
    d'avant le deuxième parcours pour se terminer, ceci incluant les
    transactions utilisées par toute phase des constructions concurrentes
    d'index sur les autres tables, si les index impliqués sont partiels ou
    ont des colonnes qui ne sont pas des références de colonne simple.
    Ensuite, l'index peut être marqué comme <span class="quote">« <span class="quote">valide</span> »</span> et utilisable,
    et la commande
    <code class="command">CREATE INDEX</code> se termine. Néanmoins, même après cela,
    l'index pourrait ne pas être immédiatement utilisable pour les autres
    requêtes : dans le pire des cas, il ne peut pas être utilisé tant
    que des transactions datant d'avant le début de la création de l'index
    existent.
   </p><p>
    Si un problème survient lors du parcours de la table, comme un deadlock ou
    une violation d'unicité dans un index unique, la commande <code class="command">CREATE
     INDEX</code> échouera mais laissera derrière un index
    <span class="quote">« <span class="quote">invalide</span> »</span>. Cet index sera ignoré
    par les requêtes car il pourrait être incomplet ; néanmoins il
    consommera quand même du temps lors des mises à jour de l'index. La
    commande <code class="command">\d</code> de <span class="application">psql</span> rapportera
    cet index comme <code class="literal">INVALID</code> :

    </p><pre class="programlisting">
	postgres=# \d tab
	Table "public.tab"
 Column |  Type   | Collation | Nullable | Default
--------+---------+-----------+----------+---------
 col    | integer |           |          |
	Indexes:
	"idx" btree (col) INVALID
    </pre><p>

    La méthode de récupération
    recommandée dans de tels cas est de supprimer l'index et de tenter de
    nouveau un <code class="command">CREATE INDEX CONCURRENTLY</code>. (Une autre
    possibilité est de reconstruire l'index avec <code class="command">REINDEX CONCURRENTLY</code>.)
   </p><p>
    Lors de la construction d'un index unique en parallèle, la contrainte d'unicité
    est déjà placée pour les autres transactions quand le deuxième parcours de
    table commence. Cela signifie que des violations de contraintes pourraient
    être rapportées dans les autres requêtes avant que l'index ne soit disponible,
    voire même dans des cas où la construction de l'index va échouer. De plus,
    si un échec survient dans le deuxième parcours, l'index
    <span class="quote">« <span class="quote">invalide</span> »</span> continue à forcer la contrainte d'unicité.
   </p><p>
    Les constructions en parallèle d'index avec expression et d'index partiels
    sont supportées. Les erreurs survenant pendant l'évaluation de ces expressions
    pourraient causer un comportement similaire à celui décrit ci-dessus pour
    les violations de contraintes d'unicité.
   </p><p>
    Les constructions d'index standards permettent d'autres constructions
    d'index en simultanée sur la même table mais seul une construction d'index
    en parallèle peut survenir sur une table à un même moment. Dans les deux
    cas, la modification du schéma de la table n'est pas autorisé pendant la
    construction de l'index. Une autre différence est qu'une commande
    <code class="command">CREATE INDEX</code> normale peut être réalisée à l'intérieur
    d'un bloc de transactions alors que <code class="command">CREATE INDEX
     CONCURRENTLY</code> ne le peut pas.
   </p><p>
    Les constructions en parallèle des index sur les tables partitionnées ne
    sont pas actuellement supportées. Néanmoins, vous pouvez construire
    l'index en parallèle sur chaque partition individuel, puis créer l'index
    partitionné sans CONCURRENTLY pour réduire le temps où les écritures
    seront bloquées sur la table partitionnée. Dans ce cas, construire l'index
    partitionné est une opération sur les méta-données uniquement.
   </p></div>

## Notes { id="id-1.9.3.69.7" }

<div class="pgContent"><p>
   <a class="xref" href="indexes.html" title="Chapitre 11. Index">Chapitre 11</a> présente des informations sur le moment où les
   index peuvent être utilisés, quand ils ne le sont pas et dans quelles situations
   particulières ils peuvent être utiles.
  </p><p>
   Actuellement, seules les méthodes d'indexation B-tree, GiST, GIN et BRIN
   supportent les index multi-colonnes. Qu'il puisse y avoir plusieurs
   colonnes clés est indépendant du fait que des colonnes
   <code class="literal">INCLUDE</code> puissent être ajoutées à l'index. Les index
   peuvent avoir jusqu'à 32 colonnes, ceci incluant les colonnes
   <code class="literal">INCLUDE</code>.(Cette limite peut être modifiée à la
   compilation de <span class="productname">PostgreSQL</span>.) Seul B-tree
   supporte actuellement les index uniques.
  </p><p>
   Une <em class="firstterm">classe d'opérateurs</em> with optional parameters
   peut être spécifiée pour
   chaque colonne d'un index. La classe d'opérateurs identifie les opérateurs à
   utiliser par l'index pour cette colonne. Par exemple, un index B-tree sur des
   entiers codés sur quatre octets utilise la classe
   <code class="literal">int4_ops</code>, qui contient des
   fonctions de comparaison pour les entiers sur quatre octets. En pratique, la
   classe d'opérateurs par défaut pour le type de données de la colonne est
   généralement suffisant. Les classes d'opérateurs trouvent leur intérêt principal
   dans l'existence, pour certains types de données, de plusieurs
   ordonnancements significatifs.
  </p><p>
   Soit l'exemple d'un type de données
   <span class="quote">« <span class="quote">nombre complexe</span> »</span> qui doit être classé par sa valeur absolue
   ou par sa partie réelle. Cela peut être réalisé par la définition de deux
   classes d'opérateurs pour le type de données, puis par la sélection de la
   classe appropriée lors de la création d'un index.
  </p><p>
   De plus amples informations sur les classes d'opérateurs sont disponibles
   dans <a class="xref" href="indexes-opclass.html" title="11.10. Classes et familles d'opérateurs">Section 11.10</a> et dans <a class="xref" href="xindex.html" title="36.16. Interfacer des extensions d'index">Section 36.16</a>.
  </p><p>
   Quand <code class="literal">CREATE INDEX</code> est appelé sur une table
   partitionnée, le comportement par défaut est de vérifier que toutes les
   partitions ont un index correspondant. Chaque partition est tout d'abord
   vérifiée pour déterminer si un index équivalent existe déjà. Si c'est le
   cas, cet index sera attaché comme index la partition avec l'index en cours
   de création, qui deviendra son index parent. Si aucun index correspondant
   n'existe, un nouvel index sera créé et attaché automatiquement. Le nom du
   nouvel index dans chaque partition sera déterminé comme si aucun nom
   d'index n'avait été spécifié dans la commande. Si l'option
   <code class="literal">ONLY</code> est indiquée, aucune récursion n'est réalisée et
   l'index est marqué invalide. (<code class="command">ALTER INDEX ... ATTACH
    PARTITION</code> marque l'index comme valide une fois que toutes les
   partitions ont acquis l'index correspondant.) Néanmoins, notez que toute
   partition créée dans le futur en utilisant <code class="command">CREATE TABLE ... PARTITION
    OF</code> contiendra automatiquement l'index correspondant que cette option
   soit spécifiée ou non.
  </p><p>
   Pour les méthodes d'indexage qui supportent les parcours ordonnés (actuellement
   seulement pour les B-tree), les clauses optionnelles <code class="literal">ASC</code>,
   <code class="literal">DESC</code>, <code class="literal">NULLS FIRST</code> et/ou <code class="literal">NULLS
    LAST</code> peuvent être spécifiées pour modifier l'ordre de tri
   normal de l'index. Comme un index ordonné peut être parcouru en avant et en
   arrière, il n'est habituellement pas utile de créer un index
   <code class="literal">DESC</code> sur une colonne  --  ce tri est déjà disponible
   avec un index standard. L'intérêt de ces options se révèle avec les
   index multi-colonnes. Ils peuvent être créés pour correspondre à un tri
   particulier demandé par une requête, comme <code class="literal">SELECT ... ORDER BY x ASC,
    y DESC</code>. Les options <code class="literal">NULLS</code> sont utiles si vous
   avez besoin de supporter le comportement <span class="quote">« <span class="quote">nulls sort low</span> »</span>,
   plutôt que le <span class="quote">« <span class="quote">nulls sort high</span> »</span> par défaut, dans les requêtes
   qui dépendent des index pour éviter l'étape du tri.
  </p><p>
   Le système récupère régulièrement des statistiques sur toutes les colonnes
   d'une table. Les index nouvellement créés et sans expression peuvent
   immédiatement utiliser ces statistiques pour déterminer l'utilité d'un
   index. Pour les nouveaux index à expression, il est nécessaire d'exécuter
   <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a> ou d'attendre
   que le the <a class="link" href="routine-vacuuming.html#AUTOVACUUM" title="24.1.6. Le démon auto-vacuum">processus en tâche de fond
   autovacuum</a> analyse la table pour générer des statistiques pour ces
   index.
  </p><p>
   Tant que <code class="command">CREATE INDEX</code> s'exécute, le paramètre <a class="xref" href="runtime-config-client.html#GUC-SEARCH-PATH">search_path</a> est modifié temporairement en
   <code class="literal">pg_catalog,pg_temp</code>.
  </p><p>
   Pour la plupart des méthodes d'indexation, la vitesse de création d'un
   index est dépendante du paramètre <a class="xref" href="runtime-config-resource.html#GUC-MAINTENANCE-WORK-MEM">maintenance_work_mem</a>.
   Une plus grande valeur réduit le temps nécessaire à la création d'index,
   tant qu'elle ne dépasse pas la quantité de mémoire vraiment disponible, afin
   d'éviter que la machine ne doive paginer.
  </p><p>
   <span class="productname">PostgreSQL</span> peut construire des index en
   utilisant plusieurs CPU pour traiter plus rapidement les lignes de la
   table. Cette fonctionnalité est connue sous le nom de
   <em class="firstterm">construction d'index parallélisée</em>. Pour les méthodes
   d'indexage qui supportent la construction d'index en parallèle
   (actuellement pour les B-tree et les BRIN),
   <code class="varname">maintenance_work_mem</code> indique la quantité maximale de
   mémoire pouvant être utilisée pour chaque opération de construction
   d'index, quelque soit le nombre de processus workers démarrés.
   Habituellement, un modèle de coût détermine automatiquement le nombre de
   workers à exécuter.
  </p><p>
   Les constructions d'index parallélisées pourraient bénéficier d'une
   augmentation du <code class="varname">maintenance_work_mem</code>, là où une
   construction équivalente mais non parallélisée ne verrait que peu ou pas de
   bénéfices. Notez que <code class="varname">maintenance_work_mem</code> peut
   influencer le nombre de processus workers demandés car les workers
   parallélisés doivent avoir au moins <code class="literal">32 Mo</code> provenant du
   <code class="varname">maintenance_work_mem</code> global. Il doit aussi rester
   <code class="literal">32 Mo</code> pour le processus leader. Augmenter <a class="xref" href="runtime-config-resource.html#GUC-MAX-PARALLEL-MAINTENANCE-WORKERS">max_parallel_maintenance_workers</a> pourrait permettre
   l'utilisation d'un plus grand nombre de workers, ce qui réduirait le temps
   nécessaire pour la création de l'index, à condition que cette création ne
   soit pas déjà freiné par les disques. Bien sûr, il doit rester suffisamment
   de CPU qui auraient été autrement inutilisés.
  </p><p>
   Configurer une valeur pour <code class="literal">parallel_workers</code> via <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER TABLE</code></a> contrôle
   directement le nombre de processus
   workers parallélisés réclamé par un <code class="command">CREATE INDEX</code> sur la
   table. Ceci contourne complètement le modèle de coût, et empêche
   <code class="varname">maintenance_work_mem</code> d'affcter le nombre demandé de
   workers parallélisés. Configurer <code class="literal">parallel_workers</code> à 0
   via <code class="command">ALTER TABLE</code> désactivera les constructions d'index
   parallélisées sur la table dans tous les cas.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Vous pourriez vouloir réinitialiser <code class="literal">parallel_workers</code>
    après l'avoir configuré pour permettre une construction d'index. Ceci
    évite des changements inattendus dans les plans de requêtes, vu que
    <code class="literal">parallel_workers</code> affecte <span class="emphasis"><em>tous</em></span> les
    parcours parallélisés de table.
   </p></div><p>
   Bien que <code class="command">CREATE INDEX</code> avec l'option
   <code class="literal">CONCURRENTLY</code> accepte les constructions parallélisées
   sans restrictions particulières, seul le premier parcours de table est
   réellement exécuté en parallèle.
  </p><p>
   <a class="link" href="sql-dropindex.html" title="DROP INDEX"><code class="command">DROP INDEX</code></a> est
   utilisé pour supprimer un index.
  </p><p>
   Comme pour toute transaction longue, <code class="command">CREATE INDEX</code> sur
   une table peut affecter les lignes pouvant être supprimées par un
   <code class="command">VACUUM</code> concurrent sur toute autre table.
  </p><p>
   Les versions précédentes de <span class="productname">PostgreSQL</span> ont aussi
   une méthode d'index R-tree. Cette méthode a été supprimée car elle n'a pas
   d'avantages par rapport à la méthode GiST.
   Si <code class="literal">USING rtree</code> est indiqué, <code class="command">CREATE INDEX</code>
   l'interprétera comme <code class="literal">USING gist</code> pour simplifier la
   conversions des anciennes bases à GiST.
  </p><p>
   Chaque processus exécutant un <code class="command">CREATE INDEX</code> indiquera sa
   progression dans la vue
   <code class="structname">pg_stat_progress_create_index</code>. Voir <a class="xref" href="progress-reporting.html#CREATE-INDEX-PROGRESS-REPORTING" title="27.4.4. Rapporter la progression du CREATE INDEX">Section 27.4.4</a> pour les détails.
  </p></div>

## Exemples { id="id-1.9.3.69.8" }

<div class="pgContent"><p>
   Créer un index B-tree sur la colonne <code class="literal">titre</code> dans la
   table <code class="literal">films</code> :
   </p></div>

```sql
CREATE UNIQUE INDEX title_idx ON films (title);
   
```

<div class="pgContent"><p>
  </p><p>
   Pour créer un index B-tree unique sur la colonne <code class="literal">title</code>
   avec les colonnes incluses <code class="literal">director</code> et <code class="literal">rating</code>
   de la table <code class="literal">films</code> :
   </p></div>

```sql
CREATE UNIQUE INDEX title_idx ON films (title) INCLUDE (director, rating);
   
```

<div class="pgContent"><p>
  </p><p>
   To create a B-Tree index with deduplication disabled:
   </p></div>

```sql
CREATE INDEX title_idx ON films (title) WITH (deduplicate_items = off);
   
```

<div class="pgContent"><p>
  </p><p>
   Pour créer un index sur l'expression <code class="literal">lower(titre)</code>,
   permettant une recherche efficace quelque soit la casse :
   </p></div>

```sql
CREATE INDEX ON films ((lower(titre)));
   
```

<div class="pgContent"><p>
   (dans cet exemple, nous avons choisi d'omettre le nom de l'index, donc le
   système choisira un nom, typiquement <code class="literal">films_lower_idx</code>.)
  </p><p>
   Pour créer un index avec un collationnement spécifique :
   </p></div>

```sql
CREATE INDEX title_idx_german ON films (title COLLATE "de_DE");
   
```

<div class="pgContent"><p>
  </p><p>
   Pour créer un index avec un ordre de tri des valeurs NULL différent du
   standard :
   </p></div>

```sql
CREATE INDEX title_idx_nulls_low ON films (title NULLS FIRST);
   
```

<div class="pgContent"><p>
  </p><p>
   Pour créer un index avec un facteur de remplissage différent :
   </p></div>

```sql
CREATE UNIQUE INDEX idx_titre ON films (titre) WITH (fillfactor = 70);
   
```

<div class="pgContent"><p>
  </p><p>
   Pour créer un index <acronym class="acronym">GIN</acronym> avec les mises à jour rapides
   désactivées :
   </p></div>

```sql
CREATE INDEX gin_idx ON documents_table USING GIN (locations) WITH (fastupdate = off);
   
```

<div class="pgContent"><p>
  </p><p>
   Créer un index sur la colonne <code class="literal">code</code> de la table
   <code class="literal">films</code> et donner à l'index l'emplacement du tablespace
   <code class="literal">espaceindex</code> :
   </p></div>

```sql
CREATE INDEX code_idx ON films (code) TABLESPACE espaceindex;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour créer un index GiST sur un attribut point, de façon à ce que nous
   puissions utiliser rapidement les opérateurs box sur le résultat de la
   fonction de conversion :
   </p></div>

```sql
CREATE INDEX pointloc
    ON points USING gist (box(location,location));
SELECT * FROM points
    WHERE box(location,location) && '(0,0),(1,1)'::box;
   
```

<div class="pgContent"><p>
  </p><p>
   Pour créer un index sans verrouiller les écritures dans la table :
   </p></div>

```sql
CREATE INDEX CONCURRENTLY index_quentite_ventes ON table_ventes (quantité);
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.69.9" }

<div class="pgContent"><p>
   <code class="command">CREATE INDEX</code> est une extension du langage
   <span class="productname">PostgreSQL</span>. Les index n'existent pas dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.69.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterindex.html" title="ALTER INDEX"><span class="refentrytitle">ALTER INDEX</span></a>, <a class="xref" href="sql-dropindex.html" title="DROP INDEX"><span class="refentrytitle">DROP INDEX</span></a>, <a class="xref" href="sql-reindex.html" title="REINDEX"><span class="refentrytitle">REINDEX</span></a>, <a class="xref" href="progress-reporting.html#CREATE-INDEX-PROGRESS-REPORTING" title="27.4.4. Rapporter la progression du CREATE INDEX">Section 27.4.4</a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-creategroup.html" title="CREATE GROUP"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE GROUP</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-createindex.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createlanguage.html" title="CREATE LANGUAGE">CREATE LANGUAGE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-createindex.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_index.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
