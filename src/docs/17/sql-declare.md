---
title: "DECLARE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DECLARE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-declare.html">18</a> / <strong>17</strong> / <a href="../16/sql-declare.html">16</a> / <a href="../15/sql-declare.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-deallocate.html" title="DEALLOCATE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> DEALLOCATE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-declare.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-delete.html" title="DELETE">DELETE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-DECLARE"></a><div class="titlepage"></div><a id="id-1.9.3.99.1" class="indexterm"></a><a id="id-1.9.3.99.2" class="indexterm"></a><a id="id-1.9.3.99.3" class="indexterm"></a></div>

## <span class="refentrytitle">DECLARE</span>

<div class="pgContent"><p>DECLARE — Définir un curseur</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DECLARE <em class="replaceable"><code>nom</code></em> [ BINARY ] [ ASENSITIVE | INSENSITIVE ] [ [ NO ] SCROLL ]
    CURSOR [ { WITH | WITHOUT } HOLD ] FOR <em class="replaceable"><code>requête</code></em>
  </pre></div>

## Description { id="id-1.9.3.99.7" }

<div class="pgContent"><p>
   <code class="command">DECLARE</code> permet à un utilisateur de créer des curseurs.
   Ils peuvent être utilisés pour récupérer un petit nombre de lignes à la
   fois à partir d'une requête plus importante.
   Après la création du curseur, les lignes sont récupérées en utilisant
   <a class="link" href="sql-fetch.html" title="FETCH"><code class="command">FETCH</code></a>.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Cette page décrit l'utilisation des curseurs au niveau de la commande SQL.
    Si vous voulez utiliser des curseurs dans une fonction
    <span class="application">PL/pgSQL</span>, les règles sont différentes  -- 
    voir <a class="xref" href="plpgsql-cursors.html" title="41.7. Curseurs">Section 41.7</a>.
   </p></div></div>

## Paramètres { id="id-1.9.3.99.8" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du curseur à créer.
      Il doit être différent de tout autre nom de curseur actif dans la session.
     </p></dd><dt><span class="term"><code class="literal">BINARY</code></span></dt><dd><p>
      Le curseur retourne les données au format binaire.
     </p></dd><dt><span class="term"><code class="literal">ASENSITIVE</code><br /></span><span class="term"><code class="literal">INSENSITIVE</code></span></dt><dd><p>
      La sensibilité du curseur détermine si les changements de données sous
      le curseur, réalisés pendant la même transaction, une fois que le
      curseur a été déclaré, sont visibles dans le curseur.
      <code class="literal">INSENSITIVE</code> signifie qu'elles ne sont pas visibles,
      <code class="literal">ASENSITIVE</code> signifie que le comportement est
      dépendant de l'implémentation. Un troisième comportement,
      <code class="literal">SENSITIVE</code>, signifiant que les changements sont
      visibles dans le curseur, n'est pas disponible avec
      <span class="productname">PostgreSQL</span>. Dans
      <span class="productname">PostgreSQL</span>, tous les curseurs sont
      insensibles ; donc ces mots clés n'ont pas d'effet et sont
      seulement acceptés pour la compatibilité avec le standard SQL.
     </p><p>
      Indiquer <code class="literal">INSENSITIVE</code> avec <code class="literal">FOR
      UPDATE</code> ou <code class="literal">FOR SHARE</code> renvoie une erreur.
     </p></dd><dt><span class="term"><code class="literal">SCROLL</code><br /></span><span class="term"><code class="literal">NO SCROLL</code></span></dt><dd><p>
      <code class="literal">SCROLL</code> indique une utilisation possible du curseur
      pour récupérer des lignes de façon non séquentielle (c'est-à-dire en remontant
      la liste). En fonction de la complexité du plan d'exécution de la requête,
      <code class="literal">SCROLL</code> peut induire des pertes de
      performance sur le temps d'exécution de la requête.
      <code class="literal">NO SCROLL</code> indique que le curseur ne peut pas être utilisé pour
      récupérer des lignes de façon non séquentielle. La valeur par
      défaut autorise la non-séquentialité du curseur dans certains cas ; ce n'est pas la
      même chose que de spécifier <code class="literal">SCROLL</code>.
      Voir <a class="xref" href="sql-declare.html#SQL-DECLARE-NOTES" title="Notes">Notes</a> pour les
      détails.
     </p></dd><dt><span class="term"><code class="literal">WITH HOLD</code><br /></span><span class="term"><code class="literal">WITHOUT HOLD</code></span></dt><dd><p>
      <code class="literal">WITH HOLD</code> (NDT : persistant) indique une utilisation possible
      du curseur après la validation de la transaction qui l'a créé.
      <code class="literal">WITHOUT HOLD</code> (NDT : volatil) interdit l'utilisation du curseur
      en dehors de la transaction qui l'a créé.
      <code class="literal">WITHOUT HOLD</code> est la valeur par défaut.
     </p></dd><dt><span class="term"><em class="replaceable"><code>requête</code></em></span></dt><dd><p>
      Une commande <a class="link" href="sql-select.html" title="SELECT"><code class="command">SELECT</code></a>
      ou <a class="link" href="sql-values.html" title="VALUES"><code class="command">VALUES</code></a> qui
      fournira les lignes à renvoyer par le curseur.
     </p></dd></dl></div><p>
   Les mots clés <code class="literal">ASENSITIVE</code>, <code class="literal">BINARY</code>,
   <code class="literal">INSENSITIVE</code> et <code class="literal">SCROLL</code> peuvent
   apparaître dans n'importe quel ordre.
  </p></div>

