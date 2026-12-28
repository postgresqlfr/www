---
title: "pg_dump"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_dump</span></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/app-pgdump.html">17</a> / <a href="../16/app-pgdump.html">16</a> / <a href="../15/app-pgdump.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-pgconfig.html" title="pg_config"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_config</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-pgdump.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pg-dumpall.html" title="pg_dumpall">pg_dumpall <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-PGDUMP"></a><div class="titlepage"></div><a id="id-1.9.4.14.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_dump</span></span>

<div class="pgContent"><p>pg_dump — 
   exporter une base de données <span class="productname">PostgreSQL</span> sous forme
   de script SQL ou dans d'autres formats
  </p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.14.4.1"><code class="command">pg_dump</code> [<em class="replaceable"><code>option_connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...] [<em class="replaceable"><code>nom_base</code></em>]</p></div></div>

## Description { id="PG-DUMP-DESCRIPTION" }

<div class="pgContent"><p>
   <span class="application">pg_dump</span> est un outil d'export d'une base de
   données <span class="productname">PostgreSQL</span>. Les exports réalisés
   sont cohérents, même lors d'accès concurrents à la base de données.
   <span class="application">pg_dump</span> ne bloque pas l'accès des autres
   utilisateurs (ni en lecture ni en écriture).
   Notez toutefois que, sauf dans des cas simples,
   <span class="application">pg_dump</span> n'est généralement pas le choix le plus adapté
   pour effectuer des sauvegardes régulières de bases de données en production.
   Consultez <a class="xref" href="backup.html" title="Chapitre 25. Sauvegardes et restaurations">Chapitre 25</a> pour plus d'informations à ce sujet.
  </p><p>
   <span class="application">pg_dump</span> n'exporte qu'une seule base de
   données. Pour exporter une instance complète, ou pour exporter les
   objets globaux communs à toutes les bases de données d'une même instance
   (tels que les rôles et les tablespaces), utilisez <a class="xref" href="app-pg-dumpall.html" title="pg_dumpall"><span class="refentrytitle"><span class="application">pg_dumpall</span></span></a>.
  </p><p>
   Les extractions peuvent être réalisées sous la forme de scripts ou de
   fichiers d'archive. Les scripts sont au format texte et contiennent les
   commandes SQL nécessaires à la reconstruction de la base de données dans
   l'état où elle se trouvait au moment de l'export. La restauration s'effectue
   en exécutant ces scripts avec <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle"><span class="application">psql</span></span></a>. Ces scripts
   permettent de reconstruire la base de données sur d'autres machines et
   d'autres architectures, et même, moyennant quelques modifications, sur
   d'autres systèmes de gestion de bases de données SQL.
  </p><p>
   La reconstruction de la base de données à partir d'autres formats de
   fichiers d'archive s'effectue avec <a class="xref" href="app-pgrestore.html" title="pg_restore"><span class="refentrytitle"><span class="application">pg_restore</span></span></a>.
   <span class="application">pg_restore</span> permet, à partir de ces formats, de
   sélectionner les éléments à restaurer, voire de les réorganiser avant la
   restauration. Les fichiers d'archive sont conçus pour être portables entre
   différentes architectures.
  </p><p>
   Utilisé avec l'un des formats de fichier d'archive et combiné avec
   <span class="application">pg_restore</span>, <span class="application">pg_dump</span>
   fournit un mécanisme d'archivage et de transfert flexible.
   <span class="application">pg_dump</span> peut être utilisé pour exporter une
   base de données dans son intégralité ;
   <span class="application">pg_restore</span> peut alors servir à examiner
   l'archive et/ou à sélectionner les parties de la base de données à restaurer.
   Les formats de sortie les plus flexibles sont le format
   <span class="quote">« <span class="quote">custom</span> »</span> (<code class="option">-Fc</code>) et le format
   <span class="quote">« <span class="quote">directory</span> »</span> (<code class="option">-Fd</code>). Ils permettent de
   sélectionner et de réorganiser tous les éléments archivés, prennent en charge
   la restauration en parallèle, et sont compressés par défaut.
   Le format <span class="quote">« <span class="quote">directory</span> »</span> est aussi le seul format à permettre les
   exports parallélisés.
  </p><p>
   Lors de l'exécution de <span class="application">pg_dump</span>, il est utile de
   surveiller les messages d'avertissement (affichés sur la sortie erreur
   standard), en particulier en ce qui concerne les limitations indiquées
   ci-dessous.
  </p><div class="warning"><h3 class="title">Avertissement</h3><p>
    Restaurer une sauvegarde fait que la destination exécute du code arbitraire.
    Les sauvegardes et restaurations partielles ne limitent pas cela. S'il n'est
    pas possible de faire confiance aux superutilisateurs de la source, les
    requêtes SQL de restauration doivent être inspectées avant d'être exécutées.
    Les sauvegardes binaires peuvent être inspectées en utilisant l'option
    <code class="option">--file</code> de <span class="application">pg_restore</span>. Notez que
    le client exécutant la sauvegarde et la restauration n'a pas besoin de
    faire confiance aux superutilisateurs source et destination.
   </p></div></div>

## Options { id="PG-DUMP-OPTIONS" }

