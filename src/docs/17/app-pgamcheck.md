---
title: "pg_amcheck"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_amcheck</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-pgamcheck.html">18</a> / <strong>17</strong> / <a href="../16/app-pgamcheck.html">16</a> / <a href="../15/app-pgamcheck.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-ecpg.html" title="ecpg"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ecpg</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/app-pgamcheck.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgbasebackup.html" title="pg_basebackup">pg_basebackup <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-PGAMCHECK"></a><div class="titlepage"></div><a id="id-1.9.4.9.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_amcheck</span></span>

<div class="pgContent"><p>pg_amcheck — vérifie la corruption d'une ou plusieurs bases de données
  <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.9.4.1"><code class="command">pg_amcheck</code> [<em class="replaceable"><code>option</code></em>...] [<em class="replaceable"><code>nom_base</code></em>]</p></div></div>

## Description { id="id-1.9.4.9.5" }

<div class="pgContent"><p>
   <span class="application">pg_amcheck</span> exécute les fonctions de vérification
   de corruption fournies par <a class="xref" href="amcheck.html" title="F.1. amcheck -- outils pour vérifier la cohérence des tables et index">amcheck</a> sur une ou plusieurs
   bases de données, avec des options pour sélectionner schémas, tables et
   index à vérifier, et s'il faut réaliser les tests en parallèle et, si oui,
   le nombre de connexions parallélisées à établir et utiliser.
  </p><p>
   Seuls les relations de tables ordinaires et de tables TOAST, les vues
   matérialisées, les séquences et les index BTree sont actuellement acceptés.
   Les autres types de relation sont silencieusement ignorés.
  </p><p>
   Si <code class="literal">nom_base</code> est précisé, elle devra correspondre au nom
   d'une base à vérifier, et aucune autre option de sélection de base ne
   devra être présente. Sinon, toutes les bases correspondantes seront
   vérifiées. Si aucune de ces options n'est présente, la base de données par
   défaut sera vérifiée. Les options de sélection de bases incluent
   <code class="option">--all</code>, <code class="option">--database</code> et
   <code class="option">--exclude-database</code>. Elles incluent aussi
   <code class="option">--relation</code>, <code class="option">--exclude-relation</code>,
   <code class="option">--table</code>, <code class="option">--exclude-table</code>,
   <code class="option">--index</code> et <code class="option">--exclude-index</code>, mais
   seulement quand de telles options sont utilisées avec un motif en trois
   parties(par exemple, <code class="option">mabase*.monschema*.marelation*</code>).
   Enfin, elles incluent <code class="option">--schema</code> et
   <code class="option">--exclude-schema</code> quand ces options sont utilisées avec un
   motif en deux parties(par exemple, <code class="option">mabase*.monschema*</code>).
  </p><p>
   <em class="replaceable"><code>nom_base</code></em> peut aussi être remplacé par une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="32.1.1. Chaînes de connexion">chaîne de connexion</a>.
  </p></div>

## Options { id="id-1.9.4.9.6" }