## Notes { id="SQL-DECLARE-NOTES" }

<div class="pgContent"><p>
   Les curseurs normaux renvoient les données au format texte, le même que
   produirait un <code class="command">SELECT</code>. L'option <code class="literal">BINARY</code>
   spécifie que le curseur doit renvoyer les données au format binaire. Ceci
   réduit les efforts de conversion pour le serveur et le client, au coût d'un
   effort particulier de développement pour la gestion des formats de données
   binaires dépendants des plateformes. Comme exemple, si une requête
   renvoie une valeur de un dans une colonne de type integer, vous obtiendrez
   une chaîne <code class="literal">1</code> avec un curseur par défaut. Avec un curseur
   binaire, vous obtiendrez un champ sur quatre octet contenant la
   représentation interne de la valeur (dans l'ordre big-endian).
  </p><p>
   Les curseurs binaires doivent être utilisés en faisant très attention.
   Beaucoup d'applications, incluant <span class="application">psql</span>, ne sont
   pas préparées à gérer des curseurs binaires et s'attendent à ce que les
   données reviennent dans le format texte.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Quand l'application cliente utilise le protocole des <span class="quote">« <span class="quote">requêtes
     étendues</span> »</span> pour exécuter la commande <code class="command">FETCH</code>, le
    message Bind du protocole spécifie si les données sont à récupérer au
    format texte ou binaire. Ce choix surcharge la façon dont le curseur est
    défini. Le concept de curseur binaire est donc obsolète lors de l'utilisation
    du protocole des requêtes étendues  --  tout curseur peut être traité soit
    en texte soit en binaire.
   </p></div><p>
   Si la clause <code class="literal">WITH HOLD</code> n'est pas précisée, le curseur créé par
   cette commande ne peut être utilisé qu'à l'intérieur d'une transaction.
   Ainsi, <code class="command">DECLARE</code> sans <code class="literal">WITH HOLD</code> est inutile à
   l'extérieur d'un bloc de transaction : le curseur survivrait seulement
   jusqu'à la fin de l'instruction. <span class="productname">PostgreSQL</span>
   rapporte donc une erreur si cette commande
   est utilisée en dehors d'un bloc de transactions.
   On utilise <a class="link" href="sql-begin.html" title="BEGIN"><code class="command">BEGIN</code></a>
   et <a class="link" href="sql-commit.html" title="COMMIT"><code class="command">COMMIT</code></a>
   (ou <a class="link" href="sql-rollback.html" title="ROLLBACK"><code class="command">ROLLBACK</code></a>) pour
   définir un bloc de transaction.
  </p><p>
   Si la clause <code class="literal">WITH HOLD</code> est précisée, et que la
   transaction qui a créé le curseur est validée, ce dernier reste
   accessible par les transactions ultérieures de la session.
   Au contraire, si la transaction initiale est annulée, le curseur est supprimé.
   Un curseur créé avec la clause <code class="literal">WITH HOLD</code> est fermé
   soit par un appel explicite à la commande <code class="command">CLOSE</code>, soit
   par la fin de la session.
   Dans l'implantation actuelle, les lignes représentées par un
   curseur persistant (<code class="literal">WITH HOLD</code>) sont copiées dans un fichier
   temporaire ou en mémoire afin de garantir leur disponibilité pour les transactions
   suivantes.
  </p><p>
   <code class="literal">WITH HOLD</code> n'est pas utilisable quand la requête contient
   déjà <code class="literal">FOR UPDATE</code> ou <code class="literal">FOR SHARE</code>.
  </p><p>
   L'option <code class="literal">SCROLL</code> est nécessaire à la définition de
   curseurs utilisés en récupération remontante (retour dans la
   liste des résultats, backward fetch), comme précisé par le
   standard SQL. Néanmoins, pour des raisons de compatibilité
   avec les versions antérieures, <span class="productname">PostgreSQL</span>
   autorise les récupérations remontantes sans que l'option
   <code class="literal">SCROLL</code> ne soit précisé, sous réserve que le plan
   d'exécution du curseur soit suffisamment simple pour être géré
   sans surcharge. Toutefois, il est fortement conseillé aux développeurs
   d'application ne pas utiliser les récupérations remontantes avec
   des curseurs qui n'ont pas été créés avec l'option <code class="literal">SCROLL</code>.
   Si <code class="literal">NO SCROLL</code> est spécifié, les récupérations remontantes
   sont toujours dévalidées.
  </p><p>
   Les parcours inverses sont aussi interdits lorsque la requête inclut les
   clauses <code class="literal">FOR UPDATE</code> et <code class="literal">FOR SHARE</code> ;
   donc <code class="literal">SCROLL</code> peut ne pas être indiqué dans ce cas.
  </p><div class="caution"><h3 class="title">Attention</h3><p>
    Les curseurs scrollables
    pourraient donner des résultats inattendues s'ils font appel à des
    fonctions volatiles (voir <a class="xref" href="xfunc-volatility.html" title="36.7. Catégories de volatilité des fonctions">Section 36.7</a>). Quand
    une ligne précédemment récupérée est de nouveau récupérée, la fonction
    pourrait être ré-exécutée, amenant peut-être des résultats différentes
    de la première exécution. Il est préférable d'indiquer
    <code class="literal">NO SCROLL</code> pour une requête impliquant des fonctions
    volatiles. Si ce n'est pas pratique, un contournement est de déclarer le curseur
    <code class="literal">SCROLL WITH HOLD</code> et de valider la transaction avant de lire
    toute ligne de ce curseur. Cela forcera la sortie entière du cuseur à
    être matérialisée dans un stockage temporaire, pour que les fonctions
    volatiles soient exécutées exactement une fois pour chaque ligne.
   </p></div><p>
   Si la requête du curseur inclut les clauses <code class="literal">FOR UPDATE</code>
   ou <code class="literal">FOR SHARE</code>, alors les lignes renvoyées sont verrouillées
   au moment où elles sont récupérées, de la même façon qu'une commande
   <a class="link" href="sql-select.html" title="SELECT"><code class="command">SELECT</code></a> standard avec ces
   options. De plus, les lignes renvoyées seront les versions les plus à jour.
  </p><div class="caution"><h3 class="title">Attention</h3><p>
    Il est généralement recommandé d'utiliser <code class="literal">FOR UPDATE</code> si
    le curseur doit être utilisé avec  <code class="command">UPDATE ... WHERE CURRENT
     OF</code> ou <code class="command">DELETE ... WHERE CURRENT OF</code>. Utiliser
    <code class="literal">FOR UPDATE</code> empêche les autres sessions de modifier les
    lignes entre le moment où elles sont récupérées et celui où elles sont
    modifiées. Sans <code class="literal">FOR UPDATE</code>, une commande <code class="literal">WHERE
     CURRENT OF</code> suivante n'aura pas d'effet si la ligne a été modifiée
    depuis la création du curseur.
   </p><p>
    Une autre raison d'utiliser <code class="literal">FOR UPDATE</code> est que, sans ce
    dernier, un appel suivant à <code class="literal">WHERE CURRENT OF</code> pourrait
    échouer si la requête curseur ne répond pas aux règles du standard SQL
    d'être <span class="quote">« <span class="quote">mise à jour simplement</span> »</span> (en particulier, le curseur
    doit référencer une seule table et ne pas utiliser de regroupement ou
    de tri comme <code class="literal">ORDER BY</code>). Les curseurs qui ne peuvent pas
    être mis à jour pourraient fonctionner, ou pas, suivant les détails du plan
    choisi ; dans le pire des cas, une application pourrait fonctionner
    lors des tests puis échouer en production. Si <code class="literal">FOR
     UPDATE</code> est indiqué, le curseur est garanti être modifiable.
   </p><p>
    La principale raison de ne pas utiliser <code class="literal">FOR UPDATE</code> avec
    <code class="literal">WHERE CURRENT OF</code> est si vous avez besoin que le curseur
    soit déplaçable ou qu'il soit isolé des mises à jour suivantes
    (c'est-à-dire qu'il continue à afficher les anciennes données). Si c'est
    un prérequis, faites très attention aux problèmes expliqués ci-dessus.
   </p></div><p>
   Le standard SQL ne mentionne les curseurs que pour le
   <acronym class="acronym">SQL</acronym> embarqué. <span class="productname">PostgreSQL</span>
   n'implante pas l'instruction
   <code class="command">OPEN</code> pour les curseurs ; un curseur est considéré
   ouvert à sa déclaration. Néanmoins, <span class="application">ECPG</span>, le
   préprocesseur de SQL embarqué pour <span class="productname">PostgreSQL</span>,
   supporte les conventions du standard SQL relatives aux curseurs, dont celles
   utilisant les instructions <code class="command">DECLARE</code> et
   <code class="command">OPEN</code>.
  </p><p>
   La structure de données du serveur sous un curseur ouvert est appelé un
   <em class="firstterm">portail</em>. Les noms de portail sont exposés dans le
   protocole client : un client peut récupérer les lignes directement
   d'un portail ouvert s'il connaît le nom du portail. Lors de la création
   d'un curseur avec l'instruction <code class="command">DECLARE</code>, le nom du
   portail est le même que le nom du curseur.
  </p><p>
   Vous pouvez voir tous les curseurs disponibles en exécutant une requête sur
   la vue système <a class="link" href="view-pg-cursors.html" title="52.6. pg_cursors"><code class="structname">pg_cursors</code></a>.
  </p></div>

