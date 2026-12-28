---
title: "pg_dumpall"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_dumpall</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-pg-dumpall.html">18</a> / <strong>17</strong> / <a href="../16/app-pg-dumpall.html">16</a> / <a href="../15/app-pg-dumpall.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-pgdump.html" title="pg_dump"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_dump</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/app-pg-dumpall.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pg-isready.html" title="pg_isready">pg_isready <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-PG-DUMPALL"></a><div class="titlepage"></div><a id="id-1.9.4.15.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_dumpall</span></span>

<div class="pgContent"><p>pg_dumpall — extraire une instance de bases de données
   <span class="productname">PostgreSQL</span> dans un fichier de script
  </p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.15.4.1"><code class="command">pg_dumpall</code> [<em class="replaceable"><code>option_connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...]</p></div></div>

## Description { id="APP-PG-DUMPALL-DESCRIPTION" }

<div class="pgContent"><p>
   <span class="application">pg_dumpall</span> est un outil d'extraction
   (<span class="quote">« <span class="quote">sauvegarde</span> »</span>) de toutes les bases de données
   <span class="productname">PostgreSQL</span> de l'instance vers un fichier script.
   Celui-ci contient les commandes <acronym class="acronym">SQL</acronym> utilisables pour
   restaurer les bases de données avec <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a>. Cela est
   obtenu en appelant <a class="xref" href="app-pgdump.html" title="pg_dump"><span class="refentrytitle"><span class="application">pg_dump</span></span></a> pour chaque base de données
   de la grappe. <span class="application">pg_dumpall</span> sauvegarde aussi les
   objets globaux, communs à toutes les bases de données, autrement dit les
   rôles, les tablespaces et les droits pour les paramètres de configuration.
   (<span class="application">pg_dump</span> ne sauvegarde pas ces objets.)
  </p><p>
   Puisque <span class="application">pg_dumpall</span> lit les tables de toutes les
   bases de données, il est préférable d'avoir les droits de superutilisateur
   de la base de données pour obtenir une sauvegarde complète. De plus, il
   faut détenir des droits superutilisateur pour exécuter le script produit,
   afin de pouvoir créer les rôles et les bases de données.
  </p><p>
   Le script SQL est écrit sur la sortie standard. Utilisez l'option
   <code class="option">-f</code>/<code class="option">--file</code> ou les opérateurs shell pour la rediriger vers un fichier.
  </p><p>
   <span class="application">pg_dumpall</span> se connecte plusieurs fois au serveur
   <span class="productname">PostgreSQL</span> (une fois par base de données). Si
   l'authentification par mot de passe est utilisé, un mot de passe est
   demandé à chaque tentative de connexion. Il est intéressant de disposer
   d'un fichier <code class="filename">~/.pgpass</code> dans de tels cas. Voir <a class="xref" href="libpq-pgpass.html" title="32.16. Fichier de mots de passe">Section 32.16</a> pour plus d'informations.
  </p><div class="warning"><h3 class="title">Avertissement</h3><p>
    Restaurer une sauvegarde fait que la destination exécute du code arbitraire.
    Les sauvegardes et restaurations partielles ne limitent pas cela. S'il n'est
    pas possible de faire confiance aux superutilisateurs de la source, les
    requêtes SQL de restauration doivent être inspectées avant d'être exécutées.
    Notez que le client exécutant la sauvegarde et la restauration n'a pas
    besoin de faire confiance aux superutilisateurs source et destination.
   </p></div></div>

## Options { id="id-1.9.4.15.6" }