<div class="pgContent"><p>
   Les lignes de commande suivante contrôlent ce qui doit être vérifié :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-a</code><br /></span><span class="term"><code class="option">--all</code></span></dt><dd><p>
       Vérifie toutes les bases de données, sauf celles exclues avec
       <code class="option">--exclude-database</code>.
      </p></dd><dt><span class="term"><code class="option">-d <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--database=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       Vérifie les bases de données correspondant au
       <a class="link" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs"><em class="replaceable"><code>motif</code></em></a>,
       indiqué en dehors de celles exclues par l'option
       <code class="option">--exclude-database</code>. Cette option peut être utilisée
       plus d'une fois.
      </p></dd><dt><span class="term"><code class="option">-D <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--exclude-database=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       Exclut les bases de données correspondant au
       <a class="link" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs"><em class="replaceable"><code>motif</code></em></a>
       indiqué. Cette option peut être utilisée plus d'une fois.
      </p></dd><dt><span class="term"><code class="option">-i <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--index=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       Vérifie les index correspondant au
       <a class="link" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs"><em class="replaceable"><code>motif</code></em></a>
       indiqué, sauf s'ils sont exclus d'une autre façon. Cette option peut
       être utilisée plus d'une fois.
      </p><p>
       Ceci est similaire à l'option <code class="option">--relation</code>, sauf qu'il
       s'applique seulement aux index, et non pas aux autres types de relation.
      </p></dd><dt><span class="term"><code class="option">-I <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--exclude-index=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       Exclut les index correspondant au
       <a class="link" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs"><em class="replaceable"><code>motif</code></em></a>
       indiqué. Cette option peut être utilisée plus d'une fois.
      </p><p>
       Ceci est similaire à l'option <code class="option">--exclude-relation</code>, sauf qu'il
       s'applique seulement aux index, et non pas aux autres types de relation.
      </p></dd><dt><span class="term"><code class="option">-r <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--relation=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       Vérifie les relations correspondant au
       <a class="link" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs"><em class="replaceable"><code>motif</code></em></a>
       indiqué, sauf si elles sont exclues autrement. Cette option peut être
       utilisée plus d'une fois.
      </p><p>
       Les motifs peuvent être sans qualification de schéma, par exemple
       <code class="literal">marelation*</code>, ou ils peuvent avoir une qualification
       comme <code class="literal">monschema*.marelation*</code> ou une qualification
       de base et de schéma, par exemple
       <code class="literal">mabase*.monschema*.marelation*</code>. Un motif avec une
       qualification de base ajoutera la correspondance de bases à la liste
       des bases de données à vérifier.
      </p></dd><dt><span class="term"><code class="option">-R <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--exclude-relation=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       Exclut les relations correspondant au
       <a class="link" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs"><em class="replaceable"><code>motif</code></em></a>
       indiqué. Cette option peut être utilisée plus d'une fois.
      </p><p>
       Comme avec <code class="option">--relation</code>, le
       <a class="link" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs"><em class="replaceable"><code>motif</code></em></a>
       peut être sans qualification, qualité du schéma, qualifié du schéma et
       de la base.
      </p></dd><dt><span class="term"><code class="option">-s <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--schema=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       Vérifie les tables et indexes des schémas correspondant au
       <a class="link" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs"><em class="replaceable"><code>motif</code></em></a>
       indiqué, sauf s'ils sont exclus autrement. Cette option peut être
       utilisée plus d'une fois.
      </p><p>
       Pour sélectionner seulement les tables dans les schémas correspondant à
       un motif particulier, considérez l'utilisation de quelque chose comme
       <code class="literal">--table=MOTIFSCHEMA.* --no-dependent-indexes</code>. Pour
       sélectionner seulement les index, considérez l'utilisation de quelque
       chose comme <code class="literal">--index=MOTIFSCHEMA.*</code>.
      </p><p>
       Un motif de schémas pourrait être qualifié du nom de base. Par exemple,
       vous pourriez écrire <code class="literal">--schema=mabase*.monschema*</code>
       pour sélectionner les schémas correspondant à
       <code class="literal">monschema*</code> dans les bases de données correspondant à
       <code class="literal">mabase*</code>.
      </p></dd><dt><span class="term"><code class="option">-S <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--exclude-schema=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       Exclut les tables et index dans les schémas correspondant au
       <a class="link" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs"><em class="replaceable"><code>motif</code></em></a>
       indiqué.  Cette option peut être utilisée plus d'une fois.
      </p><p>
       Comme avec <code class="option">--schema</code>, le motif peut être qualifié du
       nom de la base.
      </p></dd><dt><span class="term"><code class="option">-t <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--table=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       Vérifie les tables correspondant au
       <a class="link" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs"><em class="replaceable"><code>motif</code></em></a>
       indiqué, sauf si elles sont exclues autrement. Cette option peut être
       utilisée plus d'une fois.
      </p><p>
       Ceci est similaire à l'option <code class="option">--relation</code>, sauf qu'elle
       s'applique seulement aux tables, vues matérialisées et séquences, et non pas aux index.
      </p></dd><dt><span class="term"><code class="option">-T <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--exclude-table=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       Exclut les tables correspondant au
       <a class="link" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs"><em class="replaceable"><code>motif</code></em></a>
       indiqué. Cette option peut être utilisée plus d'une fois.
      </p><p>
       Ceci est similaire à l'option <code class="option">--exclude-relation</code>, sauf
       qu'elle s'applique seulement aux tables, vues matérialisées et séquences, et non pas aux index.
      </p></dd><dt><span class="term"><code class="option">--no-dependent-indexes</code></span></dt><dd><p>
       Par défaut, si une table est vérifiée, tout index btree de cette table
       est lui-aussi vérifié, même s'ils ne sont pas explicitement sélectionnés
       par une option telle que <code class="literal">--index</code> ou
       <code class="literal">--relation</code>. Cette option désactive ce comportement.
      </p></dd><dt><span class="term"><code class="option">--no-dependent-toast</code></span></dt><dd><p>
       Par défaut, si une table est vérifiée, sa table TOAST sera aussi
       vérifiée, même si elle n'est pas explicitement sélectionnée par une
       option telle que <code class="literal">--table</code> ou
       <code class="literal">--relation</code>. Cette option désactive ce comportement.
      </p></dd><dt><span class="term"><code class="option">--no-strict-names</code></span></dt><dd><p>
       Par défaut, si un argument de <code class="literal">--database</code>,
       <code class="literal">--table</code>, <code class="literal">--index</code>
       ou <code class="literal">--relation</code> ne correspond à aucun objet,
       ceci est traité comme une erreur fatale. Cette option diminue
       le niveau de l'erreur à un simple message d'avertissement.
      </p></dd></dl></div><p>
  </p><p>
   Les options en ligne de commande suivantes contrôlent la vérification des
   tables :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">--exclude-toast-pointers</code></span></dt><dd><p>
       Par défaut, quand un pointeur TOAST est rencontré sur une table, une
       recherche est réalisée pour s'assurer qu'elle référence toujours des
       entrés apparemment valides dans la table TOAST. Ces vérifications
       peuvent être assez lentes, et cette option peut être utilisée pour
       ne pas les faire.
      </p></dd><dt><span class="term"><code class="option">--on-error-stop</code></span></dt><dd><p>
       Après avoir affiché toutes les corruptions du premier bloc d'une table
       om une corruption a été trouvé, arrête le traitement de cette table et
       continue avec la prochaine table ou le prochain index.
      </p><p>
       Notez que cette vérification des index s'arrête toujours après le
       premier bloc corrompu. Cette option a seulement les tables pour cible.
      </p></dd><dt><span class="term"><code class="option">--skip=<em class="replaceable"><code>option</code></em></code></span></dt><dd><p>
       Si <code class="literal">all-frozen</code> est indiqué, les vérifications de
       corruption de table ignoreront les blocs des tables marqués
       comme gelés entièrement.
      </p><p>
       Si <code class="literal">all-visible</code> est indiqué, les vérifications de
       corruption de table ignoreront les blocs des tables marqués comme
       visibles entièrement.
      </p><p>
       Par défaut, aucun bloc n'est ignoré. Ceci peut être indiqué avec
       <code class="literal">none</code> mais comme il s'agit de la valeur par défaut, il
       n'est pas nécessaire de le mentionner.
      </p></dd><dt><span class="term"><code class="option">--startblock=<em class="replaceable"><code>bloc</code></em></code></span></dt><dd><p>
       Commence la vérification au numéro de bloc mentionné. Une erreur
       surviendra si la table en cours de vérification a moins de blocs que
       ce numéro. Cette option ne s'applique pas aux index et est probablement
       uniquement utile lors de la vérification d'une seule table. Voir
       <code class="literal">--endblock</code> pour d'autres mises en garde.
      </p></dd><dt><span class="term"><code class="option">--endblock=<em class="replaceable"><code>bloc</code></em></code></span></dt><dd><p>
       Termine la vérification au numéro de bloc mentionné. Une erreur
       surviendra si la table en cours de vérification a moins de blocs que
       ce numéro. Cette option ne s'applique pas aux index et est probablement
       uniquement utile lors de la vérification d'une seule table. Si une table
       normale et une table TOAST sont vérifiées, cette option s'appliquera aux
       deux mais des blocs supérieurs du TOAST pourraient être accédés pour
       valider les pointeurs des valeurs TOAST, sauf si cela est désactivé avec
       l'option <code class="option">--exclude-toast-pointers</code>.
      </p></dd></dl></div><p>
  </p><p>
   Les options en ligne de commande suivantes contrôlent la vérification des
   index B-tree :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">--checkunique</code></span></dt><dd><p>
       Pour chaque index vérifié avec une contrainte d'unicité, vérifie
       que pas plus d'une entrée parmi les entrées dupliquées n'est visible
       dans un index utilisant l'option <code class="option">checkunique</code> de
       <a class="xref" href="amcheck.html" title="F.1. amcheck -- outils pour vérifier la cohérence des tables et index">amcheck</a>.
      </p></dd><dt><span class="term"><code class="option">--heapallindexed</code></span></dt><dd><p>
       Pour chaque index vérifié, vérifie la présence de toutes les lignes de
       la table comme enregistrements dans l'index en utilisant l'option
       <code class="option">heapallindexed</code> d'<a class="xref" href="amcheck.html" title="F.1. amcheck -- outils pour vérifier la cohérence des tables et index">amcheck</a>.
      </p></dd><dt><span class="term"><code class="option">--parent-check</code></span></dt><dd><p>
       Pour chaque index btree vérifié, utilisez la fonction
       <code class="function">bt_index_parent_check</code> d' <a class="xref" href="amcheck.html" title="F.1. amcheck -- outils pour vérifier la cohérence des tables et index">amcheck</a>,
       qui réalise des vérifications supplémentaires des relations parent/enfant
       lors de la vérification de l'index.
      </p><p>
       Le comportement par défaut est d'utiliser la fonction
       <code class="function">bt_index_check</code>
       d'<span class="application">amcheck</span>, mais notez que l'utilisation de
       l'option <code class="option">--rootdescend</code> sélectionne implicitement
       <code class="function">bt_index_parent_check</code>.
      </p></dd><dt><span class="term"><code class="option">--rootdescend</code></span></dt><dd><p>
       Pour chaque index vérifié, retrouve les lignes au niveau feuille en
       réalisant une nouvelle recherche du bloc racine pour chaque ligne en
       utilisant l'option <code class="option">rootdescend</code> d'<a class="xref" href="amcheck.html" title="F.1. amcheck -- outils pour vérifier la cohérence des tables et index">amcheck</a>.
      </p><p>
       Utiliser cette option implicitement sélectionne aussi l'option
       <code class="option">--parent-check</code>.
      </p><p>
       Cette forme de vérification a été écrit à l'origine pour aider au
       développement des fonctionnalités de l'index btree. Elle sera
       d'utilisation limitée, voire inutile, pour aider à la détection de
       corruptions survenant réellement. Elle pourrait aussi faire que la
       vérification de corruption prenne beaucoup plus de temps et consomme
       beaucoup plus de ressources sur le serveur.
      </p></dd></dl></div><p>
  </p><div class="warning"><h3 class="title">Avertissement</h3><p>
    Les vérifications supplémentaires réalisées avec les index B-tree quand
    l'option <code class="option">--parent-check</code> ou l'option
    <code class="option">--rootdescend</code> sont spécifiées nécessitent des verrous
    relativement fort sur les relations. Ce sont les seules vérifications qui
    bloquent les modifications concurrentes de données par les commandes
    <code class="command">INSERT</code>, <code class="command">UPDATE</code> et
    <code class="command">DELETE</code>.
   </p></div><p>
   Les options en ligne de commande suivantes contrôlent la connexion au
   serveur :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-h <em class="replaceable"><code>nom_hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>nom_hôte</code></em></code></span></dt><dd><p>
       Indique le nom d'hôte de la machine qui héberge le serveur de bases de
       données. Si la valeur commence par une barre oblique (/), elle est
       utilisée comme répertoire pour la socket de domaine Unix.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Indique le port TCP ou l'extension du fichier local de la socket de
       domaine Unix sur lequel le serveur attend les connexions.
      </p></dd><dt><span class="term"><code class="option">-U</code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nom_rôle</code></em></code></span></dt><dd><p>
       Nom d'utilisateur pour la connexion.
      </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne demande jamais un mot de passe. Si le serveur en réclame un pour
       l'authentification et qu'un mot de passe n'est pas disponible d'une
       autre façon (par exemple avec le fichier <code class="filename">.pgpass</code>),
       la tentative de connexion échouera. Cette option peut être utile pour
       les scripts où aucun utilisateur n'est présent pour saisir un mot de
       passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">pg_amcheck</span> à demander un mot de passe
       avant la connexion à une base de données.
      </p><p>
       Cette option n'est jamais obligatoire car
       <span class="application">pg_amcheck</span> demandera automatiquement un mot
       de passe si le serveur exige une authentification par mot de passe.
       Néanmoins, <span class="application">pg_amcheck</span> perdra une tentative
       de connexion pour trouver que le serveur veut un mot de passe. Dans
       certains cas, il est préférable d'ajouter l'option <code class="option">-W</code>
       pour éviter la tentative de connexion.
      </p></dd><dt><span class="term"><code class="option">--maintenance-db=<em class="replaceable"><code>nom_base</code></em></code></span></dt><dd><p>
       Indique le nom de la base ou une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="32.1.1. Chaînes de connexion">chaîne de connexion</a> à utiliser pour
       récupérer la liste des bases à vérifier. Si ni <code class="option">--all</code>
       ni d'autres options incluant un motif de nom de bases de données n'est
       utilisé, cette connexion n'est pas nécessaire et cette option ne fera
       rien. Sinon, tous les paramètres de la chaîne de connexion autre que
       le nom de le base, qui sont inclus dans la valeur pour cette option,
       seront aussi utilisés pour se connecter aux bases de données à
       vérifier. Si cette option est omise, la valeur par défaut est
       <code class="literal">postgres</code> ou, en cas d'échec,
       <code class="literal">template1</code>.
      </p></dd></dl></div><p>
  </p><p>
   D'autres options sont aussi disponibles :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-e</code><br /></span><span class="term"><code class="option">--echo</code></span></dt><dd><p>
       Afficher sur la sortie standard toutes les requêtes SQL envoyées au
       serveur.
      </p></dd><dt><span class="term"><code class="option">-j <em class="replaceable"><code>nombre</code></em></code><br /></span><span class="term"><code class="option">--jobs=<em class="replaceable"><code>nombre</code></em></code></span></dt><dd><p>
       Utilise <em class="replaceable"><code>nombre</code></em> connexions concurrentes au
       serveur ou une par objet à vérifier, suivant ce qui fera le moins de
       connexions.
      </p><p>
       Par défaut, utilise une seule connexion.
      </p></dd><dt><span class="term"><code class="option">-P</code><br /></span><span class="term"><code class="option">--progress</code></span></dt><dd><p>
       Affiche des informations de progression. Ces dernières inclient le
       nombre de relations pour lesquelles la vérification est terminée, et
       la taille totale de ces relations. Elles incluent aussi le nombre
       total de relations qui devront être vérifiées et la taille estimée de
       ces relations.
      </p></dd><dt><span class="term"><code class="option">-v</code><br /></span><span class="term"><code class="option">--verbose</code></span></dt><dd><p>
       Affiche plus de messages. En particulier, cela affichera un message pour
       chaque relation en cours de vérification, et cela accroitera le niveau
       de détails utilisé pour les erreurs du serveur.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">pg_amcheck</span>, puis quitte.
      </p></dd><dt><span class="term"><code class="option">--install-missing</code><br /></span><span class="term"><code class="option">--install-missing=<em class="replaceable"><code>schema</code></em></code></span></dt><dd><p>
       Installe toute extension manquante requise pour vérifier les bases de
       données. S'ils ne sont pas encore installés, les objets de chaque
       extension seront installés dans le schéma <em class="replaceable"><code>schema</code></em>. S'il n'est pas spécifié, ils
       iront dans le schéma <code class="literal">pg_catalog</code>.
      </p><p>
       Actuellement, la seule extension requise est <a class="xref" href="amcheck.html" title="F.1. amcheck -- outils pour vérifier la cohérence des tables et index">amcheck</a>.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">pg_amcheck</span>, puis quitte.
      </p></dd></dl></div><p>
  </p></div>