## Exemples { id="id-1.9.3.99.10" }

<div class="pgContent"><p>
   Déclarer un curseur :
   </p></div>

```sql
DECLARE liahona CURSOR FOR SELECT * FROM films;
   
```

<div class="pgContent"><p>
   Voir <a class="xref" href="sql-fetch.html" title="FETCH"><span class="refentrytitle">FETCH</span></a> pour plus
   d'exemples sur l'utilisation des curseurs.
  </p></div>

## Compatibilité { id="id-1.9.3.99.11" }

<div class="pgContent"><p>
   Le standard SQL n'autorise les curseurs que dans le
   <acronym class="acronym">SQL</acronym> embarqué et dans les modules.
   <span class="productname">PostgreSQL</span> permet une utilisation
   interactive des curseurs.
  </p><p>
   Le standard SQL autorise les curseurs à mettre à jour les données d'une
   table. Tous les curseurs <span class="productname">PostgreSQL</span> sont en lecture seule.
  </p><p>

   D'après le standard SQL, les modifications faites à des curseurs
   insensibles par les instructions <code class="literal">UPDATE ... WHERE CURRENT
   OF</code> et <code class="literal">DELETE
   ... WHERE CURRENT OF</code> sont visibles dans ce même curseur.
   <span class="productname">PostgreSQL</span> traite ces instructions comme toutes
   les autres instructions de changement de données, dans le sens où elles ne
   sont pas visibles dans les curseurs insensibles.
  </p><p>
   Les curseurs binaires sont une extension de
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.99.12" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-close.html" title="CLOSE"><span class="refentrytitle">CLOSE</span></a>, <a class="xref" href="sql-fetch.html" title="FETCH"><span class="refentrytitle">FETCH</span></a>, <a class="xref" href="sql-move.html" title="MOVE"><span class="refentrytitle">MOVE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-deallocate.html" title="DEALLOCATE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> DEALLOCATE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-declare.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-delete.html" title="DELETE">DELETE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-declare.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/declare.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
