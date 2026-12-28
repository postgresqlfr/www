---
title: "pg_dumpall"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_dumpall</span></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/app-pg-dumpall.html">17</a> / <a href="../16/app-pg-dumpall.html">16</a> / <a href="../15/app-pg-dumpall.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-pgdump.html" title="pg_dump"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_dump</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-pg-dumpall.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pg-isready.html" title="pg_isready">pg_isready <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-PG-DUMPALL"></a><div class="titlepage"></div><a id="id-1.9.4.15.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_dumpall</span></span>

<div class="pgContent"><p>pg_dumpall — exporter une instance de bases de données
   <span class="productname">PostgreSQL</span> dans un script SQL
  </p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.15.4.1"><code class="command">pg_dumpall</code> [<em class="replaceable"><code>option_connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...]</p></div></div>

## Description { id="APP-PG-DUMPALL-DESCRIPTION" }

<div class="pgContent"><p>
   <span class="application">pg_dumpall</span> est un outil permettant d'exporter
   l'ensemble des bases de données d'une instance
   <span class="productname">PostgreSQL</span> sous la forme d'un script SQL.
   Le résultat contient des commandes <acronym class="acronym">SQL</acronym> pouvant être utilisées
   comme entrée de <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle"><span class="application">psql</span></span></a> pour restaurer les bases de données.
   Pour cela, <span class="application">pg_dumpall</span> appelle
   <a class="xref" href="app-pgdump.html" title="pg_dump"><span class="refentrytitle"><span class="application">pg_dump</span></span></a> pour chaque base de données de l'instance.
   <span class="application">pg_dumpall</span> exporte également les objets globaux
   communs à toutes les bases, à savoir les rôles, les tablespaces,
   et les droits d'accès sur les paramètres de configuration.
   (<span class="application">pg_dump</span> n'exporte pas ces objets.)
  </p><p>
   Puisque <span class="application">pg_dumpall</span> lit les tables de toutes les
   bases de données, il est généralement nécessaire de disposer des droits
   de superutilisateur de la base pour produire un export complet. Par ailleurs,
   il faut également être superutilisateur pour pouvoir exécuter le script
   généré, notamment afin de créer des rôles et des bases de données.
  </p><p>
   Le script SQL est écrit sur la sortie standard. Utilisez l'option
   <code class="option">-f</code>/<code class="option">--file</code> ou les opérateurs shell pour le
   rediriger vers un fichier.
  </p><p>
   <span class="application">pg_dumpall</span> se connecte plusieurs fois au serveur
   <span class="productname">PostgreSQL</span> (une fois par base de données).
   Si l'authentification par mot de passe est utilisée, un mot de passe sera
   demandé à chaque connexion. Il est alors pratique de disposer d'un fichier
   <code class="filename">~/.pgpass</code>.
   Voir <a class="xref" href="libpq-pgpass.html" title="32.16. Fichier de mots de passe">Section 32.16</a> pour plus d'informations.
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
   Les options suivantes en ligne de commande contrôlent le contenu et le
   format de la sortie.

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-a</code><br /></span><span class="term"><code class="option">--data-only</code></span></dt><dd><p>
       Seules les données sont exportées, et non le schéma (définitions des
       données) ni les statistiques.
      </p></dd><dt><span class="term"><code class="option">-c</code><br /></span><span class="term"><code class="option">--clean</code></span></dt><dd><p>
       Émet des commandes SQL <code class="command">DROP</code> pour supprimer toutes les
       bases de données, rôles et tablespaces exportés, avant de les recréer.
       Cette option est utile lorsque la restauration doit écraser une instance
       existante. Si certains objets n'existent pas dans l'instance de destination,
       des messages d'erreur (sans conséquence) seront affichés lors de la
       restauration, sauf si l'option <code class="option">--if-exists</code> est également
       spécifiée.
      </p></dd><dt><span class="term"><code class="option">-E <em class="replaceable"><code>encoding</code></em></code><br /></span><span class="term"><code class="option">--encoding=<em class="replaceable"><code>encoding</code></em></code></span></dt><dd><p>
       Crée l'export dans l'encodage indiqué. Par défaut, l'export utilise
       celui de la base de données. Le même résultat peut être obtenu en
       définissant la variable d'environnement <code class="envar">PGCLIENTENCODING</code>
       avec l'encodage souhaité.
      </p></dd><dt><span class="term"><code class="option">-f <em class="replaceable"><code>nomfichier</code></em></code><br /></span><span class="term"><code class="option">--file=<em class="replaceable"><code>nomfichier</code></em></code></span></dt><dd><p>
       Envoie la sortie dans le fichier indiqué. Si cette option est omise,
       la sortie standard est utilisée.
      </p></dd><dt><span class="term"><code class="option">-g</code><br /></span><span class="term"><code class="option">--globals-only</code></span></dt><dd><p>
       Exporte seulement les objets globaux (rôles et tablespaces), pas les
       bases de données.
      </p></dd><dt><span class="term"><code class="option">-O</code><br /></span><span class="term"><code class="option">--no-owner</code></span></dt><dd><p>
       N'émet pas de commandes pour rétablir les propriétaires d'origine des objets.
       Par défaut, <span class="application">pg_dumpall</span> génère des instructions
       <code class="command">ALTER OWNER</code> ou <code class="command">SET SESSION
        AUTHORIZATION</code> pour attribuer aux éléments créés les mêmes
       propriétaires que dans la base d'origine. Ces instructions échoueront si
       le script est exécuté par un utilisateur autre qu'un superutilisateur,
       ou que le propriétaire de tous les objets. Pour générer un script pouvant
       être restauré par n'importe quel utilisateur, qui deviendra alors
       propriétaire de tous les objets, utilisez l'option <code class="option">-O</code>.
      </p></dd><dt><span class="term"><code class="option">-r</code><br /></span><span class="term"><code class="option">--roles-only</code></span></dt><dd><p>
       Exporte seulement les rôles, pas les bases ni les tablespaces.
      </p></dd><dt><span class="term"><code class="option">-s</code><br /></span><span class="term"><code class="option">--schema-only</code></span></dt><dd><p>
       Exporte seulement les définitions des objets (le schéma), pas les données.
      </p></dd><dt><span class="term"><code class="option">-S <em class="replaceable"><code>username</code></em></code><br /></span><span class="term"><code class="option">--superuser=<em class="replaceable"><code>username</code></em></code></span></dt><dd><p>
       Précise le nom du superutilisateur à utiliser pour la désactivation des
       triggers. Cela n'a d'intérêt que lorsque
       <code class="option">--disable-triggers</code> est utilisé. (Il est généralement
       préférable de ne pas utiliser cette option, et d'exécuter le script
       résultant directement en tant que superutilisateur.)
      </p></dd><dt><span class="term"><code class="option">-t</code><br /></span><span class="term"><code class="option">--tablespaces-only</code></span></dt><dd><p>
       Exporte seulement les tablespaces, pas les bases de données ni les rôles.
      </p></dd><dt><span class="term"><code class="option">-v</code><br /></span><span class="term"><code class="option">--verbose</code></span></dt><dd><p>
       Active le mode verbeux. Dans ce mode,
       <span class="application">pg_dumpall</span> inscrit les heures de
       début et de fin dans le fichier d'export, et affiche les messages de
       progression sur la sortie d'erreur standard. Si l'option est répétée,
       des messages de débogage supplémentaires seront affichés sur la sortie
       d'erreur standard. Cette option est également transmise à
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">pg_dumpall</span> puis
       quitte.
      </p></dd><dt><span class="term"><code class="option">-x</code><br /></span><span class="term"><code class="option">--no-privileges</code><br /></span><span class="term"><code class="option">--no-acl</code></span></dt><dd><p>
       N'exporte pas les droits d'accès (commandes grant/revoke).
      </p></dd><dt><span class="term"><code class="option">--binary-upgrade</code></span></dt><dd><p>
       Cette option est destinée à être utilisée par les utilitaires de mise à
       jour en ligne. Son utilisation à d'autres fins n'est ni recommandée ni
       supportée. Le comportement de cette option peut changer sans préavis
       dans de futures versions.
      </p></dd><dt><span class="term"><code class="option">--column-inserts</code><br /></span><span class="term"><code class="option">--attribute-inserts</code></span></dt><dd><p>
       Extrait les données en tant que commandes <code class="command">INSERT</code>
       avec des noms de colonnes explicites (<code class="literal">INSERT INTO
        <em class="replaceable"><code>table</code></em> (<em class="replaceable"><code>colonne</code></em>,
        ...) VALUES ...</code>). Ceci rendra la restauration très
       lente ; c'est surtout utile pour créer des exports qui
       puissent être chargés dans des bases de données autres que
       <span class="productname">PostgreSQL</span>.
      </p></dd><dt><span class="term"><code class="option">--disable-dollar-quoting</code></span></dt><dd><p>
       Cette option désactive l'utilisation du caractère dollar comme
       délimiteur de corps de fonctions, et force leur délimitation en tant
       que chaîne SQL standard.
      </p></dd><dt><span class="term"><code class="option">--disable-triggers</code></span></dt><dd><p>
       Cette option ne s'applique que dans le cas d'un export incluant les
       données mais pas la structure.
       Ceci demande à <span class="application">pg_dumpall</span> d'inclure des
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
      </p></dd><dt><span class="term"><code class="option">--exclude-database=<em class="replaceable"><code>motif</code></em></code></span></dt><dd><p>
       N'exporte pas les bases de données dont le nom correspond au <em class="replaceable"><code>motif</code></em>. Plusieurs motifs peuvent être
       spécifiés en répétant l'option <code class="option">--exclude-database</code>.
       Le paramètre <em class="replaceable"><code>motif</code></em> est
       interprété selon les mêmes règles que que celles utilisées par les
       méta-commandes <code class="literal">\d</code> de <span class="application">psql</span>
       (voir <a class="xref" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs">Motifs</a>).
       Il est donc possible d'exclure plusieurs bases de données en utilisant
       les caractères joker dans le motif. Si vous utilisez des jokers,
       faites attention à mettre le motif entre guillemets pour éviter qu'il
       ne soit interprété par le shell.
      </p></dd><dt><span class="term"><code class="option">--extra-float-digits=<em class="replaceable"><code>nchiffres</code></em></code></span></dt><dd><p>
       Utilise la valeur spécifiée pour <code class="option">extra_float_digits</code>
       lors de l'export de valeurs en virgule flottante, au lieu de la précision
       maximale disponible. Cette option ne doit pas être utilisée pour des
       exports de routine effectués à des fins de sauvegarde.
      </p></dd><dt><span class="term"><code class="option">--filter=<em class="replaceable"><code>nom_fichier</code></em></code></span></dt><dd><p>
       Indique un fichier contenant les motifs des bases de données à exclure
       de l'export. Ces motifs sont interprétés selon les mêmes règles que pour
       <code class="option">--exclude-database</code>.
       Pour lire à partir de l'entrée standard (<code class="literal">STDIN</code>),
       utilisez <code class="filename">-</code> comme nom de fichier. L'option
       <code class="option">--filter</code> peut être utilisée en combinaison avec
       <code class="option">--exclude-database</code>, et peut être spécifiée
       plusieurs fois pour indiquer plusieurs fichiers de filtres.
      </p><p>
       Le fichier contient un motif de base de données par ligne, selon le
       format suivant :
</p><pre class="synopsis">
exclude database <em class="replaceable"><code>MOTIF</code></em>
</pre><p>
      </p><p>
       Les lignes commençant par <code class="literal">#</code> sont interprétées comme
       des commentaires et sont ignorées. Il est également possible d'ajouter
       des commentaires à la fin d'une ligne contenant un motif. Les lignes vides
       sont elles aussi ignorées. Voir <a class="xref" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs">Motifs</a> pour
       plus d'informations sur le traitement des guillemets dans les motifs.
      </p></dd><dt><span class="term"><code class="option">--if-exists</code></span></dt><dd><p>
       Utilise des commandes <code class="literal">DROP ... IF EXISTS</code> pour
       supprimer les objets dans le mode <code class="option">--clean</code>. Cela
       permet d'éviter les erreurs <span class="quote">« <span class="quote">does not exist</span> »</span> qui
       seraient sinon renvoyées. Cette option n'est valable que si
       <code class="option">--clean</code> est aussi spécifiée.
      </p></dd><dt><span class="term"><code class="option">--inserts</code></span></dt><dd><p>
       Extrait les données en tant que commandes <code class="command">INSERT</code>
       (plutôt que <code class="command">COPY</code>). Cela rendra la restauration très
       lente ; c'est surtout utile pour créer des exports pouvant être
       chargés dans des bases de données autres que
       <span class="productname">PostgreSQL</span>. Notez que la restauration peut
       échouer complètement si l'ordre des colonnes a été modifié. L'option
       <code class="option">--column-inserts</code> est plus sûre, mais encore plus
       lente.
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
       <code class="command">SET statement_timeout</code>.
      </p></dd><dt><span class="term"><code class="option">--no-comments</code></span></dt><dd><p>
       Ne pas générer les commandes <code class="command">COMMENT</code>.
      </p></dd><dt><span class="term"><code class="option">--no-data</code></span></dt><dd><p>
       Ne pas exporter les données.
      </p></dd><dt><span class="term"><code class="option">--no-policies</code></span></dt><dd><p>
       Ne pas exporter les politiques de sécurité au niveau ligne.
      </p></dd><dt><span class="term"><code class="option">--no-publications</code></span></dt><dd><p>
       Ne pas exporter les publications.
      </p></dd><dt><span class="term"><code class="option">--no-role-passwords</code></span></dt><dd><p>
       Ne pas exporter les mots de passe des rôles. Lors de la restauration,
       les rôles auront un mot de passe vide et l'authentification par mot de
       passe échouera systématiquement tant qu'un mot de passe n'aura pas été défini.
       Puisque les valeurs des mots de passe ne sont pas nécessaires quand
       cette option est spécifiée, l'information sur le rôle est lue depuis le
       catalogue système <code class="structname">pg_roles</code> au lieu de
       <code class="structname">pg_authid</code>. Cette option est donc également utile
       si l'accès à <code class="structname">pg_authid</code> est restreint par
       certaines politiques de sécurité.
      </p></dd><dt><span class="term"><code class="option">--no-schema</code></span></dt><dd><p>
       Ne pas exporter le schéma (définitions des données).
      </p></dd><dt><span class="term"><code class="option">--no-security-labels</code></span></dt><dd><p>
       Ne pas exporter les labels de sécurité.
      </p></dd><dt><span class="term"><code class="option">--no-statistics</code></span></dt><dd><p>
       Ne pas exporter les statistiques. C'est le comportement par défaut.
      </p></dd><dt><span class="term"><code class="option">--no-subscriptions</code></span></dt><dd><p>
       Ne pas exporter les souscriptions.
      </p></dd><dt><span class="term"><code class="option">--no-sync</code></span></dt><dd><p>
       Par défaut, <code class="command">pg_dumpall</code> attend que tous les fichiers
       soient correctement écrits sur disque. Cette option permet à
       <code class="command">pg_dumpall</code> de rendre la main immédiatement, sans attendre,
       ce qui est plus rapide, mais peut entraîner une corruption de l'export
       en cas d'arrêt brutal du système d'exploitation.
       De manière générale, cette option est utile pour les tests, mais ne
       doit pas être utilisée dans un environnement de production.
      </p></dd><dt><span class="term"><code class="option">--no-table-access-method</code></span></dt><dd><p>
       Ne pas générer de commandes pour sélectionner les méthodes d'accès aux
       tables. Avec cette option, tous les objets seront créés avec la méthode
       d'accès aux tables par défaut lors de la restauration.
      </p></dd><dt><span class="term"><code class="option">--no-tablespaces</code></span></dt><dd><p>
       Ne pas générer de commandes pour créer des tablespaces, ni sélectionner
       de tablespace pour les objets. Avec cette option, tous les objets
       seront créés dans le tablespace par défaut durant la restauration.
      </p></dd><dt><span class="term"><code class="option">--no-toast-compression</code></span></dt><dd><p>
       N'émet pas de commandes pour définir les méthodes de compression
       des colonnes <acronym class="acronym">TOAST</acronym>. Avec cette option, toutes les
       colonnes seront restaurées avec les paramètres de compression par défaut.
      </p></dd><dt><span class="term"><code class="option">--no-unlogged-table-data</code></span></dt><dd><p>
       Ne pas exporter le contenu des tables non journalisées
       (<span class="quote">« <span class="quote">unlogged</span> »</span>). Cette option n'a aucun effet sur l'export des
       définitions de ces tables ; elle empêche uniquement l'export
       de leurs données.
      </p></dd><dt><span class="term"><code class="option">--on-conflict-do-nothing</code></span></dt><dd><p>
       Ajoute <code class="literal">ON CONFLICT DO NOTHING</code> aux commandes
       <code class="command">INSERT</code>. Cette option n'est valable que si
       <code class="option">--inserts</code> ou <code class="option">--column-inserts</code> est
       aussi indiquée.
      </p></dd><dt><span class="term"><code class="option">--quote-all-identifiers</code></span></dt><dd><p>
       Forcer la mise entre guillemets de tous les identifiants. Cette option
       est recommandée lorsqu'on exporte une base de données depuis un serveur
       dont la version majeure de <span class="productname">PostgreSQL</span> diffère
       de celle de <span class="application">pg_dumpall</span>, ou lorsque l'export
       est destiné à être rechargé dans une version majeure différente.
       Par défaut, <span class="application">pg_dumpall</span> ne met entre guillemets
       que les identifiants correspondants à des mots réservés dans sa propre
       version majeure. Cela peut parfois entraîner des problèmes de compatibilité
       avec des serveurs de versions différentes, dont la liste des mots
       réservés peut légèrement varier. L'utilisation de l'option
       <code class="option">--quote-all-identifiers</code> permet d'éviter ce type de problème,
       au prix d'un script d'export moins lisible.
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
       Exporter les données sous la forme de commandes
       <code class="command">INSERT</code> (au lieu de <code class="command">COPY</code>).
       Contrôle le nombre maximum de lignes par commande
       <code class="command">INSERT</code>. La valeur indiquée doit être strictement
       positive. Toute erreur lors du rechargement provoquera uniquement la
       perte des lignes faisant partie du <code class="command">INSERT</code>
       problématique, et non pas le contenu complet de la table.
      </p></dd><dt><span class="term"><code class="option">--statistics</code></span></dt><dd><p>
       Sauvegarde les statistiques de l'optimiseur.
      </p></dd><dt><span class="term"><code class="option">--statistics-only</code></span></dt><dd><p>
       Exporter uniquement les statistiques, sans le schéma (définitions des
       données) ni les données. Les statistiques de l'optimiseur pour les
       tables, vues matérialisées, tables distantes et index sont exportées.
      </p></dd><dt><span class="term"><code class="option">--sequence-data</code></span></dt><dd><p>
       Inclure les données des séquences dans l'export. C'est le comportement par
       défaut, sauf si <code class="option">--no-data</code>, <code class="option">--schema-only</code>
       ou <code class="option">--statistics-only</code> est spécifié.
      </p></dd><dt><span class="term"><code class="option">--use-set-session-authorization</code></span></dt><dd><p>
       Émettre des commandes SQL standard <code class="command">SET SESSION
       AUTHORIZATION</code> à la place de commandes <code class="command">ALTER
       OWNER</code> pour définir la propriété des objets. Ceci rend
       l'extraction davantage compatible avec les standards, mais, suivant
       l'historique des objets exportés, la restauration pourrait ne pas fonctionner
       correctement.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Afficher l'aide sur les arguments en ligne de commande de
       <span class="application">pg_dumpall</span>, puis quitter.
      </p></dd></dl></div><p>
  </p><p>
   Les options suivantes en ligne de commande contrôlent les paramètres de
   connexion à la base de données.

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-d <em class="replaceable"><code>connstr</code></em></code><br /></span><span class="term"><code class="option">--dbname=<em class="replaceable"><code>connstr</code></em></code></span></dt><dd><p>
       Indique les paramètres de connexion au serveur, sous la forme d'une
       <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="32.1.1. Chaînes de connexion">chaîne de connexion</a> ; ils
       prévaudront sur toute option en ligne de commande conflictuelle.
      </p><p>
       Cette option est appelée <code class="literal">--dbname</code> par cohérence avec
       les autres applications clientes. Toutefois, comme
       <span class="application">pg_dumpall</span> doit se connecter à plusieurs bases
       de données, le nom de la base indiqué dans la chaîne de connexion sera
       ignoré. Utilisez l'option <code class="literal">-l</code> pour spécifier le nom de
       la base à utiliser pour la connexion initiale, qui servira à exporter les
       objets globaux et à déterminer les bases de données à extraire.
      </p></dd><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>
       Indique le nom d'hôte de la machine sur laquelle le serveur de bases de
       données est en cours d'exécution. Si la valeur commence par une barre
       oblique (/), elle est interprétée comme le répertoire du socket de
       domaine Unix. Par défaut, la valeur est tirée de la variable
       d'environnement <code class="envar">PGHOST</code>, si elle est définie ;
       sinon, une connexion via socket de domaine Unix est tentée.
      </p></dd><dt><span class="term"><code class="option">-l <em class="replaceable"><code>dbname</code></em></code><br /></span><span class="term"><code class="option">--database=<em class="replaceable"><code>dbname</code></em></code></span></dt><dd><p>
       Spécifie le nom de la base de données à laquelle se connecter pour
       exporter les objets globaux et déterminer les bases de données à
       extraire. Si cette option n'est pas précisée, la base
       <code class="literal">postgres</code> sera utilisée et, si elle n'existe pas,
       <code class="literal">template1</code> sera utilisée.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Indique le port TCP ou le suffixe du fichier socket de domaine Unix local
       sur lequel le serveur écoute les connexions. La valeur par défaut est
       celle de la variable d'environnement <code class="envar">PGPORT</code>, si elle est
       définie. Dans le cas contraire, il s'agit de la valeur fournie à la
       compilation.
      </p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nomutilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nomutilisateur</code></em></code></span></dt><dd><p>
       Indique le nom d'utilisateur utilisé pour la connexion.
      </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne jamais demander de mot de passe. Si le serveur requiert une
       authentification par mot de passe et qu'aucun mot de passe n'est disponible
       par un autre moyen (par exemple via le fichier <code class="filename">.pgpass</code>),
       la tentative de connexion échouera. Cette option peut être utile dans les
       scripts ou les traitements de type batch, où aucun utilisateur
       n'est présent pour saisir un mot de passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">pg_dumpall</span> à demander un mot de passe
       avant la connexion à une base de données.
      </p><p>
       Cette option n'est jamais indispensable car
       <span class="application">pg_dumpall</span> demande automatiquement un mot de
       passe si le serveur exige une authentification par mot de passe.
       Néanmoins, <span class="application">pg_dumpall</span> perd une tentative de
       connexion pour tester si le serveur requiert un mot de passe. Dans
       certains cas, il est préférable d'ajouter l'option <code class="option">-W</code>
       pour éviter cette tentative de connexion supplémentaire.
      </p><p>
       Notez que le mot de passe sera demandé pour chaque base de données à
       exporter. Il est généralement préférable de configurer un fichier
       <code class="filename">~/.pgpass</code> plutôt que de saisir manuellement
       le mot de passe à chaque fois.
      </p></dd><dt><span class="term"><code class="option">--role=<em class="replaceable"><code>nomrole</code></em></code></span></dt><dd><p>
       Spécifie un rôle à utiliser pour réaliser l'export. Avec cette option,
       <span class="application">pg_dumpall</span> émet une commande <code class="command">SET
        ROLE</code> <em class="replaceable"><code>nomrole</code></em>
       après s'être connecté à la base. C'est utile quand l'utilisateur
       authentifié (indiqué par <code class="option">-U</code>) n'a pas les droits dont
       <span class="application">pg_dumpall</span> a besoin, mais peut basculer vers
       un rôle qui les a. Certaines installations ont une politique qui est
       contre se connecter directement en tant que superutilisateur, et
       l'utilisation de cette option permet que les exports soient faites
       sans violer cette politique.
      </p></dd></dl></div><p>
  </p></div>

## Environnement { id="id-1.9.4.15.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGOPTIONS</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
      Paramètres de connexion par défaut.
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
   diagnostic feront en fait référence à <span class="application">pg_dump</span>.
  </p><p>
   L'option <code class="option">--clean</code> peut être utile même si vous prévoyez de
   restaurer l'export dans une instance vide. Son utilisation autorise le script
   à supprimer puis recréer les bases de données système
   <code class="literal">postgres</code> et <code class="literal">template1</code>, garantissant
   ainsi qu'elles conservent les mêmes propriétés (par exemple la locale et
   l'encodage) que dans l'instance source. Sans cette option, ces bases
   conserveront leurs propriétés actuelles au niveau de la base, ainsi que tout
   contenu préexistant.
  </p><p>
   Quand l'option <code class="option">--statistics</code> est spécifiée,
   <code class="command">pg_dumpall</code> inclura la plupart des statistiques de l'optimiseur
   dans le fichier d'export généré. Cela n'inclut pas toutes les statistiques,
   telles que celles créées explicitement via <a class="xref" href="sql-createstatistics.html" title="CREATE STATISTICS"><span class="refentrytitle">CREATE STATISTICS</span></a>,
   les statistiques personnalisées ajoutées par une extension ou les statistiques
   d'activité.
   Il peut donc être utile d'exécuter <code class="command">ANALYZE</code> sur chaque base
   de données après la restauration d'un export afin de garantir des performances
   optimales. Vous pouvez également exécuter <code class="command">vacuumdb -a -z</code>
   pour analyser toutes les bases de données.
  </p><p>
   Il ne faut pas s'attendre à ce que le script d'export s'exécute sans aucune
   erreur. En particulier, comme le script exécutera une commande <code class="command">CREATE
    ROLE</code> pour chaque rôle présent dans l'instance d'origine, une erreur
   <span class="quote">« <span class="quote">role already exists</span> »</span> est inévitable pour le
   superutilisateur initial, sauf si l'instance de destination a été initialisée
   avec un nom différent pour ce dernier. Cette erreur est sans conséquence et
   peut être ignorée. L'utilisation de l'option <code class="option">--clean</code> risque
   également de générer d'autres messages d'erreur sans gravité concernant des
   objets inexistants. Vous pouvez minimiser ces erreurs en ajoutant l'option
   <code class="option">--if-exists</code>.
  </p><p>
   <span class="application">pg_dumpall</span> requiert que tous les tablespaces
   nécessaires existent avant la restauration. Dans le cas contraire, la
   création de la base échouera pour les bases situées en dehors de
   l'emplacement par défaut.
  </p><p>
   Il est généralement recommandé d'utiliser l'option <code class="option">-X</code>
   (<code class="option">--no-psqlrc</code>) lors de la restauration d'une base de données
   à partir d’un script <span class="application">pg_dumpall</span>, afin de garantir
   une restauration propre et d’éviter d’éventuels conflits avec une configuration
   personnalisée de <span class="application">psql</span>. Par ailleurs, comme un script
   <span class="application">pg_dumpall</span> peut inclure des méta-commandes
   <span class="application">psql</span>, il pourrait être incompatible avec des
   outils clients autres que <span class="application">psql</span>.
  </p></div>

## Exemples { id="APP-PG-DUMPALL-EX" }

<div class="pgContent"><p>
   Pour exporter toutes les bases de données :

   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_dumpall &gt; db.out</code></strong>
   </pre><p>
  </p><p>
   Pour restaurer les bases de données à partir de ce fichier, vous pouvez
   utiliser :
   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>psql -X -f db.out postgres</code></strong>
   </pre><p>
   Il n'est pas important de se connecter à une base spécifique ici, car le
   script généré par <span class="application">pg_dumpall</span> contient les
   commandes nécessaires pour créer et se connecter aux bases de données
   exportées. Une exception existe si vous avez utilisé l'option
   <code class="option">--clean</code> : vous devez alors vous connecter d'abord
   à la base <code class="literal">postgres</code> ; le script tentera de supprimer
   les autres bases immédiatement, ce qui échouera pour la base à laquelle
   vous êtes connecté.
  </p></div>

## Voir aussi { id="id-1.9.4.15.10" }

<div class="pgContent"><p>
   Consultez <a class="xref" href="app-pgdump.html" title="pg_dump"><span class="refentrytitle"><span class="application">pg_dump</span></span></a> pour plus de détails sur les erreurs
   susceptibles de se produire.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-pgdump.html" title="pg_dump"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_dump</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-pg-dumpall.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pg-isready.html" title="pg_isready">pg_isready <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/app-pg-dumpall.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/pg_dumpall.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