## Environment { id="id-1.9.4.9.7" }

<div class="pgContent"><p>
   <code class="command">pg_amcheck</code>, comme la plupart des outils de la
   distribution <span class="productname">PostgreSQL</span>, utilise aussi les
   variables d'environnement acceptées par <span class="application">libpq</span>
   (voir <a class="xref" href="libpq-envars.html" title="32.15. Variables d'environnement">Section 32.15</a>).
  </p><p>
   La variable d'environnement <code class="envar">PG_COLOR</code> indique s'il faut
   utiliser, ou pas, les couleurs dans les messages de diagnostics. Les
   valeurs possibles sont <code class="literal">always</code>, <code class="literal">auto</code>
   et <code class="literal">never</code>.
  </p></div>

## Notes { id="id-1.9.4.9.8" }

<div class="pgContent"><p>
   <span class="application">pg_amcheck</span> est conçu pour fonctionner avec
   <span class="productname">PostgreSQL</span> 14.0 et ultérieur.
  </p></div>

## Voir aussi { id="id-1.9.4.9.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="amcheck.html" title="F.1. amcheck -- outils pour vérifier la cohérence des tables et index">amcheck</a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-ecpg.html" title="ecpg"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ecpg</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/app-pgamcheck.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgbasebackup.html" title="pg_basebackup">pg_basebackup <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/app-pgamcheck.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/pg_amcheck.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