<div class="pgContent"><p>
   Les options en ligne de commande suivantes contrôlent le contenu et le
   format de la sortie.

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_base</code></em></span></dt><dd><p>
       Le nom de la base de données à exporter. Si ce paramètre n'est pas précisé,
       la variable d'environnement <code class="envar">PGDATABASE</code> est utilisée. Si
       celle-ci n'est pas définie, le nom d'utilisateur spécifié pour la
       connexion est utilisé.
      </p></dd><dt><span class="term"><code class="option">-a</code><br /></span><span class="term"><code class="option">--data-only</code></span></dt><dd><p>
       Seules les données sont exportées, et non le schéma (définitions des
       données) ni les statistiques. Les données des tables, les Large Objects,
       et les valeurs des séquences sont exportés.
      </p><p>
       Cette option est similaire à <code class="option">--section=data</code> mais, pour
       des raisons historiques, elle n'est pas identique.
      </p></dd><dt><span class="term"><code class="option">-b</code><br /></span><span class="term"><code class="option">--large-objects</code><br /></span><span class="term"><code class="option">--blobs</code> (obsolète)</span></dt><dd><p>
       Inclut les « Large Objects » dans l'export. C'est le comportement par
       défaut, sauf si une des options suivantes est ajoutée :
       <code class="option">--schema</code>, <code class="option">--table</code>,
       <code class="option">--schema-only</code>, <code class="option">--statistics-only</code> ou
       <code class="option">--no-data</code>. L'option <code class="option">-b</code> n'est de
       ce fait utile que pour ajouter des Large Objects aux sauvegardes pour
       lesquelles un schéma particulier ou une table particulière a été
       demandée. Notez que les Large Objects sont considérés comme des données
       et, de ce fait, seront inclus si <code class="option">--data-only</code> est
       utilisé, mais pas quand <code class="option">--schema-only</code> ou
       <code class="option">--statistics-only</code> l'est.
      </p></dd><dt><span class="term"><code class="option">-B</code><br /></span><span class="term"><code class="option">--no-large-objects</code><br /></span><span class="term"><code class="option">--no-blobs</code> (obsolète)</span></dt><dd><p>
       Exclut les « Large Objects » de l'export.
      </p><p>
       Lorsque les options <code class="option">-b</code> et <code class="option">-B</code> sont
       toutes deux spécifiées, le comportement est d'inclure les « Large Objects »
       lors de l'export des données. Voir la documentation de <code class="option">-b</code>
       pour plus de détails.
      </p></dd><dt><span class="term"><code class="option">-c</code><br /></span><span class="term"><code class="option">--clean</code></span></dt><dd><p>
       Les commandes de suppression (<code class="command">DROP</code>) des objets de la
       base sont écrites avant les commandes de création.
       Cette option est utile quand la restauration doit écraser une base existante.
       Si certains objets n'existent pas dans la base de destination, des messages
       d'erreur, à ignorer, seront renvoyés lors de la restauration sauf si
       l'option <code class="option">--if-exists</code> est aussi précisée.
      </p><p>
       Cette option n'a d'intérêt que pour le format texte. Pour les formats
       archive, l'option est précisée à l'appel de
       <code class="command">pg_restore</code>.
      </p></dd><dt><span class="term"><code class="option">-C</code><br /></span><span class="term"><code class="option">--create</code></span></dt><dd><p>
       La sortie commence par une commande de création de la base de données,
       suivie d'une connexion à cette base nouvellement créée. Avec un tel script,
       peu importe la base à laquelle on est connecté avant l'exécution du script.
       Si <code class="option">--clean</code> est également spécifiée, le script supprime
       puis recrée la base de données cible avant de s'y reconnecter.
      </p><p>
       Avec <code class="option">--create</code>, la sortie inclut aussi le commentaire
       associé à la base de données, s'il existe, et toute variable de
       configuration spécifique à cette base de données, configurée via les
       commandes <code class="command">ALTER DATABASE ... SET ...</code> et
       <code class="command">ALTER ROLE ... IN DATABASE ... SET ...</code> la mentionnant.
       Les droits d'accès à la base elle-même sont aussi exportés,
       sauf si <code class="option">--no-acl</code> est spécifié.
      </p><p>
       Cette option n'a d'intérêt que pour le format texte. Pour les formats
       archive, l'option est précisée à l'appel de
       <code class="command">pg_restore</code>.
      </p></dd><dt><span class="term"><code class="option">-e <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--extension=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
        Exporte uniquement les extensions correspondantes au
        <em class="replaceable"><code>motif</code></em> spécifié.
        Sans cette option, toutes les extensions non système de la base de
        données cible seront exportées. Plusieurs extensions peuvent être
        sélectionnées en répétant le paramètre <code class="option">-e</code>.
        Le <em class="replaceable"><code>motif</code></em> est interprété
        selon les mêmes règles que les commandes <code class="literal">\d</code>
        de <span class="application">psql</span> (voir <a class="xref" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs">Motifs</a>),
        ce qui permet ainsi de sélectionner plusieurs extensions à l'aide de
        jokers. Dans ce cas, prenez soin d'encadrer le motif de guillemets
        simples si nécessaire, pour empêcher le shell de les interpréter.
       </p><p>
        Toute table de configuration enregistrée via
        <code class="function">pg_extension_config_dump</code> est incluse dans l'export
        si son extension est spécifiée dans <code class="option">--extension</code>.
       </p><div class="note"><h3 class="title">Note</h3><p>
         Quand <code class="option">-e</code> est spécifié, <span class="application">pg_dump</span>
         ne tente pas d'exporter les autres objets dont l'extension pourrait
         dépendre. Il n'est donc pas garanti qu'un export limité à une extension
         spécifique puisse être restauré avec succès dans une base de données vide.
        </p></div></dd><dt><span class="term"><code class="option">-E <em class="replaceable"><code>codage</code></em></code><br /></span><span class="term"><code class="option">--encoding=<em class="replaceable"><code>codage</code></em></code></span></dt><dd><p>
       L'export est créé dans l'encodage indiqué. Par défaut, l'export
       utilise celui de la base de données. Le même résultat peut
       être obtenu en définissant la variable d'environnement
       <code class="envar">PGCLIENTENCODING</code> avec l'encodage souhaité.
       Les encodages supportés sont décrits dans <a class="xref" href="multibyte.html#MULTIBYTE-CHARSET-SUPPORTED" title="23.3.1. Jeux de caractères supportés">Section 23.3.1</a>.
      </p></dd><dt><span class="term"><code class="option">-f <em class="replaceable"><code>fichier</code></em></code><br /></span><span class="term"><code class="option">--file=<em class="replaceable"><code>fichier</code></em></code></span></dt><dd><p>
       La sortie est redirigée vers le fichier spécifié. Ce paramètre peut être
       omis pour les formats de sortie basés sur des fichiers, auquel cas la
       sortie standard sera utilisée. Par contre, il doit être précisé pour le
       format 'directory' (répertoire), où il désigne le répertoire cible plutôt
       qu'un fichier. Dans ce cas, le répertoire est créé par
       <code class="command">pg_dump</code> et ne doit pas exister au préalable.
      </p></dd><dt><span class="term"><code class="option">-F <em class="replaceable"><code>format</code></em></code><br /></span><span class="term"><code class="option">--format=<em class="replaceable"><code>format</code></em></code></span></dt><dd><p>
       Sélectionne le format de la sortie.
       <em class="replaceable"><code>format</code></em> peut être l'un des éléments suivants :

       </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">p</code></span></dt><dd><p>
           Fichier de scripts <acronym class="acronym">SQL</acronym> en texte simple (défaut).
          </p></dd><dt><span class="term"><code class="literal">c</code></span></dt><dd><p>
           Archive personnalisée utilisable par
           <span class="application">pg_restore</span>. Avec le format de sortie
           répertoire, c'est le format le plus souple, car il permet la
           sélection manuelle et la réorganisation des objets archivés au
           moment de la restauration. Ce format est aussi compressé par
           défaut.
          </p></dd><dt><span class="term"><code class="literal">d</code><br /></span><span class="term"><code class="literal">directory</code></span></dt><dd><p>
           Archive au format répertoire utilisable par
           <span class="application">pg_restore</span>. Cela créera un répertoire
           avec un fichier pour chaque table et Large Object exporté, ainsi qu'un
           fichier appelé Table of Contents (table des matières) décrivant les
           objets exportés dans un format machine que
           <span class="application">pg_restore</span> peut lire. Une archive au
           format répertoire peut être manipulée avec des outils Unix
           standard ; par exemple, les fichiers d'une archive non-compressée
           peuvent être compressés avec les outils
           <span class="application">gzip</span>,
           <span class="application">lz4</span> ou
           <span class="application">zstd</span>.
           Ce format est compressé par défaut en utilisant <code class="literal">gzip</code>
           et supporte aussi les exports parallélisés.
          </p></dd><dt><span class="term"><code class="literal">t</code></span></dt><dd><p>
           Archive <code class="command">tar</code> utilisable par
           <span class="application">pg_restore</span>. Le format tar est compatible
           avec le format répertoire ; l'extraction d'une archive au format
           tar produit une archive au format répertoire valide. Toutefois, le
           format tar ne supporte pas la compression. Par ailleurs, lors de
           l'utilisation du format tar, l'ordre de restauration des données
           des tables ne peut pas être changé au moment de la restauration.
          </p></dd></dl></div><p>
      </p></dd><dt><span class="term"><code class="option">-j <em class="replaceable"><code>njobs</code></em></code><br /></span><span class="term"><code class="option">--jobs=<em class="replaceable"><code>njobs</code></em></code></span></dt><dd><p>
       Exécute l'export en parallèle en traitant <em class="replaceable"><code>njobs</code></em> tables simultanément. Cette option
       peut réduire le temps nécessaire à l'export, mais elle augmente également
       la charge sur le serveur de base de données. Cette option n'est utilisable
       qu'avec le format de sortie répertoire, car c'est le seul format permettant
       à plusieurs processus d'écrire leurs données en parallèle.
      </p><p>
       <span class="application">pg_dump</span> ouvrira <em class="replaceable"><code>njobs</code></em> + 1 connexions à la base de
       données. Assurez-vous donc que la valeur de <a class="xref" href="runtime-config-connection.html#GUC-MAX-CONNECTIONS">max_connections</a> est configurée suffisamment haut pour
       permettre autant de connexions.
      </p><p>
       Réclamer des verrous exclusifs sur les objets de la base pendant un
       export en parallèle peut provoquer l'échec de l'export.
       Cela s'explique par le fait que le processus principal de
       <span class="application">pg_dump</span> réclame des verrous partagés
       (<a class="link" href="explicit-locking.html#LOCKING-TABLES" title="13.3.1. Verrous de niveau table">ACCESS SHARE</a>) sur les
       objets que les processus fils vont traiter plus tard, afin de s'assurer
       que personne ne les supprime pendant l'export. Si un autre client demande
       ensuite un verrou exclusif sur une table, ce verrou ne pourra pas être accordé
       immédiatement et sera mis en attente jusqu'à ce que le verrou partagé du
       processus principal soit libéré. Par conséquent, tout autre accès à la
       table ne sera pas non plus accepté et sera mis en attente, derrière la
       demande de verrou exclusif. Cela inclut le processus fils essayant
       d'exporter la table. Sans autre précaution, cela résulterait donc en un
       classique « deadlock ». Pour détecter ce conflit, le processus fils de
       <span class="application">pg_dump</span> demande à son tour un verrou partagé,
       en utilisant l'option <code class="literal">NOWAIT</code>. Si ce verrou ne peut pas
       être obtenu, cela signifie qu'un autre client a probablement demandé un
       verrou exclusif entre-temps, et il n'est alors plus possible de poursuivre
       l'export. Dans ce cas, <span class="application">pg_dump</span> n'a pas d'autre
       choix que d'interrompre l'export.
      </p><p>
       Pour effectuer un export en parallèle, le serveur de base de données doit
       supporter les instantanés (« snapshots ») synchronisées.
       Cette fonctionnalité a été introduite avec
       <span class="productname">PostgreSQL</span> version 9.2 pour les serveurs
       primaires et version 10 pour les serveurs secondaires. Grâce à cette
       fonctionnalité, les clients peuvent s'assurer qu'ils accèdent au même
       jeu de données, même s'ils utilisent des connexions différentes.
       <code class="command">pg_dump -j</code> utilise plusieurs connexions
       à la base de données ; une pour le processus principal, et une autre
       pour chaque processus fils.
       Sans la fonctionnalité d'instantanés synchronisées, rien ne garantit que
       les différents processus voient les mêmes données via leurs connexions
       respectives, ce qui pourrait conduire à un export incohérent.
      </p></dd><dt><span class="term"><code class="option">-n <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--schema=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       Exporte uniquement les schémas correspondants au <em class="replaceable"><code>motif</code></em> spécifié ; cela inclut à la fois
       le schéma lui-même et tous les objets qu'il contient. Quand cette option
       n'est pas indiquée, tous les schémas non système de la base cible sont
       exportés. Plusieurs schémas peuvent être indiqués en répétant
       l'option <code class="option">-n</code>.
       Le <em class="replaceable"><code>motif</code></em> est interprété
       selon les mêmes règles que les commandes <code class="literal">\d</code>
       de <span class="application">psql</span> (voir <a class="xref" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs">Motifs</a>),
       ce qui permet ainsi de sélectionner plusieurs schémas à l'aide de
       jokers. Dans ce cas, prenez soin d'encadrer le motif de guillemets
       simples si nécessaire, pour empêcher le shell de les interpréter.
       Voir <a class="xref" href="app-pgdump.html#PG-DUMP-EXAMPLES" title="Exemples">Exemples</a> ci-dessous.
      </p><div class="note"><h3 class="title">Note</h3><p>
        Quand <code class="option">-n</code> est spécifié, <span class="application">pg_dump</span>
        ne tente pas d'exporter les autres objets dont le schéma pourrait
        dépendre. Il n'est donc pas garanti qu'un export limité à un schéma
        spécifique puisse être restauré avec succès dans une base de données vide.
       </p></div><div class="note"><h3 class="title">Note</h3><p>
        Les objets qui ne font pas partie du schéma comme les Large Objects ne
        sont pas exportés quand <code class="option">-n</code> est spécifié. Ils
        peuvent être rajoutés avec l'option <code class="option">--large-objects</code>.
       </p></div></dd><dt><span class="term"><code class="option">-N <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--exclude-schema=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       N'exporte aucun schéma correspondant au <em class="replaceable"><code>motif</code></em> spécifié. Le motif est interprété selon
       les même règles que <code class="option">-n</code>. <code class="option">-N</code> peut aussi
       être répété pour exclure des schémas correspondants à différents motifs.
      </p><p>
       Lorsque les options <code class="option">-n</code> et <code class="option">-N</code> sont toutes
       deux spécifiées, seuls les schémas correspondants à au moins une option
       <code class="option">-n</code> mais à aucune option <code class="option">-N</code> sont exportés.
       Si <code class="option">-N</code> est utilisé sans <code class="option">-n</code>,
       alors les schémas correspondants à <code class="option">-N</code> sont simplement
       exclus de l'export normal.
      </p></dd><dt><span class="term"><code class="option">-O</code><br /></span><span class="term"><code class="option">--no-owner</code></span></dt><dd><p>
       N'émet pas les commandes destinées à définir les propriétaires des objets
       conformément à ceux de la base de données d'origine.
       Par défaut, <span class="application">pg_dump</span> génère des instructions
       <code class="command">ALTER OWNER</code> ou <code class="command">SET SESSION
        AUTHORIZATION</code> pour rétablir la propriété des objets créés.
       Ces instructions échoueront lors de l'exécution du script, sauf si
       celui-ci est lancé par un superutilisateur ou par l'utilisateur
       propriétaire de tous les objets. L'option
       <code class="option">-O</code> est utilisée pour créer un script qui puisse être
       restauré par n'importe quel utilisateur. En revanche, c'est cet
       utilisateur qui devient propriétaire de tous les objets.
      </p><p>
       Cette option n'a d'intérêt que pour le format texte. Pour les formats
       archive, l'option est précisée à l'appel de
       <code class="command">pg_restore</code>.
      </p></dd><dt><span class="term"><code class="option">-R</code><br /></span><span class="term"><code class="option">--no-reconnect</code></span></dt><dd><p>
       Cette option est obsolète mais toujours acceptée pour des raisons de
       compatibilité ascendante.
      </p></dd><dt><span class="term"><code class="option">-s</code><br /></span><span class="term"><code class="option">--schema-only</code></span></dt><dd><p>
       Exporte uniquement les définitions des objets (le schéma), sans les
       données ni les statistiques.
      </p><p>
       Cette option ne peut pas être utilisée avec <code class="option">--data-only</code>
       ni avec <code class="option">--statistics-only</code>. Elle est similaire à
       <code class="option">--section=pre-data --section=post-data</code>, mais pour des
       raisons historiques, elle n'est pas strictement identique.
      </p><p>
       (Ne pas la confondre avec l'option <code class="option">--schema</code> qui
       utilise le mot <span class="quote">« <span class="quote">schema</span> »</span> dans un contexte différent.)
      </p><p>
       Pour exclure les données de certaines tables seulement, voir
       <code class="option">--exclude-table-data</code>.
      </p></dd><dt><span class="term"><code class="option">-S <em class="replaceable"><code>nom_utilisateur</code></em></code><br /></span><span class="term"><code class="option">--superuser=<em class="replaceable"><code>nom_utilisateur</code></em></code></span></dt><dd><p>
       Spécifie le nom de l'utilisateur superutilisateur à utiliser lors de la
       désactivation des triggers. Cela n'a d'intérêt que si l'option
       <code class="option">--disable-triggers</code> est précisée. (En règle générale,
       il est préférable de ne pas utiliser cette option et de lancer le
       script généré en tant que superutilisateur.)
      </p></dd><dt><span class="term"><code class="option">-t <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--table=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       Exporte uniquement les tables dont le nom correspond au <em class="replaceable"><code>motif</code></em>. Plusieurs tables sont sélectionnables
       en utilisant plusieurs fois l'option <code class="option">-t</code>.
       Le <em class="replaceable"><code>motif</code></em> est interprété
       selon les mêmes règles que les commandes <code class="literal">\d</code>
       de <span class="application">psql</span> (voir <a class="xref" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs">Motifs</a>),
       ce qui permet ainsi de sélectionner plusieurs tables à l'aide de
       jokers. Dans ce cas, prenez soin d'encadrer le motif de guillemets
       simples si nécessaire, pour empêcher le shell de les interpréter.
       Voir <a class="xref" href="app-pgdump.html#PG-DUMP-EXAMPLES" title="Exemples">Exemples</a> ci-dessous.
      </p><p>
       En plus des tables, cette option permet également d'exporter
       la définition des vues, vues matérialisées, tables externes et
       séquences correspondantes au motif. Elle n'exporte pas le contenu des
       vues ou des vues matérialisées, et le contenu des tables externes n'est
       exporté que si le serveur distant correspondant est spécifié avec
       l'option <code class="option">--include-foreign-data</code>.
      </p><p>
       Les options <code class="option">-n</code> et <code class="option">-N</code> n'ont aucun
       effet quand l'option <code class="option">-t</code> est utilisée car les tables
       sélectionnées par <code class="option">-t</code> sont exportées quelle que soit
       la valeur des options relatives aux schémas. Les objets qui ne sont pas
       des tables ne sont pas exportés.
      </p><div class="note"><h3 class="title">Note</h3><p>
        Quand <code class="option">-t</code> est spécifié, <span class="application">pg_dump</span>
        ne tente pas d'exporter les autres objets dont la table pourrait
        dépendre. Il n'est donc pas garanti qu'un export limité à une table
        spécifique puisse être restauré avec succès dans une base de données vide.
       </p></div></dd><dt><span class="term"><code class="option">-T <em class="replaceable"><code>motif</code></em></code><br /></span><span class="term"><code class="option">--exclude-table=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       N'exporte aucune table correspondante au <em class="replaceable"><code>motif</code></em> spécifié. Le motif est interprété
       selon les mêmes règles que pour l'option <code class="option">-t</code>.
       L'option <code class="option">-T</code> peut être répétée pour exclure plusieurs
       tables correspondantes à différents motifs.
      </p><p>
       Lorsque les options <code class="option">-t</code> et <code class="option">-T</code> sont toutes
       deux spécifiées, seuls les tables correspondantes à au moins une option
       <code class="option">-t</code> mais à aucune option <code class="option">-T</code> sont exportées.
       Si <code class="option">-T</code> est utilisé sans <code class="option">-t</code>,
       alors les tables correspondantes à <code class="option">-N</code> sont simplement
       exclues de l'export normal.
      </p></dd><dt><span class="term"><code class="option">-v</code><br /></span><span class="term"><code class="option">--verbose</code></span></dt><dd><p>
       Mode verbeux. <span class="application">pg_dump</span> inclut des
       commentaires détaillés sur les objets et les heures de début et de fin
       dans le fichier d'export. Des messages de progression sont
       également affichés sur la sortie d'erreur standard.
       Répéter l'option entraîne l'apparition de messages de débogage
       supplémentaires sur la sortie d'erreur standard.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">pg_dump</span> puis quitte.
      </p></dd><dt><span class="term"><code class="option">-x</code><br /></span><span class="term"><code class="option">--no-privileges</code><br /></span><span class="term"><code class="option">--no-acl</code></span></dt><dd><p>
       Les droits d'accès (commandes grant/revoke) ne sont pas exportés.
      </p></dd><dt><span class="term"><code class="option">-Z <em class="replaceable"><code>niveau</code></em></code><br /></span><span class="term"><code class="option">-Z <em class="replaceable"><code>method</code></em></code>[:<em class="replaceable"><code>detail</code></em>]<br /></span><span class="term"><code class="option">--compress=<em class="replaceable"><code>level</code></em></code><br /></span><span class="term"><code class="option">--compress=<em class="replaceable"><code>method</code></em></code>[:<em class="replaceable"><code>detail</code></em>]</span></dt><dd><p>
       Spécifie la méthode de compression et/ou le niveau de compression à
       utiliser. La méthode de compression peut être <code class="literal">gzip</code>,
       <code class="literal">lz4</code>, <code class="literal">zstd</code>,
       ou <code class="literal">none</code> pour désactiver la compression.
       Des détails pour la compression peuvent être précisés. Si c'est un
       entier, cela correspond au niveau de compression. Autrement, il s'agit
       d'une liste d'éléments séparés par des virgules pouvant prendre la forme
       <code class="literal">clé</code> ou <code class="literal">clé=valeur</code>.
       Actuellement, les mots clés supportés sont <code class="literal">level</code> et
       <code class="literal">long</code>.
      </p><p>
       Si aucun niveau de compression n'est spécifié, le niveau de compression
       par défaut sera utilisé. Si seul un niveau est spécifié sans mentionner
       d'algorithme, la compression <code class="literal">gzip</code> sera utilisée si le
       niveau est supérieur à <code class="literal">0</code>, et aucune compression ne
       sera utilisée si le niveau est <code class="literal">0</code>.
      </p><p>
       Pour les formats <span class="quote">« <span class="quote">custom</span> »</span> et <span class="quote">« <span class="quote">directory</span> »</span>, ce
       paramètre spécifie la compression des segments de données de table
       individuellement, et par défaut la compression se fait à l'aide de
       <code class="literal">gzip</code> à un niveau modéré. Pour le format texte simple,
       la définition d'un niveau de compression non nul entraîne la
       compression de l'ensemble du fichier de sortie, comme s'il était passé
       par <span class="application">gzip</span>,
       <span class="application">lz4</span>, ou <span class="application">zstd</span> ;
       mais par défaut, il n'y a pas de compression.
       Avec la compression zstd, le mode <code class="literal">long</code> peut améliorer
       le taux de compression, au prix d'une utilisation accrue de la mémoire.
      </p><p>
       Le format d'archive tar ne supporte pas la compression.
      </p></dd><dt><span class="term"><code class="option">--binary-upgrade</code></span></dt><dd><p>
       Cette option est destinée à être utilisée par les utilitaires de mise à
       jour en ligne. Son utilisation dans d'autres buts n'est ni recommandée ni
       supportée. Le comportement de cette option peut changer dans les
       futures versions sans avertissement.
      </p></dd><dt><span class="term"><code class="option">--column-inserts</code><br /></span><span class="term"><code class="option">--attribute-inserts</code></span></dt><dd><p>
       Extrait les données en tant que commandes <code class="command">INSERT</code>
       avec des noms de colonnes explicites (<code class="literal">INSERT INTO
        <em class="replaceable"><code>table</code></em> (<em class="replaceable"><code>colonne</code></em>,
        ...) VALUES ...</code>). Ceci rendra la restauration très
       lente ; c'est surtout utile pour créer des exports qui
       puissent être chargés dans des bases de données autres que
       <span class="productname">PostgreSQL</span>. Toute erreur lors du
       rechargement causera la perte uniquement des lignes faisant partie du
       <code class="command">INSERT</code> problématique, et pas du contenu complet de
       la table.
      </p></dd><dt><span class="term"><code class="option">--disable-dollar-quoting</code></span></dt><dd><p>
       Cette option désactive l'utilisation du caractère dollar comme
       délimiteur de corps de fonctions, et force leur délimitation en tant
       que chaîne SQL standard.
      </p></dd><dt><span class="term"><code class="option">--disable-triggers</code></span></dt><dd><p>
       Cette option ne s'applique que dans le cas d'un export incluant les
       données mais pas la structure.
       Ceci demande à <span class="application">pg_dump</span> d'inclure des
       commandes pour désactiver temporairement les triggers sur les tables
       cibles pendant que les données sont rechargées. Utilisez cette option si,
       sur vos tables, vous avez des contraintes d'intégrité ou des triggers que
       vous ne voulez pas invoquer pendant le rechargement.
      </p><p>
       À l'heure actuelle, les commandes émises par
       <code class="option">--disable-triggers</code> doivent être exécutées en tant que
       superutilisateur. Par conséquent, vous devez aussi spécifier un nom de
       superutilisateur avec <code class="option">-S</code>, ou préférablement faire
       attention à lancer le script généré en tant que superutilisateur.
      </p><p>
       Cette option n'a d'intérêt que pour le format texte. Pour les formats
       archive, l'option est précisée à l'appel de
       <code class="command">pg_restore</code>.
      </p></dd><dt><span class="term"><code class="option">--enable-row-security</code></span></dt><dd><p>
       Cette option est seulement utile lors de l'export du contenu
       d'une table disposant du mode de sécurité niveau ligne. Par défaut,
       <span class="application">pg_dump</span> configurera <a class="xref" href="runtime-config-client.html#GUC-ROW-SECURITY">row_security</a> à off pour s'assurer que toutes les
       données de la table soient exportées. Si l'utilisateur n'a pas les
       droits suffisant pour contourner la sécurité niveau ligne, alors une
       erreur est renvoyée. Ce paramètre force
       <span class="application">pg_dump</span> à configurer <a class="xref" href="runtime-config-client.html#GUC-ROW-SECURITY">row_security</a> à on, permettant à l'utilisateur d'exporter
       uniquement les parties de la table auxquelles il a accès.
      </p><p>
       Notez que si vous utilisez actuellement cette option, vous souhaiterez
       probablement que l'export soit effectué au format
       <code class="command">INSERT</code> car l'instruction <code class="command">COPY FROM</code>
       utilisée lors de la restauration ne prend pas en charge la sécurité niveau ligne.
      </p></dd><dt><span class="term"><code class="option">--exclude-extension=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
        N'exporte pas les extensions correspondantes au <em class="replaceable"><code>motif</code></em> spécifié. Le motif est interprété
        selon les mêmes règles que pour l'option <code class="option">-e</code>.
        <code class="option">--exclude-extension</code> peut être utilisé plus d'une fois
        pour exclure des extensions dont le nom correspond à des motifs différents.
       </p><p>
        Lorsque les options <code class="option">-e</code> et <code class="option">--exclude-extension</code>
        sont toutes deux spécifiées, seules les extensions correspondantes à
        au moins une option <code class="option">-e</code> mais à aucune option
        <code class="option">--exclude-extension</code> sont exportées. Si
        <code class="option">--exclude-extension</code> est utilisé sans
        <code class="option">-e</code>, les extensions correspondantes sont simplement
        exclues de l'export normal.
       </p></dd><dt><span class="term"><code class="option">--exclude-table-and-children=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       Cette option fonctionne de la même manière que l'option
       <code class="option">-T</code>/<code class="option">--exclude-table</code>, à l'exception
       qu'elle exclut également les partitions et les tables enfants des tables
       dont le nom correspond au <em class="replaceable"><code>motif</code></em>.
      </p></dd><dt><span class="term"><code class="option">--exclude-table-data=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       N'exporte pas les données des tables correspondantes au
       <em class="replaceable"><code>motif</code></em> spécifié. Le
       motif est interprété selon les même règles que pour l'option
       <code class="option">-t</code>. <code class="option">--exclude-table-data</code> peut être
       répété pour exclure les données de tables dont le nom correspond à
       des motifs différents. Cette option est utile quand vous avez besoin de
       la définition d'une table particulière mais pas de ses données.
      </p><p>
       Pour exclure les données de toutes les tables de la base, voir
       <code class="option">--schema-only</code> ou <code class="option">--statistics-only</code>.
      </p></dd><dt><span class="term"><code class="option">--exclude-table-data-and-children=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
      Cette option fonctionne de la même manière que l'option
      <code class="option">--exclude-table-data</code>, à la différence qu'elle exclut
      également les données des partitions et des tables enfants des tables
      dont le nom correspond au <em class="replaceable"><code>motif</code></em>.
      </p></dd><dt><span class="term"><code class="option">--extra-float-digits=<em class="replaceable"><code>nchiffres</code></em></code></span></dt><dd><p>
       Utilise la valeur spécifiée pour <code class="option">extra_float_digits</code>
       lors de l'export de valeurs en virgule flottante, au lieu de la précision
       maximale disponible. Cette option ne doit pas être utilisée pour des
       exports de routine effectués à des fins de sauvegarde.
      </p></dd><dt><span class="term"><code class="option">--filter=<em class="replaceable"><code>filename</code></em></code></span></dt><dd><p>
       Spécifie un fichier à partir duquel lire les motifs des objets
       à inclure ou à exclure de l'export. Les motifs sont interprétés
       selon les mêmes règles que pour les options correspondantes :
       <code class="option">-t</code>/<code class="option">--table</code>,
       <code class="option">--table-and-children</code>,
       <code class="option">-T</code>/<code class="option">--exclude-table</code> et
       <code class="option">--exclude-table-and-children</code> pour les tables,
       <code class="option">-n</code>/<code class="option">--schema</code> et
       <code class="option">-N</code>/<code class="option">--exclude-schema</code> pour les
       schémas, <code class="option">--include-foreign-data</code> pour les données des
       serveurs distants, <code class="option">--exclude-table-data</code> et
       <code class="option">--exclude-table-data-and-children</code> pour les données
       des tables, et <code class="option">-e</code>/<code class="option">--extension</code> ainsi que
       <code class="option">--exclude-extension</code> pour les extensions. Pour lire
       depuis <code class="literal">STDIN</code>, utilisez <code class="filename">-</code>
       comme nom de fichier. L'option <code class="option">--filter</code> peut être
       utilisée en complément des options ci-dessus pour inclure
       ou exclure des objets, et peut également être spécifiée plusieurs fois
       afin d'utiliser plusieurs fichiers de filtre.
      </p><p>
       Le fichier contient un motif d'objet par ligne, selon le format suivant :
</p><pre class="synopsis">
{ include | exclude } { extension | foreign_data | table | table_and_children | table_data | table_data_and_children | schema } <em class="replaceable"><code>PATTERN</code></em>
</pre><p>
      </p><p>
        Le premier mot clé indique si les objets correspondants au motif
        doivent être inclus ou exclus. Le second mot clé précise le
        type d'objet à filtrer à l'aide du motif :
       </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
          <code class="literal">extension</code> : extensions. Fonctionne
          comme les options <code class="option">-e</code>/<code class="option">--extension</code>
          et <code class="option">--exclude-extension</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">foreign_data</code> : données sur des serveurs
          distants. Fonctionne comme l'option
          <code class="option">--include-foreign-data</code>. Ce mot clé ne peut
          être utilisé qu'avec le mot clé <code class="literal">include</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">table</code> : tables. Fonctionne comme les
          options <code class="option">-t</code>/<code class="option">--table</code> et
          <code class="option">-T</code>/<code class="option">--exclude-table</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">table_and_children</code> : tables, incluant les
          partitions ou les tables enfants par héritage. Fonctionne
          comme les options <code class="option">--table-and-children</code> et
          <code class="option">--exclude-table-and-children</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">table_data</code>: données des tables
          correspondantes au <em class="replaceable"><code>pattern</code></em>.
          Fonctionne comme l'option <code class="option">--exclude-table-data</code>. Ce
          mot clé ne peut être utilisé qu'avec le mot clé
          <code class="literal">exclude</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">table_data_and_children</code> : données des tables
          correspondantes au <em class="replaceable"><code>pattern</code></em>,
          ainsi que les partitions ou les tables enfants par héritage de la
          table sélectionnée. Fonctionne comme l'option
          <code class="option">--exclude-table-data-and-children</code>. Ce mot clé ne peut
          être utilisé qu'avec le mot clé <code class="literal">exclude</code>.
         </p></li><li class="listitem"><p>
          <code class="literal">schema</code> : schémas. Fonctionne comme
          les options <code class="option">-n</code>/<code class="option">--schema</code> et
          <code class="option">-N</code>/<code class="option">--exclude-schema</code>.
         </p></li></ul></div><p>
      </p><p>
       Les lignes commençant par <code class="literal">#</code> sont considérées
       comme des commentaires et sont ignorées.
       Des commentaires peuvent aussi être placés à la suite d'une ligne
       contenant un motif d'objet. Les lignes vides sont elles-aussi ignorées.
       Voir <a class="xref" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs">Motifs</a> pour savoir comment réaliser
       l'échappement dans les motifs.
      </p><p>
       Les fichiers d'exemple sont listés ci-dessous dans la section <a class="xref" href="app-pgdump.html#PG-DUMP-EXAMPLES" title="Exemples">Exemples</a>.
      </p></dd><dt><span class="term"><code class="option">--if-exists</code></span></dt><dd><p>
       Utilise des commandes <code class="literal">DROP ... IF EXISTS</code> pour
       supprimer des objets dans le mode <code class="option">--clean</code>. Cela
       permet de supprimer les erreurs <span class="quote">« <span class="quote">does not exist</span> »</span> qui
       seraient renvoyées sinon. Cette option n'est pas valide sauf si
       <code class="option">--clean</code> est aussi indiquée.
      </p></dd><dt><span class="term"><code class="option">--include-foreign-data=<em class="replaceable"><code>foreignserver</code></em></code></span></dt><dd><p>
       Exporte les données de toute table externe dont le serveur distant
       correspond à <em class="replaceable"><code>foreignserver</code></em>.
       Plusieurs serveurs distants peuvent être sélectionnés en répétant
       l'option <code class="option">--include-foreign-data</code>. De plus,
       le paramètre <em class="replaceable"><code>foreignserver</code></em>
       est interprété comme un motif selon les mêmes règles que celles utilisées
       par les commandes <code class="literal">\d</code> de <span class="application">psql</span>
       (voir <a class="xref" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs">Motifs</a>), ce qui permet ainsi de
       sélectionner plusieurs serveurs distants en utilisant des caractères
       joker dans le motif. Lors de l'utilisation des jokers, prenez soin
       d'encadrer le motif de guillemets simples si nécessaire, pour empêcher le
       shell de les interpréter ; voir <a class="xref" href="app-pgdump.html#PG-DUMP-EXAMPLES" title="Exemples">Exemples</a>
       ci-dessous. Le seule exception est qu'un motif vide n'est pas autorisé.
      </p><div class="note"><h3 class="title">Note</h3><p>
        L'utilisation de jokers dans <code class="option">--include-foreign-data</code>
        pourrait donner accès à des serveurs distants inattendus. De plus,
        pour utiliser cette option en toute sécurité, assurez-vous que le serveur
        ciblé a un propriétaire de confiance.
       </p></div><div class="note"><h3 class="title">Note</h3><p>
        Quand <code class="option">--include-foreign-data</code> est précisé,
        <span class="application">pg_dump</span> ne vérifie pas que la table
        externe est accessible en écriture. De ce fait, il n'y a pas de
        garantie que l'export des données de la table distante pourra
        être restauré sans erreurs.
       </p></div></dd><dt><span class="term"><code class="option">--inserts</code></span></dt><dd><p>
       Extrait les données en tant que commandes <code class="command">INSERT</code>
       (plutôt que <code class="command">COPY</code>). Ceci rendra la restauration très
       lente ; c'est surtout utile pour créer des exports qui
       puissent être chargés dans des bases de données autres que
       <span class="productname">PostgreSQL</span>. Toute erreur lors du
       rechargement causera uniquement la perte des lignes faisant partie du
       <code class="command">INSERT</code> problématique, et pas du contenu complet de
       de la table. Notez que la restauration pourrait échouer
       si vous avez modifié l'ordre des colonnes. L'option
       <code class="option">--column-inserts</code> protège contre les changements
       d'ordre des colonnes au prix de lenteurs supplémentaires.
      </p></dd><dt><span class="term"><code class="option">--load-via-partition-root</code></span></dt><dd><p>
       Lors de l'export de données d'une partition, les instructions
       <code class="command">COPY</code> ou <code class="command">INSERT</code> cibleront la racine
       du partitionnement à laquelle elle appartient, plutôt que la
       partition elle-même. Cela entraîne une réévaluation de la partition
       appropriée pour chaque ligne au moment du chargement. Ceci peut être
       utile lors de la restauration sur un serveur où les lignes ne seraient pas
       forcément réparties dans les mêmes partitions que sur le serveur d'origine.
       Cela peut se produire, par exemple, si la colonne de partitionnement est
       de type text et que les deux systèmes ont des définitions différentes du
       collationnement utilisé pour trier cette colonne.
      </p></dd><dt><span class="term"><code class="option">--lock-wait-timeout=<em class="replaceable"><code>expiration</code></em></code></span></dt><dd><p>
       Ne pas attendre indéfiniment l'acquisition de verrous partagés sur
       les tables au démarrage de l'export. L'opération échoue s'il est
       impossible de verrouiller une table dans le délai spécifié par le
       paramètre <em class="replaceable"><code>expiration</code></em>.
       Le délai peut être exprimé dans l'un des formats acceptés par la commande
       <code class="command">SET statement_timeout</code>. Les formats autorisés dépendent
       de la version du serveur sur laquelle l'export est effectué, mais une
       valeur entière en millisecondes est acceptée par toutes les versions.
      </p></dd><dt><span class="term"><code class="option">--no-comments</code></span></dt><dd><p>
       Ne pas exporter les instructions <code class="command">COMMENT</code>.
      </p></dd><dt><span class="term"><code class="option">--no-data</code></span></dt><dd><p>
       Ne pas exporter les données.
      </p></dd><dt><span class="term"><code class="option">--no-policies</code></span></dt><dd><p>
       Ne pas exporter les politiques de sécurité niveau ligne.
      </p></dd><dt><span class="term"><code class="option">--no-publications</code></span></dt><dd><p>
       Ne pas exporter les publications.
      </p></dd><dt><span class="term"><code class="option">--no-schema</code></span></dt><dd><p>
       Ne pas exporter les schémas (les définitions des données).
      </p></dd><dt><span class="term"><code class="option">--no-security-labels</code></span></dt><dd><p>
       Ne pas exporter les labels de sécurité.
      </p></dd><dt><span class="term"><code class="option">--no-statistics</code></span></dt><dd><p>
       Ne pas exporter les statistiques. C'est le comportement par défaut.
      </p></dd><dt><span class="term"><code class="option">--no-subscriptions</code></span></dt><dd><p>
       Ne pas exporter les souscriptions.
      </p></dd><dt><span class="term"><code class="option">--no-sync</code></span></dt><dd><p>
       Par défaut, <code class="command">pg_dump</code> attend que tous les fichiers
       soient correctement écrits sur disque. Cette option permet à
       <code class="command">pg_dump</code> de rendre la main immédiatement, sans attendre,
       ce qui est plus rapide, mais peut entraîner une corruption de l'export
       en cas d'arrêt brutal du système d'exploitation.
       De manière générale, cette option est utile pour les tests, mais ne
       doit pas être utilisée dans un environnement de production.
      </p></dd><dt><span class="term"><code class="option">--no-table-access-method</code></span></dt><dd><p>
       Ne pas générer de commandes pour sélectionner les méthodes d'accès
       aux tables. Avec cette option, tous les objets seront créés en utilisant
       la méthode d'accès par défaut au moment de la restauration.
      </p><p>
       Cette option est ignorée lors de la génération d'un fichier dans un
       format d'archive (non texte). Pour les formats d'archive, vous pouvez
       spécifier cette option lors de l'appel à <code class="command">pg_restore</code>.
      </p></dd><dt><span class="term"><code class="option">--no-tablespaces</code></span></dt><dd><p>
       Ne pas générer de commandes pour sélectionner les tablespaces.
       Avec cette option, tous les objets seront créés dans le tablespace
       par défaut au moment de la restauration.
      </p><p>
       Cette option n'a d'intérêt que pour le format texte. Pour les formats
       archive, l'option est précisée à l'appel de
       <code class="command">pg_restore</code>.
      </p></dd><dt><span class="term"><code class="option">--no-toast-compression</code></span></dt><dd><p>
       Ne pas générer d'instructions pour définir les méthodes de compression
       <acronym class="acronym">TOAST</acronym>.
       Avec cette option, toutes les colonnes seront restaurées avec la méthode
       de compression par défaut en vigueur au moment de la restauration.
      </p></dd><dt><span class="term"><code class="option">--no-unlogged-table-data</code></span></dt><dd><p>
       Ne pas exporter le contenu des tables et séquences non journalisées
       (unlogged). Cette option n'a aucun effet sur l'export des définitions
       des tables et des séquences (le schéma) ; elle supprime uniquement
       l'export des données. Les données des tables et séquences non journalisées
       sont toujours exclues lors d'un export depuis un serveur en standby.
      </p></dd><dt><span class="term"><code class="option">--on-conflict-do-nothing</code></span></dt><dd><p>
       Ajouter <code class="literal">ON CONFLICT DO NOTHING</code> aux commandes
       <code class="command">INSERT</code>. Cette option n'est seulement valide que si
       <code class="option">--inserts</code>, <code class="option">--column-inserts</code> ou
       <code class="option">--rows-per-insert</code> sont aussi spécifiés.
      </p></dd><dt><span class="term"><code class="option">--quote-all-identifiers</code></span></dt><dd><p>
       Forcer la mise entre guillemets de tous les identifiants. Cette option
       est recommandée lorsqu'on exporte une base de données depuis un serveur
       dont la version majeure de <span class="productname">PostgreSQL</span> diffère
       de celle de <span class="application">pg_dump</span>, ou lorsque l'export
       est destiné à être rechargé dans une version majeure différente.
       Par défaut, <span class="application">pg_dump</span> ne met entre guillemets
       que les identifiants correspondants à des mots réservés dans sa propre
       version majeure. Cela peut parfois entraîner des problèmes de compatibilité
       avec des serveurs de versions différentes, dont la liste des mots
       réservés peut légèrement varier. L'utilisation de l'option
       <code class="option">--quote-all-identifiers</code> permet d'éviter ce type de problème,
       au prix d'un script d'export moins lisible.
      </p></dd><dt><span class="term"><code class="option">--restrict-key=<em class="replaceable"><code>restrict_key</code></em></code></span></dt><dd><p>
       Utilise la chaîne fournie comme clé de <code class="command">\restrict</code>
       dans <span class="application">psql</span> dans la sortie de la sauvegarde.
       Cela peut seulement être indiqué pour les sauvegardes textes, autrement
       dit quand <code class="option">--format</code> être configuré à
       <code class="literal">plain</code> ou quand l'option <code class="option">--format</code>
       est omise. Si aucune clé de restriction n'est indiqué,
       <span class="application">pg_dump</span> en générera une aléatoirement si
       nécessaire. Les clés doivent contenir uniquement des caractères
       alphanumériques.
      </p><p>
       Cette option a principalement pour but des tests et d'autres scénarios
       nécessitant une sortie répétable (par exemple pour comparer les fichiers
       de sauvegarde). Ce n'est pas recommandé pour une utilisation standard,
       car un serveur malicieux avec une connaissance de la clé pourrait
       injecter un code arbitraire qui sera exécuté sur la machine qui lance
       <span class="application">psql</span> avec la sauvegarde en sortie.
      </p></dd><dt><span class="term"><code class="option">--rows-per-insert=<em class="replaceable"><code>nlignes</code></em></code></span></dt><dd><p>
       Exporter les données sous la forme de commandes
       <code class="command">INSERT</code> (au lieu de <code class="command">COPY</code>).
       Contrôle le nombre maximum de lignes par commande
       <code class="command">INSERT</code>. La valeur indiquée doit être strictement
       positive. Toute erreur lors du rechargement provoquera uniquement la
       perte des lignes faisant partie du <code class="command">INSERT</code>
       problématique, et non pas le contenu complet de la table.
      </p></dd><dt><span class="term"><code class="option">--section=<em class="replaceable"><code>nom_section</code></em></code></span></dt><dd><p>
       N'exporter que la section spécifiée. Le nom de la section peut être
       <code class="option">pre-data</code>, <code class="option">data</code> ou
       <code class="option">post-data</code>. Cette option peut être répétée pour sélectionner
       plusieurs sections. Par défaut, toutes les sections sont exportées.
      </p><p>
       La section data contient les données réelles des tables, le contenu des
       Large Objects, les valeurs des séquences et les statistiques associées
       aux tables, vues matérialisées et tables externes. Les éléments de la
       section post-data incluent la définition des index, triggers, règles,
       statistiques sur les index et les contraintes (autres que les contraintes
       de vérification validées et les contraintes NOT NULL). Les éléments de la section pre-data
       regroupent tous les autres éléments de définition de données.
      </p></dd><dt><span class="term"><code class="option">--sequence-data</code></span></dt><dd><p>
       Inclure les données des séquences dans l'export. Ce comportement est activé
       par défaut, sauf si l'on utilise les options <code class="option">--no-data</code>,
       <code class="option">--schema-only</code> ou <code class="option">--statistics-only</code>.
      </p></dd><dt><span class="term"><code class="option">--serializable-deferrable</code></span></dt><dd><p>
       Utiliser une transaction <code class="literal">sérialisable</code> pour l'export,
       afin de garantir que l'instantané utilisé soit cohérent avec les états
       futurs de la base. Cela est réalisé en attendant un point dans
       le flux des transactions où aucune anomalie ne peut être présente,
       de sorte qu'il n'y ait aucun risque que l'export échoue ou provoque
       l'annulation d'une autre transaction pour <code class="literal">erreur de
        sérialisation</code>. Voir <a class="xref" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">Chapitre 13</a> pour davantage
       d'informations sur l'isolation des transactions et le contrôle d'accès
       concurrent.
      </p><p>
       Cette option n'est pas utile pour un export uniquement destiné à une
       récupération après sinistre. Elle peut en revanche être utile si l'export
       est utilisé pour charger une copie de la base pour du reporting ou toute
       autre activité en lecture seule, pendant que la base d'origine continue à
       être mise à jour. Sans cela, l'export serait dans un état incohérent
       avec l'exécution en parallèle des transactions qui auraient été validées
       entre temps. Par exemple, si un traitement de type batch est exécuté, un
       batch pourrait apparaître comme terminé dans l'export sans que tous les
       éléments qu'il contient y figurent.
      </p><p>
       Cette option n'aura aucun effet si aucune transaction en
       lecture-écriture n'est active au lancement de pg_dump. Si des
       transactions en lecture-écriture sont actives, le démarrage de l'export
       peut être retardé pour une durée indéterminée. Une fois l'export lancé,
       les performances sont identiques, que l'option soit activée ou non.
      </p></dd><dt><span class="term"><code class="option">--snapshot=<em class="replaceable"><code>nom_snapshot</code></em></code></span></dt><dd><p>
       Utiliser l'instantané synchronisé spécifié lors de l'export de la base
       de données (voir <a class="xref" href="functions-admin.html#FUNCTIONS-SNAPSHOT-SYNCHRONIZATION-TABLE" title="Tableau 9.100. Fonctions de synchronisation d'image">Tableau 9.100</a> pour plus de
       détails).
      </p><p>
       Cette option est utile lorsqu'il est nécessaire de synchroniser l'export
       avec un slot de réplication logique (voir <a class="xref" href="logicaldecoding.html" title="Chapitre 47. Décodage logique (Logical Decoding)">Chapitre 47</a>) ou avec une session concurrente.
      </p><p>
       Dans le cas d'un export en parallèle, le nom d'instantané défini par
       cette option est utilisé au lieu de créer un nouvel instantané.
      </p></dd><dt><span class="term"><code class="option">--statistics</code></span></dt><dd><p>
       Extrait les statistiques de l'optimiseur.
      </p></dd><dt><span class="term"><code class="option">--statistics-only</code></span></dt><dd><p>
       Extraire uniquement les statistiques, sans le schéma (définitions des
       données) ni les données. Les statistiques de l'optimiseur pour les
       tables, les vues matérialisées, les tables distantes et les index sont
       exportées.
      </p></dd><dt><span class="term"><code class="option">--strict-names</code></span></dt><dd><p>
       Exiger que chaque motif d'extension (<code class="option">-e</code>/
       <code class="option">--extension</code>), de schéma (<code class="option">-n</code>/<code class="option">--schema</code>)
       ou de table (<code class="option">-t</code>/<code class="option">--table</code>)
       corresponde à au moins une extension, un schéma ou une table dans la
       base de données à exporter. Cela s'applique également aux filtres
       utilisés avec <code class="option">--filter</code>.
       Notez que si aucun des motifs d'extension, de schéma ou de table ne
       trouve de correspondance, <span class="application">pg_dump</span> renverra
       une erreur même sans <code class="option">--strict-names</code>.
      </p><p>
       Cette option n'a pas d'effet sur
       <code class="option">--exclude-extension</code>,
       <code class="option">-N</code> / <code class="option">--exclude-schema</code>,
       <code class="option">-T</code> / <code class="option">--exclude_table</code> ou
       <code class="option">--exclude-table-date</code>. Un motif d'exclusion
       ne correspondant à aucun objet n'est pas considéré comme une erreur.
      </p></dd><dt><span class="term"><code class="option">--sync-method=<em class="replaceable"><code>method</code></em></code></span></dt><dd><p>
       Lorsqu'elle est définie à <code class="literal">fsync</code>, qui est la valeur
       par défaut, <code class="command">pg_dump --format=directory</code> va ouvrir
       récursivement tous les fichiers du répertoire d'archives et les
       synchroniser sur disque.
      </p><p>
       Sur Linux, <code class="literal">syncfs</code> peut être utilisé à la place
       pour demander au système d'exploitation de synchroniser l'ensemble
       du système de fichiers contenant le répertoire d'archives. Voir
       <a class="xref" href="runtime-config-error-handling.html#GUC-RECOVERY-INIT-SYNC-METHOD">recovery_init_sync_method</a> pour les précautions
       à connaître lors de l'utilisation de <code class="literal">syncfs</code>.
      </p><p>
       Cette option n'a aucun effet si <code class="option">--no-sync</code> est
       utilisé ou si <code class="option">--format</code> n'est pas défini à
       <code class="literal">directory</code>.
      </p></dd><dt><span class="term"><code class="option">--table-and-children=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
	   Cette option fonctionne de la même manière que l'option
       <code class="option">-t</code>/<code class="option">--table</code>, à la différence qu'elle inclut
       également les partitions et les tables enfants des tables dont le nom
       correspond au <em class="replaceable"><code>motif</code></em>.
      </p></dd><dt><span class="term"><code class="option">--use-set-session-authorization</code></span></dt><dd><p>
       Émettre des commandes SQL standard <code class="command">SET SESSION
        AUTHORIZATION</code> à la place de commandes <code class="command">ALTER
        OWNER</code> pour définir la propriété des objets. Ceci rend
       l'extraction davantage compatible avec les standards, mais, suivant
       l'historique des objets exportés, la restauration pourrait ne pas fonctionner
       correctement. Par ailleurs, une extraction utilisant <code class="command">SET
        SESSION AUTHORIZATION</code> nécessitera certainement des droits
       superutilisateur pour être restaurée correctement, alors que
       <code class="command">ALTER OWNER</code> nécessite des droits moins élevés.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Afficher l'aide sur les arguments en ligne de commande de
       <span class="application">pg_dump</span>, puis quitter.
      </p></dd></dl></div><p>
  </p><p>
   Les options de ligne de commande suivantes contrôlent les paramètres de
   connexion :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-d <em class="replaceable"><code>nom_base</code></em></code><br /></span><span class="term"><code class="option">--dbname=<em class="replaceable"><code>nom_base</code></em></code></span></dt><dd><p>
       Indique le nom de la base de données à laquelle se connecter. Ceci revient à
       spécifier <em class="replaceable"><code>nom_base</code></em> comme
       premier argument non optionnel sur la ligne de commande. Ce nom
       peut être remplacé par une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="32.1.1. Chaînes de connexion">chaîne de
        connexion</a>. Dans ce cas, les paramètres de la chaîne de connexion
       surchargeront toute option de ligne de commande conflictuelle.
      </p></dd><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code><br /></span><span class="term"><code class="option">--host <em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>
       Indique le nom d'hôte de la machine sur laquelle le serveur de bases de
       données est en cours d'exécution. Si la valeur commence par une barre
       oblique (/), elle est interprétée comme le répertoire du socket de
       domaine Unix. Par défaut, la valeur est tirée de la variable
       d'environnement <code class="envar">PGHOST</code>, si elle est définie ;
       sinon, une connexion via socket de domaine Unix est tentée.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port <em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Indique le port TCP ou le suffixe du fichier socket de domaine Unix local
       sur lequel le serveur écoute les connexions. La valeur par défaut est
       celle de la variable d'environnement <code class="envar">PGPORT</code>, si elle est
       définie. Dans le cas contraire, il s'agit de la valeur fournie à la
       compilation.
      </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nomutilisateur</code></em></code><br /></span><span class="term"><code class="option">--username <em class="replaceable"><code>nomutilisateur</code></em></code></span></dt><dd><p>
       Indique le nom d'utilisateur utilisé pour la connexion.
      </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne jamais demander de mot de passe. Si le serveur requiert une
       authentification par mot de passe et qu'aucun mot de passe n'est disponible
       par un autre moyen (par exemple via le fichier <code class="filename">.pgpass</code>),
       la tentative de connexion échouera. Cette option peut être utile dans les
       scripts ou les traitements de type batch, où aucun utilisateur
       n'est présent pour saisir un mot de passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">pg_dump</span> à demander un mot de passe
       avant la connexion à une base de données.
      </p><p>
       Cette option n'est jamais indispensable car
       <span class="application">pg_dump</span> demande automatiquement un mot de
       passe si le serveur exige une authentification par mot de passe.
       Néanmoins, <span class="application">pg_dump</span> perd une tentative de
       connexion pour tester si le serveur requiert un mot de passe. Dans
       certains cas, il est préférable d'ajouter l'option <code class="option">-W</code>
       pour éviter cette tentative de connexion supplémentaire.
      </p></dd><dt><span class="term"><code class="option">--role=<em class="replaceable"><code>nomrole</code></em></code></span></dt><dd><p>
       Spécifie un rôle à utiliser pour réaliser l'export. Avec cette option,
       <span class="application">pg_dump</span> émet une commande <code class="command">SET
        ROLE</code> <em class="replaceable"><code>nomrole</code></em>
       après s'être connecté à la base. C'est utile quand l'utilisateur
       authentifié (indiqué par <code class="option">-U</code>) n'a pas les droits dont
       <span class="application">pg_dump</span> a besoin, mais peut basculer vers un
       rôle qui les a. Certaines installations ont une politique qui est
       contre se connecter directement en tant que superutilisateur, et
       l'utilisation de cette option permet que les exports soient faits
       sans violer cette politique.
      </p></dd></dl></div><p>
  </p></div>

## Environnement { id="id-1.9.4.14.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGDATABASE</code><br /></span><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGOPTIONS</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
      Paramètres de connexion par défaut.
     </p></dd><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Indique s'il faut utiliser la couleur dans les messages de diagnostic.
      Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div><p>
   Cet outil, comme la plupart des autres outils
   <span class="productname">PostgreSQL</span>, utilise les variables
   d'environnement supportées par la bibliothèque
   <span class="application">libpq</span> (voir <a class="xref" href="libpq-envars.html" title="32.15. Variables d'environnement">Section 32.15</a>).
  </p></div>

## Diagnostics { id="APP-PGDUMP-DIAGNOSTICS" }

<div class="pgContent"><p>
   <span class="application">pg_dump</span> exécute intrinsèquement des instructions
   <code class="command">SELECT</code>. Si des problèmes apparaissent à l'exécution de
   <span class="application">pg_dump</span>, <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle"><span class="application">psql</span></span></a> peut être
   utilisé pour s'assurer qu'il est possible de sélectionner des informations
   dans la base de données. De plus, tout paramètre de connexion par défaut et
   toute variable d'environnement utilisé par la bibliothèque
   <span class="application">libpq</span> s'appliquent.
  </p><p>
   L'activité générée par <span class="application">pg_dump</span> dans la base de
   données est normalement collectée par le système de statistiques cumulées. Si
   c'est gênant, vous pouvez positionner le paramètre
   <code class="varname">track_counts</code> à false via <code class="envar">PGOPTIONS</code> ou la
   commande <code class="literal">ALTER USER</code>.
  </p></div>

## Notes { id="PG-DUMP-NOTES" }

<div class="pgContent"><p>
   Si des ajouts locaux à la base <code class="literal">template1</code> ont été
   effectués, il est impératif de s'assurer que la sortie de
   <span class="application">pg_dump</span> est effectivement restaurée dans une
   base vide ; dans le cas contraire, il est fort probable que la
   duplication des définitions des objets ajoutés engendre des erreurs. Pour
   obtenir une base vide de tout ajout local, on utilise
   <code class="literal">template0</code> à la place de <code class="literal">template1</code>
   comme modèle. Par exemple :
   </p></div>

```sql
CREATE DATABASE foo WITH TEMPLATE template0;
   
```

<div class="pgContent"><p>
  </p><p>
   Lorsqu'une extraction sans schéma est demandée et que l'option
   <code class="option">--disable-triggers</code> est utilisée,
   <span class="application">pg_dump</span> émet des commandes pour désactiver les
   triggers sur les tables utilisateur avant l'insertion des données,
   puis des commandes pour les réactiver après l'insertion. Si la restauration
   est interrompue en cours d'exécution, les catalogues système peuvent se
   retrouver dans un état incohérent.
  </p><p>
   Quand l'option <code class="option">--statistics</code> est spécifiée,
   <code class="command">pg_dump</code> inclura la plupart des statistiques de l'optimiseur
   dans le fichier d'export généré. Cela n'inclut pas toutes les statistiques,
   telles que celles créées explicitement avec
   <a class="xref" href="sql-createstatistics.html" title="CREATE STATISTICS"><span class="refentrytitle">CREATE STATISTICS</span></a>, des statistiques personnalisées
   ajoutées par une extension, ou les statistiques d'activité. Il peut donc
   être utile d'exécuter <code class="command">ANALYZE</code>
   après la restauration d'un export afin de garantir des performances optimales.
   Voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-STATISTICS" title="24.1.3. Maintenir les statistiques de l'optimiseur">Section 24.1.3</a> et <a class="xref" href="routine-vacuuming.html#AUTOVACUUM" title="24.1.6. Le démon auto-vacuum">Section 24.1.6</a>
   pour plus d'informations.
  </p><p>
   Parce que <span class="application">pg_dump</span> est utilisé pour transférer
   des données vers de nouvelles versions de
   <span class="productname">PostgreSQL</span>, sa sortie doit pouvoir être chargée
   dans des serveurs <span class="productname">PostgreSQL</span> plus récents
   que la version de <span class="application">pg_dump</span> elle-même.
   <span class="application">pg_dump</span> peut également extraire des données
   de serveurs <span class="productname">PostgreSQL</span> plus anciens que sa propre
   version. (Actuellement, les versions serveur prises en charge remontent
   jusqu'à la 9.2.) En revanche, <span class="application">pg_dump</span> ne peut pas
   extraire de données depuis un serveur <span class="productname">PostgreSQL</span>
   dont la version majeure est plus récente que la sienne ; il refusera même
   d'essayer, afin d'éviter de produire un export invalide. De plus, rien
   ne garantit que la sortie de <span class="application">pg_dump</span> puisse être
   chargée dans un serveur d'une version majeure plus ancienne   -- 
   même si les données ont été extraites depuis une telle version. Restaurer
   un export dans un serveur de version plus ancienne pourrait nécessiter de
   modifier manuellement le fichier pour retirer les syntaxes non reconnues par
   cette version. L'utilisation de l'option
   <code class="option">--quote-all-identifiers</code> est recommandée lors de
   l'utilisation de versions différentes, afin d'éviter certains problèmes liés
   aux différences entre les listes de mots réservés d'une version à l'autre
   de <span class="productname">PostgreSQL</span>.
  </p><p>
   Lors de l'export des souscriptions de réplication logique,
   <span class="application">pg_dump</span> générera des commandes <code class="command">CREATE
    SUBSCRIPTION</code> utilisant l'option <code class="literal">connect = false</code>,
   afin que la restauration de la souscription n'établisse pas de connexion
   distante pour créer un slot de réplication ou pour effectuer la copie
   initiale des tables. De cette façon, l'export peut être restauré sans
   nécessiter d'accès réseau aux serveurs distants. Il revient alors à
   l'utilisateur de réactiver les souscriptions de manière appropriée.
   Si les hôtes concernés ont changé, les informations de connexion devront
   être mises à jour. Il peut également être pertinent de tronquer les tables
   cibles avant de lancer une nouvelle copie complète. Si les utilisateurs
   souhaitent copier les données initiales lors du rafraîchissement, ils
   doivent créer le slot avec <code class="literal">two_phase = false</code>. Après la
   synchronisation initiale, l'option <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-PARAMS-WITH-TWO-PHASE"><code class="literal">two_phase</code></a>
   sera automatiquement activée si la souscription a été initialement créée avec
   l'option <code class="literal">two_phase = true</code>.
  </p><p>
   Il est généralement recommandé d'utiliser l'option <code class="option">-X</code>
   (<code class="option">--no-psqlrc</code>) lors de la restauration d'une base de données
   à partir d'un script texte généré par <span class="application">pg_dump</span> pour
   s'assurer d'un traitement propre et empêcher tout conflit potentiel avec des
   configurations personnalisées de <span class="application">psql</span>.
  </p></div>

## Exemples { id="PG-DUMP-EXAMPLES" }

<div class="pgContent"><p>
   Exporter une base appelée <code class="literal">ma_base</code> dans un script
   SQL :
   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_dump ma_base &gt; base.sql</code></strong>
   </pre><p>
  </p><p>
   Charger ce script dans une base nouvellement créée et nommée
   <code class="literal">nouvelle_base</code> :

   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>psql -X -d nouvelle_base -f base.sql</code></strong>
   </pre><p>
  </p><p>
   Exporter une base dans un fichier archive au format personnalisé :

   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_dump -Fc ma_base &gt; base.dump</code></strong>
   </pre><p>
  </p><p>
   Exporter une base de données dans une archive au format
   répertoire :

   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>pg_dump -Fd ma_base -f rep_sauve</code></strong>
   </pre><p>
  </p><p>
   Exporter une base de données en utilisant le format répertoire et
   en activant la parallélisation sur cinq processus :

   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>pg_dump -Fd ma_base -j 5 -f rep_sauvegarde</code></strong>
   </pre><p>
  </p><p>
   Charger un fichier d'archive dans une nouvelle base nommée
   <code class="literal">nouvelle_base</code> :

   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_restore -d nouvelle_base base.dump</code></strong>
   </pre><p>
  </p><p>
   Recharger un fichier d'archive dans la même base de données que celle depuis laquelle il a été exporté, en supprimant son contenu actuel :

   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>pg_restore -d postgres --clean --create db.dump</code></strong>
   </pre><p>
  </p><p>
   Exporter la table nommée <code class="literal">mytab</code> :

   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_dump -t ma_table ma_base &gt; base.sql</code></strong>
   </pre><p>
  </p><p>
   Exporter toutes les tables du schéma <code class="literal">detroit</code> et dont
   le nom commence par <code class="literal">emp</code> sauf la table nommée
   <code class="literal">employee_log</code> :

   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_dump -t 'detroit.emp*' -T detroit.employee_log ma_base &gt; base.sql</code></strong>
   </pre><p>
  </p><p>
   Exporter tous les schémas dont le nom commence par
   <code class="literal">est</code> ou <code class="literal">ouest</code> et se termine par
   <code class="literal">gsm</code>, en excluant les schémas dont le nom contient le mot
   <code class="literal">test</code> :

   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>pg_dump -n 'est*gsm' -n 'ouest*gsm' -N '*test*' ma_base &gt; base.sql</code></strong>
   </pre><p>
  </p><p>
   Idem mais en utilisant des expressions régulières pour regrouper les options :

   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_dump -n '(est|ouest)*gsm' -N '*test*' ma_base &gt; base.sql</code></strong>
   </pre><p>
  </p><p>
   Exporter tous les objets de la base sauf les tables dont le nom commence
   par <code class="literal">ts_</code> :

   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_dump -T 'ts_*' ma_base &gt; base.sql</code></strong>
   </pre><p>
  </p><p>
   Pour spécifier un nom comportant des majuscules dans les options
   <code class="option">-t</code> et similaires, il faut entourer le nom de guillemets
   doubles ; sinon, il sera converti en minuscules (voir
   <a class="xref" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs">Motifs</a>). Or, comme les guillemets doubles ont
   une signification particulière pour le shell, ils doivent à leur tour être
   échappés. Ainsi, pour extraire une seule table dont le nom comporte des
   majuscules, il faut utiliser une commande du style :

   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>pg_dump -t "\"NomAMajuscule\"" ma_base &gt; ma_base.sql</code></strong>
</pre><p>
   Pour exporter toutes les tables dont le nom commence par
   <code class="literal">matable</code>, à l'exception de la table
   <code class="literal">matable2</code>, créer un fichier
   <code class="filename">filtre.txt</code> comme suit :
</p><pre class="programlisting">
include table matable*
exclude table matable2
</pre><p>

</p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>pg_dump --filter=filtre.txt ma_base &gt; ma_base.sql</code></strong>
   </pre><p>
  </p></div>

## Voir aussi { id="id-1.9.4.14.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-pg-dumpall.html" title="pg_dumpall"><span class="refentrytitle"><span class="application">pg_dumpall</span></span></a>, <a class="xref" href="app-pgrestore.html" title="pg_restore"><span class="refentrytitle"><span class="application">pg_restore</span></span></a>, <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle"><span class="application">psql</span></span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-pgconfig.html" title="pg_config"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_config</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-pgdump.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pg-dumpall.html" title="pg_dumpall">pg_dumpall <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/app-pgdump.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/pg_dump.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