<div class="pgContent"><p>
   Les options suivantes, en ligne de commande, contrôlent le contenu et le
   format de la sortie.

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-a</code><br /></span><span class="term"><code class="option">--data-only</code></span></dt><dd><p>
       Seules les données sont sauvegardées, pas le schéma (définition des
       données).
      </p></dd><dt><span class="term"><code class="option">-c</code><br /></span><span class="term"><code class="option">--clean</code></span></dt><dd><p>
       Émet des commandes SQL <code class="command">DROP</code> pour supprimer toutes les
       bases, rôles et tablespaces sauvegardés avant de les recréer.
       Cette option est utile quand la restauration doit écraser une instance
       existante. Si un des objets n'existe pas dans l'instance de destination,
       les messages d'erreur, à ignorer, seront renvoyés lors de la
       restauration sauf si l'option <code class="option">--if-exists</code> est aussi
       indiquée.
      </p></dd><dt><span class="term"><code class="option">-E <em class="replaceable"><code>encoding</code></em></code><br /></span><span class="term"><code class="option">--encoding=<em class="replaceable"><code>encoding</code></em></code></span></dt><dd><p>
       Crée la sauvegarde dans l'encodage spécifié. Par défaut, l'encodage de
       la base est utilisé. (Une autre façon d'obtenir le même résultat est de
       configurer la variable d'environnement <code class="envar">PGCLIENTENCODING</code>
       avec l'encodage désiré pour la sauvegarde.)
      </p></dd><dt><span class="term"><code class="option">-f <em class="replaceable"><code>nomfichier</code></em></code><br /></span><span class="term"><code class="option">--file=<em class="replaceable"><code>nomfichier</code></em></code></span></dt><dd><p>
       Envoie le résultat dans le fichier indiqué. Si cette option n'est pas
       utilisée, la sortie standard est utilisée.
      </p></dd><dt><span class="term"><code class="option">--filter=<em class="replaceable"><code>nom_fichier</code></em></code></span></dt><dd><p>
        Indique un nom de fichier à partir duquel lire des motifs pour les
        bases exclus de la sauvegarde. Les motifs sont interprétés
        suivant les mêmes règles que pour <code class="option">--exclude-database</code>.
        Pour lire à partir de l'entrée standard <code class="literal">STDIN</code>,
        utilisez <code class="filename">-</code> comme nom de fichier. L'option
        <code class="option">--filter</code> peut être utilisée en même temps que
        <code class="option">--exclude-database</code> pour exclure des bases, et peut
        aussi être utilisée plusieurs fois pour différents fichiers de filtres.
       </p><p>
        Le fichier liste un motif de base par ligne, en suivant le format
        ci-dessous :
</p><pre class="synopsis">
exclude database <em class="replaceable"><code>MOTIF</code></em>
</pre><p>
       </p><p>
        Les lignes commençant avec <code class="literal">#</code> sont considérées comme
        des commentaires et sont donc ignorées. Les commentaires peuvent être
        placés après une ligne de motif d'objet. Les lignes vides sont aussi
        ignorées. Voir <a class="xref" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs">Motifs</a> pour savoir
        comment gérer les guillemets dans les motifs.
       </p></dd><dt><span class="term"><code class="option">-g</code><br /></span><span class="term"><code class="option">--globals-only</code></span></dt><dd><p>
       Seuls les objets globaux sont sauvegardés (rôles et tablespaces), pas
       les bases de données.
      </p></dd><dt><span class="term"><code class="option">-O</code><br /></span><span class="term"><code class="option">--no-owner</code></span></dt><dd><p>
       Les commandes permettant de positionner les propriétaires des objets à
       ceux de la base de données originale. Par défaut,
       <span class="application">pg_dumpall</span> lance les instructions
       <code class="command">ALTER OWNER</code> ou <code class="command">SET SESSION
        AUTHORIZATION</code> pour configurer le propriétaire des éléments
       créés. Ces instructions échouent lorsque le script est lancé par un
       utilisateur ne disposant pas des droits de superutilisateur (ou ne
       possédant pas les droits du propriétaire de tous les objets compris
       dans ce script). Pour que ce qui devient alors propriétaire de tous les
       objets créés, l'option <code class="option">-O</code> doit être utilisée.
      </p></dd><dt><span class="term"><code class="option">-r</code><br /></span><span class="term"><code class="option">--roles-only</code></span></dt><dd><p>
       Sauvegarde seulement les rôles, pas les bases ni les tablespaces.
      </p></dd><dt><span class="term"><code class="option">-s</code><br /></span><span class="term"><code class="option">--schema-only</code></span></dt><dd><p>
       Seules les définitions des objets (schéma), sans les données, sont
       sauvegardées.
      </p></dd><dt><span class="term"><code class="option">-S <em class="replaceable"><code>username</code></em></code><br /></span><span class="term"><code class="option">--superuser=<em class="replaceable"><code>username</code></em></code></span></dt><dd><p>
       Précise le nom du superutilisateur à utiliser pour la désactivation des
       triggers. Cela n'a d'intérêt que lorsque
       <code class="option">--disable-triggers</code> est utilisé. (Il est en général
       préférable de ne pas utiliser cette option et de lancer le script
       résultant en tant que superutilisateur.)
      </p></dd><dt><span class="term"><code class="option">-t</code><br /></span><span class="term"><code class="option">--tablespaces-only</code></span></dt><dd><p>
       Sauvegarde seulement les tablespaces, ni les bases ni les rôles.
      </p></dd><dt><span class="term"><code class="option">-v</code><br /></span><span class="term"><code class="option">--verbose</code></span></dt><dd><p>
       Indique l'utilisation du mode verbeux. Ainsi
       <span class="application">pg_dumpall</span> affiche les heures de
       démarrage/arrêt dans le fichier de sauvegarde et les messages de
       progression sur la sortie standard. Répéter cette option fait
       apparaitre des messages de débuggage supplémentaires sur la sortie des
       erreurs. Cette option est aussi passée à
       <span class="application">pg_dump</span>.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">pg_dumpall</span> puis
       quitte.
      </p></dd><dt><span class="term"><code class="option">-x</code><br /></span><span class="term"><code class="option">--no-privileges</code><br /></span><span class="term"><code class="option">--no-acl</code></span></dt><dd><p>
       Les droits d'accès (commandes GRANT/REVOKE) ne sont pas sauvegardés.
      </p></dd><dt><span class="term"><code class="option">--binary-upgrade</code></span></dt><dd><p>
       Cette option est destinée à être utilisée pour une mise à jour en
       ligne. Son utilisation dans d'autres buts n'est ni recommandée ni
       supportée. Le comportement de cette option peut changer dans les
       versions futures sans avertissement.
      </p></dd><dt><span class="term"><code class="option">--column-inserts</code><br /></span><span class="term"><code class="option">--attribute-inserts</code></span></dt><dd><p>
       Extraire les données en tant que commandes <code class="command">INSERT</code>
       avec des noms de colonnes explicites (<code class="literal">INSERT INTO
        <em class="replaceable"><code>table</code></em> (<em class="replaceable"><code>colonne</code></em>,
        ...) VALUES ...</code>). Ceci rendra la restauration très
       lente ; c'est surtout utile pour créer des extractions qui
       puissent être chargées dans des bases de données autres que
       <span class="productname">PostgreSQL</span>.
      </p></dd><dt><span class="term"><code class="option">--disable-dollar-quoting</code></span></dt><dd><p>
       L'utilisation du dollar comme guillemet dans le corps des fonctions est
       désactivée. Celles-ci sont mises entre guillemets en accord avec la
       syntaxe du standard SQL.
      </p></dd><dt><span class="term"><code class="option">--disable-triggers</code></span></dt><dd><p>
       Cette option n'est utile que lors de la création d'une sauvegarde des
       seules données. <span class="application">pg_dumpall</span> inclut les
       commandes de désactivation temporaire des triggers sur les tables
       cibles pendant le rechargement des données. Cette option est utile
       lorsqu'il existe des vérifications d'intégrité référentielle ou des
       triggers sur les tables qu'on ne souhaite pas voir appelés lors du
       rechargement des données.
      </p><p>
       Actuellement, les commandes émises par
       <code class="option">--disable-triggers</code> nécessitent d'être lancées par un
       superutilisateur. Il est donc impératif de préciser le nom du
       superutilisateur avec <code class="option">-S</code> ou, préférentiellement, de
       lancer le script résultant en tant que superutilisateur.
      </p></dd><dt><span class="term"><code class="option">--exclude-database=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       Ne pas sauvegarder les bases dont le nom correspond à <em class="replaceable"><code>motif</code></em>. Plusieurs motifs peuvent être
       proposés en écrivant plusieurs fois l'option
       <code class="option">--exclude-database</code>. Le paramètre <em class="replaceable"><code>motif</code></em> est interprété comme un motif
       suivant les mêmes règles que les méta-commandes <code class="literal">\d</code>
       de <span class="application">psql</span> (voir <a class="xref" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs">Motifs</a>), donc
       plusieurs bases de données peuvent aussi être exclues en écrivant les
       caractères joker dans le motif. En utilisant les caractères joker,
       faite attention à bien mettre entre guillemets le motif si nécessaire
       pour empêcher qu'il ne soit interprété par le shell.
      </p></dd><dt><span class="term"><code class="option">--extra-float-digits=<em class="replaceable"><code>nchiffres</code></em></code></span></dt><dd><p>
       Utiliser la valeur indiquée pour le paramètre extra_float_digits lors
       de la sauvegarde de données en virgule flottante au lieu de prendre la
       précision maximale disponible. Les sauvegardes standards ne devraient
       pas utiliser cette option.
      </p></dd><dt><span class="term"><code class="option">--if-exists</code></span></dt><dd><p>
       Utilise des commandes <code class="literal">DROP ... IF EXISTS</code> pour
       supprimer des objets dans le mode <code class="option">--clean</code>. Cela
       permet de supprimer les erreurs <span class="quote">« <span class="quote">does not exist</span> »</span> qui
       seraient sinon renvoyées. Cette option n'est pas valide sauf si
       <code class="option">--clean</code> est aussi indiquée.
      </p></dd><dt><span class="term"><code class="option">--inserts</code></span></dt><dd><p>
       Extraire les données en tant que commandes <code class="command">INSERT</code>
       (plutôt que <code class="command">COPY</code>). Ceci rendra la restauration très
       lente ; c'est surtout utile pour créer des extractions qui
       puissent être chargées dans des bases de données autres que
       <span class="productname">PostgreSQL</span>. Notez que la restauration peut
       échouer complètement si vous avez changé l'ordre des colonnes. L'option
       <code class="option">--column-inserts</code> est plus sûre, mais encore plus
       lente.
      </p></dd><dt><span class="term"><code class="option">--load-via-partition-root</code></span></dt><dd><p>
       Lors de l'export de données d'une partition, faire que les instructions
       <code class="command">COPY</code> ou <code class="command">INSERT</code> ciblent la racine
       du partitionnement qui contient cette partition, plutôt que la
       partition elle-même. Ceci fait que la partition appropriée soit
       re-déterminée pour chaque ligne au moment du chargement. Ceci peut être
       utile quand le rechargement des données se fait sur un serveur où les
       lignes ne tomberont pas forcément dans les mêmes partitions que celles
       du serveur original. Ceci pourrait arriver si la colonne de
       partitionnement est de type text et que les deux systèmes ont une
       définition différente du collationnement utilisé pour tier la colonne
       de partitionnement.
      </p></dd><dt><span class="term"><code class="option">--lock-wait-timeout=<em class="replaceable"><code>expiration</code></em></code></span></dt><dd><p>
       Ne pas attendre indéfiniment l'acquisition de verrous partagés sur
       table au démarrage de l'extraction. Échouer à la place s'il est
       impossible de verrouiller une table dans le temps d'<em class="replaceable"><code>expiration</code></em> spécifié. L'expiration peut
       être indiquée dans tous les formats acceptés par <code class="command">SET
        statement_timeout</code>.
      </p></dd><dt><span class="term"><code class="option">--no-subscriptions</code></span></dt><dd><p>
       Ne sauvegarde pas les souscriptions.
      </p></dd><dt><span class="term"><code class="option">--no-sync</code></span></dt><dd><p>
       Par défaut, <code class="command">pg_dumpall</code> attendra que tous les
       fichiers aient été écrits de manière sûre sur disque.  Cette option
       force <code class="command">pg_dumpall</code> à rendre la main sans attendre, ce
       qui est plus rapide, mais signifie qu'un arrêt brutal du serveur
       survenant après la sauvegarde peut laisser la sauvegarde dans un état
       corrompu. De manière générale, cette option est utile durant les tests
       mais ne devrait pas être utilisée dans un environnement de production.
      </p></dd><dt><span class="term"><code class="option">--no-table-access-method</code></span></dt><dd><p>
       Ne pas générer de commandes pour sélectionner les méthodes d'accès aux
       tables. Avec cette option, tous les objets seront créés avec la méthode
       d'accès de table par défaut lors de la restauration.
      </p></dd><dt><span class="term"><code class="option">--no-tablespaces</code></span></dt><dd><p>
       Ne pas générer de commandes pour créer des tablespace, ni sélectionner
       de tablespace pour les objets. Avec cette option, tous les objets
       seront créés dans le tablespace par défaut durant la restauration.
      </p></dd><dt><span class="term"><code class="option">--no-comments</code></span></dt><dd><p>
       Ne sauvegarde pas les commentaires.
      </p></dd><dt><span class="term"><code class="option">--no-publications</code></span></dt><dd><p>
       Ne sauvegarde pas les publications.
      </p></dd><dt><span class="term"><code class="option">--no-role-passwords</code></span></dt><dd><p>
       Ne sauvegarde pas les mots de passe des rôles. Lors de la restauration,
       les rôles auront un mot de passe vide et l'authentification par mot de
       passe échouera toujours jusqu'à ce que le mot de passe soit initialisé.
       Puisque les valeurs des mots de passe ne sont pas nécessaires quand
       cette option est spécifiée, l'information sur le rôle est lue depuis le
       catalogue système <code class="structname">pg_roles</code> au lieu de
       <code class="structname">pg_authid</code>. De ce fait, cette option aide aussi
       si l'accès à <code class="structname">pg_authid</code> est restreint par
       certaines politiques de sécurité.
      </p></dd><dt><span class="term"><code class="option">--no-security-labels</code></span></dt><dd><p>
       Ne sauvegarde pas les labels de sécurité.
      </p></dd><dt><span class="term"><code class="option">--no-toast-compression</code></span></dt><dd><p>
       N'affiche pas de commandes pour configurer les méthodes de compression
       des <acronym class="acronym">TOAST</acronym>. Avec cette option, toutes les colonnes
       seront restaurées avec le paramètrage de compression par défaut.
      </p></dd><dt><span class="term"><code class="option">--no-unlogged-table-data</code></span></dt><dd><p>
       Ne sauvegarde pas le contenu des tables non tracées dans les journaux
       de transactions. Cette option n'a pas d'effet sur la sauvegarde des
       définitions de table ; il supprime seulement la sauvegarde des
       données des tables.
      </p></dd><dt><span class="term"><code class="option">--on-conflict-do-nothing</code></span></dt><dd><p>
       Ajoute <code class="literal">ON CONFLICT DO NOTHING</code> aux commandes
       <code class="command">INSERT</code>. Cette option n'est valide que si
       <code class="option">--inserts</code> ou <code class="option">--column-inserts</code> est
       aussi indiquée.
      </p></dd><dt><span class="term"><code class="option">--quote-all-identifiers</code></span></dt><dd><p>
       Force la mise entre guillemets de tous les identifiants. Cette option
       est recommandée lors de la sauvegarde d'un serveur
       <span class="productname">PostgreSQL</span> dont la version majeure est
       différente de celle du <span class="application">pg_dumpall</span> ou quand
       le résultat est prévu d'être rechargé dans une autre version majeure.
       Par défaut, <span class="application">pg_dumpall</span> met entre guillemets
       uniquement les identifiants qui sont des mots réservés dans sa propre
       version majeure. Ceci peut poser parfois des problèmes de compatibilité
       lors de l'utilisation de serveurs de versions différentes qui auraient
       des ensembles différents de mots clés. Utiliser
       <code class="option">--quote-all-identifiers</code> empêche ce type de problèmes
       au prix d'un script résultant plus difficile à lire.
      </p></dd><dt><span class="term"><code class="option">--restrict-key=<em class="replaceable"><code>restrict_key</code></em></code></span></dt><dd><p>
       Utilise la chaîne fournie comme clé de <code class="command">\restrict</code>
       dans <span class="application">psql</span> dans la sortie de la sauvegarde.
       Si aucune clé de restriction n'est indiqué,
       <span class="application">pg_dumpall</span> en générera une aléatoirement si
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
       Sauvegarde les données sous forme de commandes
       <code class="command">INSERT</code> (plutôt que <code class="command">COPY</code>).
       Contrôle le nombre maximum de lignes par commande
       <code class="command">INSERT</code>. La valeur spécifiée doit être un nombre
       supérieur à zéro. Toute erreur lors du rechargement causera seulement
       la perte des lignes faisant partie de l'opération
       <code class="command">INSERT</code> problématique, plutôt que la part du contenu
       complet de la table.
      </p></dd><dt><span class="term"><code class="option">--use-set-session-authorization</code></span></dt><dd><p>
       Les commandes <code class="command">SET SESSION AUTHORIZATION</code> du standard
       SQL sont affichées à la place des commandes <code class="command">ALTER
        OWNER</code> pour préciser le propriétaire de l'objet. Cela améliore
       la compatibilité de la sauvegarde vis-à-vis des standard. Toutefois, du
       fait de l'ordre d'apparition des objets dans la sauvegarde, la
       restauration peut ne pas être correcte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">pg_dumpall</span>, puis quitte
      </p></dd></dl></div><p>
  </p><p>
   Les options suivantes en ligne de commande contrôlent les paramètres de
   connexion à la base de données.

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-d <em class="replaceable"><code>connstr</code></em></code><br /></span><span class="term"><code class="option">--dbname=<em class="replaceable"><code>connstr</code></em></code></span></dt><dd><p>
       Indique les paramètres utilisés pour se connecter au serveur sous la
       forme d'une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="32.1.1. Chaînes de connexion">chaîne de
        connexion</a> ; elles surchargeront les options en ligne de
       commande conflictuelles.
      </p><p>
       Cette option est appelée <code class="literal">--dbname</code> par cohérence avec
       les autres applications clientes. Comme
       <span class="application">pg_dumpall</span> a besoin de se connecter à
       plusieurs bases de données, le nom de la base indiqué dans la chaîne de
       connexion sera ignorée. Utilisez l'option <code class="literal">-l</code> pour
       spécifier le nom de la base utilisée pour la connexion initiale
       sauvegardant les objets globaux et découvrant les bases à sauvegarder.
      </p></dd><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>
       Précise le nom d'hôte de la machine sur laquelle le serveur de bases de
       données est en cours d'exécution. Si la valeur commence avec un slash,
       elle est utilisée comme répertoire du socket de domaine Unix. La valeur
       par défaut est prise à partir de la variable d'environnement
       <code class="envar">PGHOST</code>, si elle est initialisée, sinon une connexion
       socket de domaine Unix est tentée.
      </p></dd><dt><span class="term"><code class="option">-l <em class="replaceable"><code>dbname</code></em></code><br /></span><span class="term"><code class="option">--database=<em class="replaceable"><code>dbname</code></em></code></span></dt><dd><p>
       Spécifie le nom de la base où se connecter pour la sauvegarde des
       objets globaux et pour découvrir les bases qui devraient être
       sauvegardées. Si cette option n'est pas utilisée, la base
       <code class="literal">postgres</code> est utilisé et, si elle n'existe pas,
       <code class="literal">template1</code> sera utilisée.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Précise le port TCP ou l'extension du fichier socket de domaine Unix
       local sur lequel le serveur est en écoute des connexions. La valeur par
       défaut est la variable d'environnement <code class="envar">PGPORT</code>, si elle
       est initialisée, ou la valeur utilisée lors de la compilation.
      </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nomutilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nomutilisateur</code></em></code></span></dt><dd><p>
       Utilisateur utilisé pour initier la connexion.
      </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne demande jamais un mot de passe. Si le serveur en réclame un pour
       l'authentification et qu'un mot de passe n'est pas disponible d'une
       autre façon (par exemple avec le fichier <code class="filename">.pgpass</code>),
       la tentative de connexion échouera. Cette option peut être utile pour
       les scripts où aucun utilisateur n'est présent pour saisir un mot de
       passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">pg_dumpall</span> à demander un mot de passe
       avant la connexion à une base de données.
      </p><p>
       Cette option n'est jamais obligatoire car
       <span class="application">pg_dumpall</span> demandera automatiquement un mot
       de passe si le serveur exige une authentification par mot de passe.
       Néanmoins, <span class="application">pg_dumpall</span> perdra une tentative
       de connexion pour trouver que le serveur veut un mot de passe. Dans
       certains cas, il est préférable d'ajouter l'option <code class="option">-W</code>
       pour éviter la tentative de connexion.
      </p><p>
       Notez que le mot de passe sera demandé pour chaque base de données à
       sauvegarder. Habituellement, il est préférable de configurer un fichier
       <code class="filename">~/.pgpass</code> pour que de s'en tenir à une saisie
       manuelle du mot de passe.
      </p></dd><dt><span class="term"><code class="option">--role=<em class="replaceable"><code>nomrole</code></em></code></span></dt><dd><p>
       Spécifie un rôle à utiliser pour créer l'extraction. Avec cette option,
       <span class="application">pg_dumpall</span> émet une commande <code class="command">SET
        ROLE</code> <em class="replaceable"><code>nomrole</code></em>
       après s'être connecté à la base. C'est utile quand l'utilisateur
       authentifié (indiqué par <code class="option">-U</code>) n'a pas les droits dont
       <span class="application">pg_dumpall</span> a besoin, mais peut basculer vers
       un rôle qui les a. Certaines installations ont une politique qui est
       contre se connecter directement en tant que superutilisateur, et
       l'utilisation de cette option permet que les extractions soient faites
       sans violer cette politique.
      </p></dd></dl></div><p>
  </p></div>

## Environnement { id="id-1.9.4.15.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGOPTIONS</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
      Paramètres de connexion par défaut
     </p></dd><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Indique s'il faut utiliser la couleur pour les messages de diagnostic.
      Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div><p>
   Cet outil, comme la plupart des autres outils
   <span class="productname">PostgreSQL</span>, utilise aussi les variables
   d'environnement supportées par la bibliothèque
   <span class="application">libpq</span> (voir <a class="xref" href="libpq-envars.html" title="32.15. Variables d'environnement">Section 32.15</a>).
  </p></div>

## Notes { id="id-1.9.4.15.8" }

<div class="pgContent"><p>
   Comme <span class="application">pg_dumpall</span> appelle
   <span class="application">pg_dump</span> en interne, certains messages de
   diagnostic se réfèrent en fait à <span class="application">pg_dump</span>.
  </p><p>
   L'option <code class="option">--clean</code> peut être utile même si votre intention
   est de restaurer le script de sauvegarde sur une instance vierge.
   L'utilisation de <code class="option">--clean</code> autorise le script à supprimer
   puis re-créer les bases de données internes <code class="literal">postgres</code> et
   <code class="literal">template1</code>, en s'assurant que ces bases conserveront les
   mêmes propriétés (par exemple la locale et l'encodage) que sur l'instance
   source. Sans l'option, ces bases conserveront les propriétés existantes au
   niveau base ainsi que le contenu pré-existant.
  </p><p>
   Une fois la restauration effectuée, il est conseillé de lancer
   <code class="command">ANALYZE</code> sur chaque base de données, de façon à ce que
   l'optimiseur dispose de statistiques utiles. <code class="command">vacuumdb -a
    -z</code> peut également être utilisé pour analyser toutes les bases de
   données.
  </p><p>
   On ne doit pas s'attendre à ce que le script de sauvegarde s'exécute sans
   erreur. En particulier, comme le script exécutera un <code class="command">CREATE
    ROLE</code> pour chaque rôle existant sur l'instance source, il est
   certain d'obtenir une erreur <span class="quote">« <span class="quote">role already exists</span> »</span> pour le
   superutilisateur initial sauf si l'instance de destination a été initialisé
   avec un autre nom pour le superutilisateur initial. Cette erreur est sans
   gravité et doit être ignorée. L'utilisation de l'option
   <code class="option">--clean</code> a des chances de produire des messages d'erreur
   supplémentaires sans risque pour les objets inexistants. Vous pouvez
   minimiser ces erreurs en ajoutant l'option <code class="option">--if-exists</code>.
  </p><p>
   <span class="application">pg_dumpall</span> requiert que tous les tablespaces
   nécessaires existent avant la restauration. Dans le cas contraire, la
   création de la base échouera pour une base qui ne se trouve pas dans
   l'emplacement par défaut.
  </p><p>
   Il est généralement recommendé d'utiliser l'option <code class="option">-X</code>
   (<code class="option">--no-psqlrc</code>) lors de la restauration d'une base à partir
   d'un script de <span class="application">pg_dumpall</span> pour s'assurer d'une
   restauration propre et empêcher tout conflit potentiel avec des configurations
   personnalisées de <span class="application">psql</span>. De plus, comme un script
   <span class="application">pg_dumpall</span> pourrait inclure des méta-commandes
   <span class="application">psql</span>, il pourrait être incompatible avec des
   outils clients autres que <span class="application">psql</span>.
  </p></div>

## Exemples { id="APP-PG-DUMPALL-EX" }

<div class="pgContent"><p>
   Sauvegarder toutes les bases de données :

   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_dumpall &gt; db.out</code></strong>
   </pre><p>
  </p><p>
   Pour recharger les bases de données à partir de ce fichier, vous pouvez
   utiliser :
   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>psql -X -f db.out postgres</code></strong>
   </pre><p>
   La base de données utilisée pour la connexion initiale n'a pas d'importance
   ici car le fichier de script créé par <span class="application">pg_dumpall</span>
   contient les commandes nécessaires à la création et à la connexion aux
   bases de données sauvegardées. Si vous utilisez l'option
   <code class="option">--clean</code>, vous devez vous connecter à la base
   <code class="literal">postgres</code> au début ; le script tentera de supprimer
   les autres bases immédiatement et ceci échouera pour la base où vous êtes
   connecté.
  </p></div>

## Voir aussi { id="id-1.9.4.15.10" }

<div class="pgContent"><p>
   Vérifier <a class="xref" href="app-pgdump.html" title="pg_dump"><span class="refentrytitle"><span class="application">pg_dump</span></span></a> pour des détails sur les conditions
   d'erreur possibles.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-pgdump.html" title="pg_dump"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_dump</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/app-pg-dumpall.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pg-isready.html" title="pg_isready">pg_isready <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/app-pg-dumpall.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/pg_dumpall.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
