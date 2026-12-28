---
title: "pg_restore"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_restore</span></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/app-pgrestore.html">17</a> / <a href="../16/app-pgrestore.html">16</a> / <a href="../15/app-pgrestore.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-pgrecvlogical.html" title="pg_recvlogical"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_recvlogical</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-pgrestore.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgverifybackup.html" title="pg_verifybackup">pg_verifybackup <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-PGRESTORE"></a><div class="titlepage"></div><a id="id-1.9.4.19.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_restore</span></span>

<div class="pgContent"><p>pg_restore — 
   restaure des bases de données <span class="productname">PostgreSQL</span> à partir
   d'archives créées par <span class="application">pg_dump</span>
  </p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.19.4.1"><code class="command">pg_restore</code> [<em class="replaceable"><code>option_connexion</code></em>...] [<em class="replaceable"><code>option</code></em>...] [<em class="replaceable"><code>nom_fichier</code></em>]</p></div></div>

## Description { id="APP-PGRESTORE-DESCRIPTION" }

<div class="pgContent"><p>
   <span class="application">pg_restore</span> est un outil permettant de restaurer une base
   de données <span class="productname">PostgreSQL</span> à partir
   d'une archive créée par <a class="xref" href="app-pgdump.html" title="pg_dump"><span class="refentrytitle"><span class="application">pg_dump</span></span></a>. Il
   exécute les instructions nécessaires pour reconstruire la base de données
   dans
   l'état où elle se trouvait lors de l'export. Les fichiers d'archive
   permettent aussi à <span class="application">pg_restore</span> d'être sélectif
   sur ce qui est restauré ou même de réordonner les éléments à restaurer. Les
   fichiers d'archive sont conçus pour être portables entre les architectures.
  </p><p>
   <span class="application">pg_restore</span> peut fonctionner selon deux modes. Si un
   nom de base de données est spécifié, <span class="application">pg_restore</span>
   se connecte à cette base et restaure directement le contenu de l'archive
   dans celle-ci.
   Sinon, un script contenant
   les commandes SQL nécessaires à la reconstruction de la base de données ou de
   l'instance est généré, puis écrit dans un fichier ou envoyé vers la sortie
   standard. Ce script est équivalent au format texte brut produit par
   <span class="application">pg_dump</span>.
   Certaines des options contrôlant la sortie sont donc similaires à celles de
   <span class="application">pg_dump</span>.
  </p><p>
   Évidemment, <span class="application">pg_restore</span> ne peut pas restaurer des
   informations qui ne sont pas présentes dans le fichier d'archive.
   Par exemple, si l'archive a été créée avec l'option
   <span class="quote">« <span class="quote">export des données sous forme de commandes
    <code class="command">INSERT</code></span> »</span>, alors <span class="application">pg_restore</span>
   ne pourra pas charger les données en utilisant des instructions
   <code class="command">COPY</code>.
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

## Options { id="APP-PGRESTORE-OPTIONS" }

<div class="pgContent"><p>
   <span class="application">pg_restore</span> accepte les options en ligne de commande
   suivantes.

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_fichier</code></em></span></dt><dd><p>
       Spécifie l'emplacement du fichier d'archive (ou du répertoire pour une
       archive au format « directory ») à restaurer. S'il n'est pas spécifié,
       l'entrée standard est utilisée.
      </p></dd><dt><span class="term"><code class="option">-a</code><br /></span><span class="term"><code class="option">--data-only</code></span></dt><dd><p>
       Restaure seulement les données, pas les schémas (définitions des
       données) ou les statistiques. Les données des tables, les Large Objects,
       et les valeurs des séquences sont restaurées si elles sont présentes
       dans l'archive.
      </p><p>
       Cette option est similaire à <code class="option">--section=data</code> mais, pour
       des raisons historiques, elle n'est pas identique.
      </p></dd><dt><span class="term"><code class="option">-c</code><br /></span><span class="term"><code class="option">--clean</code></span></dt><dd><p>
       Avant de restaurer les objets de la base, lance des commandes SQL
       <code class="command">DROP</code> pour supprimer tous les objets à restaurer.
       Cette option est utile pour surcharger une base existante. Si un
       des objets n'existe pas dans la base de destination, des messages
       d'erreurs, à ignorer, seront renvoyées sauf si l'option
       <code class="option">--if-exists</code> est aussi indiquée.
      </p></dd><dt><span class="term"><code class="option">-C</code><br /></span><span class="term"><code class="option">--create</code></span></dt><dd><p>
       Crée la base de données avant de la restaurer. Si l'option
       <code class="option">--clean</code> est aussi indiquée, supprime puis crée de
       nouveau la base de données cible avant de s'y connecter.
      </p><p>
       Avec l'option <code class="option">--create</code>, <span class="application">pg_restore</span>
       restaure également le commentaire associé à la base de données, s'il a été
       défini, ainsi que toutes les variables de configuration spécifiques à cette
       base. Cela inclut notamment toutes les commandes <code class="command">ALTER DATABASE ...
        SET ...</code> et <code class="command">ALTER ROLE ... IN DATABASE ... SET
        ...</code> qui se réfèrent à cette base. Les droits d'accès (ACL) sur la base
       elle-même sont également restaurés, sauf si l'option <code class="option">--no-acl</code> est
       spécifiée.
      </p><p>
       Quand cette option est utilisée, la base de données indiquée avec
       <code class="option">-d</code> est utilisée uniquement pour exécuter les commandes
       <code class="command">DROP DATABASE</code> et <code class="command">CREATE DATABASE</code> initiales.
       Toutes les données sont restaurées dans la base dont le nom est indiqué
       dans l'archive.
      </p></dd><dt><span class="term"><code class="option">-d <em class="replaceable"><code>nom_base</code></em></code><br /></span><span class="term"><code class="option">--dbname=<em class="replaceable"><code>nom_base</code></em></code></span></dt><dd><p>
       Se connecte à la base de données <em class="replaceable"><code>nom_base</code></em> et restaure directement dans
       la base de données. Ce nom de base peut être remplacé par une <a class="link" href="libpq-connect.html#LIBPQ-CONNSTRING" title="32.1.1. Chaînes de connexion">chaîne de connexion</a>. Dans ce cas, les
       paramètres de la chaîne de connexion surchargeront toutes les options
       en ligne de commande conflictuelles.
      </p></dd><dt><span class="term"><code class="option">-e</code><br /></span><span class="term"><code class="option">--exit-on-error</code></span></dt><dd><p>
       Quitte si une erreur est rencontrée lors de l'envoi des commandes SQL à
       la base de données. La valeur par défaut est de continuer et d'afficher
       le nombre d'erreurs à la fin de la restauration.
      </p></dd><dt><span class="term"><code class="option">-f <em class="replaceable"><code>nom_fichier</code></em></code><br /></span><span class="term"><code class="option">--file=<em class="replaceable"><code>filename</code></em></code></span></dt><dd><p>
       Spécifie le fichier en sortie pour le script généré ou pour la liste
       lorsqu'elle est utilisée avec <code class="option">-l</code>. Utilisez
       <code class="literal">-</code> pour <span class="systemitem">stdout</span>.
      </p></dd><dt><span class="term"><code class="option">-F <em class="replaceable"><code>format</code></em></code><br /></span><span class="term"><code class="option">--format=<em class="replaceable"><code>format</code></em></code></span></dt><dd><p>
       Spécifie le format de l'archive. Il n'est pas nécessaire de le
       spécifier car <span class="application">pg_restore</span> détermine le format
       automatiquement. Si spécifié, il peut s'agir de l'une des valeurs suivantes :

       </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">c</code><br /></span><span class="term"><code class="literal">custom</code></span></dt><dd><p>
           L'archive est dans le format personnalisé de
           <span class="application">pg_dump</span>.
          </p></dd><dt><span class="term"><code class="literal">d</code><br /></span><span class="term"><code class="literal">directory</code></span></dt><dd><p>
           L'archive est un répertoire
           (<span class="foreignphrase"><em class="foreignphrase">directory</em></span>).
          </p></dd><dt><span class="term"><code class="literal">t</code><br /></span><span class="term"><code class="literal">tar</code></span></dt><dd><p>
           L'archive est une archive <code class="command">tar</code>.
          </p></dd></dl></div><p>
      </p></dd><dt><span class="term"><code class="option">-I <em class="replaceable"><code>index</code></em></code><br /></span><span class="term"><code class="option">--index=<em class="replaceable"><code>index</code></em></code></span></dt><dd><p>
       Restaure uniquement la définition des index mentionnés. Plusieurs index
       peuvent être spécifiés en utilisant autant de fois l'option
       <code class="option">-I</code>.
      </p></dd><dt><span class="term"><code class="option">-j <em class="replaceable"><code>nombre-de-jobs</code></em></code><br /></span><span class="term"><code class="option">--jobs=<em class="replaceable"><code>nombre-de-jobs</code></em></code></span></dt><dd><p>
       Exécute les parties les plus consommatrices en temps de
       <span class="application">pg_restore</span>  --  celles des chargements de
       données, créations d'index et créations de contraintes  --  en
       parallèle, utilisant jusqu'à <em class="replaceable"><code>nombre-de-jobs</code></em> sessions parallèles.
       Cette option peut réduire de beaucoup le temps pour restaurer une
       grosse base de données pour un serveur fonctionnant sur une machine
       multi-processeur. Cette option est ignorée lorsqu'un script est généré
       au lieu d'établir une connexion directe avec un serveur de bases de
       données.
      </p><p>
       Chaque job est un processus ou un thread, suivant le système
       d'exploitation, et utilise une connexion séparée au serveur.
      </p><p>
       La valeur optimale pour cette option dépend de la configuration
       matérielle du serveur, du client et du réseau. Les facteurs incluent le
       nombre de cœurs CPU et la configuration disque. Une bonne valeur de
       départ est le nombre de cœurs CPU du serveur, mais une valeur
       plus grande peut mener à des temps de restauration encore
       meilleurs dans de nombreux cas. Bien sûr, les valeurs trop hautes
       apporteront de moins bonnes performances.
      </p><p>
       Seuls les formats d'archive personnalisé et répertoire sont supportés
       avec cette option. Le fichier en entrée doit être un fichier ou un
       répertoire classique (et non, par exemple, un « pipe » ou l'entrée standard).
       De plus, plusieurs jobs ne peuvent pas être utilisés conjointement avec
       l'option <code class="option">--single-transaction</code>.
      </p></dd><dt><span class="term"><code class="option">-l</code><br /></span><span class="term"><code class="option">--list</code></span></dt><dd><p>
       Liste le contenu de l'archive. Le résultat de cette opération peut être
       utilisé en entrée de l'option <code class="option">-L</code>. Notez que, si vous
       utilisez des options de filtre telles que <code class="option">-n</code> ou
       <code class="option">-t</code> avec l'option <code class="option">-l</code>, elles
       restreignent les éléments listés.
      </p></dd><dt><span class="term"><code class="option">-L <em class="replaceable"><code>fichier_liste</code></em></code><br /></span><span class="term"><code class="option">--use-list=<em class="replaceable"><code>fichier_liste</code></em></code></span></dt><dd><p>
       Ne restaure que les éléments présents dans le fichier
       <em class="replaceable"><code>fichier_liste</code></em>, et les
       restaure dans l'ordre où ils apparaissent dans ce fichier. Notez que si
       des options de filtre telles que <code class="option">-n</code> ou
       <code class="option">-t</code> sont utilisées avec <code class="option">-L</code>, elles
       restreindront encore davantage les éléments restaurés.
      </p><p>
       <em class="replaceable"><code>fichier_liste</code></em> est
       normalement créé en éditant la sortie d'une précédente opération
       <code class="option">-l</code>. Les lignes peuvent être déplacées ou supprimées,
       et peuvent aussi être mises en commentaire en ajoutant un point-virgule
       (<code class="literal">;</code>) au début de la ligne. Voir ci-dessous pour des
       exemples.
      </p></dd><dt><span class="term"><code class="option">-n <em class="replaceable"><code>nom_schema</code></em></code><br /></span><span class="term"><code class="option">--schema=<em class="replaceable"><code>nom_schema</code></em></code></span></dt><dd><p>
       Restaure seulement les objets qui sont dans le schéma mentionné. Plusieurs
       schémas peuvent être spécifiés en utilisant autant de fois l'option
       <code class="option">-n</code>. Elle peut être combinée avec l'option
       <code class="option">-t</code> pour ne restaurer qu'une seule table.
      </p></dd><dt><span class="term"><code class="option">-N <em class="replaceable"><code>nom_schema</code></em></code><br /></span><span class="term"><code class="option">--exclude-schema=<em class="replaceable"><code>nom_schema</code></em></code></span></dt><dd><p>
       Ne pas restaurer les objets qui sont dans le schéma mentionné. Plusieurs
       schémas à exclure peuvent être spécifiés en utilisant autant de fois
       l'option <code class="option">-N</code>.
      </p><p>
       Lorsqu'à la fois <code class="option">-n</code> et <code class="option">-N</code> sont spécifiés
       pour le même nom de schéma, c'est l'option <code class="option">-N</code> qui prévaut
       et le schéma est exclu.
      </p></dd><dt><span class="term"><code class="option">-O</code><br /></span><span class="term"><code class="option">--no-owner</code></span></dt><dd><p>
       Ne génère pas les commandes permettant d'attribuer les objets restaurés
       à leur propriétaire d'origine. Par défaut,
       <span class="application">pg_restore</span> génère des instructions
       <code class="command">ALTER OWNER</code> ou <code class="command">SET SESSION
        AUTHORIZATION</code> pour rétablir le propriétaire des éléments du
       schéma créés. Ces instructions échoueront sauf si la connexion initiale à
       la base de données est effectuée par un superutilisateur (ou par le même
       utilisateur que le propriétaire de tous les objets dans le script). Avec
       <code class="option">-O</code>, n'importe quel nom d'utilisateur peut être utilisé
       pour la connexion initiale, et cet utilisateur deviendra propriétaire de
       tous les objets créés.
      </p></dd><dt><span class="term"><code class="option">-P <em class="replaceable"><code>nom_fonction(argtype [,
        ...])</code></em></code><br /></span><span class="term"><code class="option">--function=<em class="replaceable"><code>nom_fonction(argtype [,
        ...])</code></em></code></span></dt><dd><p>
       Restaure seulement la fonction mentionnée. Veillez à orthographier le nom
       de la fonction et ses arguments exactement comme ils apparaissent dans
       la table des matières de l'export. Plusieurs fonctions peuvent
       être spécifiées en utilisant autant de fois l'option <code class="option">-P</code>.
       <code class="option">-P</code>.
      </p></dd><dt><span class="term"><code class="option">-r</code><br /></span><span class="term"><code class="option">--no-reconnect</code></span></dt><dd><p>
       Cette option est obsolète mais est toujours acceptée pour des raisons
       de compatibilité ascendante.
      </p></dd><dt><span class="term"><code class="option">-s</code><br /></span><span class="term"><code class="option">--schema-only</code></span></dt><dd><p>
       Restaure seulement le schéma (autrement dit, la définition des
       données), mais pas les données, à condition que cette définition soit
       présente dans l'archive.
      </p><p>
       Cette option ne peut pas être utilisée avec <code class="option">--data-only</code>
       ou <code class="option">--statistics-only</code>. Elle est
       similaire, mais pas identique (pour des raisons historiques), à
       <code class="option">--section=pre-data --section=post-data --no-statistics</code>.
      </p><p>
       (Ne pas la confondre avec l'option <code class="option">--schema</code> qui
       utilise le mot <span class="quote">« <span class="quote">schema</span> »</span> dans un contexte différent.)
      </p></dd><dt><span class="term"><code class="option">-S <em class="replaceable"><code>nom_utilisateur</code></em></code><br /></span><span class="term"><code class="option">--superuser=<em class="replaceable"><code>nom_utilisateur</code></em></code></span></dt><dd><p>
       Spécifie le nom d'utilisateur du superutilisateur à utiliser pour
       désactiver les triggers. Ceci est seulement nécessaire si
       <code class="option">--disable-triggers</code> est utilisé.
      </p></dd><dt><span class="term"><code class="option">-t <em class="replaceable"><code>table</code></em></code><br /></span><span class="term"><code class="option">--table=<em class="replaceable"><code>table</code></em></code></span></dt><dd><p>
       Restaure la définition et/ou les données de la table mentionnée uniquement.
       Dans ce contexte, <span class="quote">« <span class="quote">table</span> »</span> inclut les vues, les vues
       matérialisées, les séquences et les tables distantes. Plusieurs tables
       peuvent être sélectionnées en utilisant autant de fois l'option
       <code class="option">-t</code>. Cette option peut être combinée avec l'option
       <code class="option">-n</code> pour sélectionner des tables d'un schéma particulier.
      </p><div class="note"><h3 class="title">Note</h3><p>
        Lorsqu'on utilise l'option <code class="option">-t</code>,
        <span class="application">pg_restore</span> ne tente pas de restaurer les
        autres objets de la base de données dont la ou les tables sélectionnées
        pourraient dépendre. Par conséquent, il n'y a aucune garantie qu'une
        restauration d'une table spécifique dans une base vide réussira.
        </p></div><div class="note"><h3 class="title">Note</h3><p>
        Cette option ne se comporte pas de la même façon que l'option
        <code class="option">-t</code> de <span class="application">pg_dump</span>. Il n'existe
        actuellement aucun support pour la recherche avec des jokers dans
        <span class="application">pg_restore</span>, ni la possibilité d'inclure un nom
        de schéma dans <code class="option">-t</code>. De plus, tandis que l'option
        <code class="option">-t</code> de <span class="application">pg_dump</span> exporte également
        les objets dépendants (comme les index) des tables sélectionnées, celle de
        <span class="application">pg_restore</span> n'inclut pas ces objets.
       </p></div><div class="note"><h3 class="title">Note</h3><p>
        Dans les versions de <span class="productname">PostgreSQL</span> antérieures
        à la 9.6, cette option ne correspondait qu'aux tables, et non aux
        autres types de relations.
       </p></div></dd><dt><span class="term"><code class="option">-T <em class="replaceable"><code>trigger</code></em></code><br /></span><span class="term"><code class="option">--trigger=<em class="replaceable"><code>trigger</code></em></code></span></dt><dd><p>
       Restaure uniquement le trigger mentionné. Plusieurs triggers peuvent être
       spécifiés en utilisant autant de fois l'option <code class="option">-T</code>.
      </p></dd><dt><span class="term"><code class="option">-v</code><br /></span><span class="term"><code class="option">--verbose</code></span></dt><dd><p>
       Spécifie le mode verbeux. Ceci aura pour conséquence que
       <span class="application">pg_restore</span> affichera des commentaires
       détaillés sur les objets, ainsi que les heures de début et de fin dans
       le fichier en sortie, et des messages de progression sur la sortie des
       erreurs. Répéter cette option cause l'apparition de messages
       de débogage supplémentaires sur la sortie des erreurs.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">pg_restore</span>, puis
       quitte.
      </p></dd><dt><span class="term"><code class="option">-x</code><br /></span><span class="term"><code class="option">--no-privileges</code><br /></span><span class="term"><code class="option">--no-acl</code></span></dt><dd><p>
       Empêche la restauration des droits d'accès (commandes grant/revoke).
      </p></dd><dt><span class="term"><code class="option">-1</code><br /></span><span class="term"><code class="option">--single-transaction</code></span></dt><dd><p>
       Exécute la restauration en une seule transaction (autrement dit, toutes
       les commandes de restauration sont placées entre un
       <code class="command">BEGIN</code> et un <code class="command">COMMIT</code>). Ceci assure à
       l'utilisateur que soit toutes les commandes réussissent, soit aucun
       changement n'est appliqué. Cette option implique
       <code class="option">--exit-on-error</code>.
      </p></dd><dt><span class="term"><code class="option">--disable-triggers</code></span></dt><dd><p>
       Cette option n'est pertinente que lors d'une restauration sans schéma.
       Elle demande à <span class="application">pg_restore</span> d'exécuter
       des commandes pour désactiver temporairement les triggers sur les
       tables cibles pendant que les données sont rechargées. Utilisez ceci si
       vous avez des vérifications d'intégrité référentielle sur les tables
       que vous ne voulez pas appeler lors du rechargement des données.
      </p><p>
       Actuellement, les commandes émises pour
       <code class="option">--disable-triggers</code> doivent être exécutées par un
       superutilisateur. Donc, vous devriez aussi spécifier un nom de
       superutilisateur avec <code class="option">-S</code> ou, de préférence, lancer
       <span class="application">pg_restore</span> en tant que superutilisateur
       <span class="productname">PostgreSQL</span>.
      </p></dd><dt><span class="term"><code class="option">--enable-row-security</code></span></dt><dd><p>
       Cette option n'est pertinente que lors de la restauration du contenu d'une
       table disposant de la sécurité au niveau ligne (RLS). Par défaut,
       <span class="application">pg_restore</span> configurera <a class="xref" href="runtime-config-client.html#GUC-ROW-SECURITY">row_security</a> à off, pour s'assurer que toutes les
       données sont restaurées dans la table. Si l'utilisateur n'a pas les
       droits nécessaires pour contourner la sécurité au niveau ligne, alors
       une erreur est levée. Ce paramètre demande à
       <span class="application">pg_restore</span> de configurer <a class="xref" href="runtime-config-client.html#GUC-ROW-SECURITY">row_security</a> à on, permettant à l'utilisateur d'essayer
       de restaurer le contenu de la table avec la sécurité au niveau ligne
       activée. Ceci pourrait échouer si l'utilisateur n'a pas le droit
       d'insérer des lignes dans la table.
      </p><p>
       Notez que cette option requiert aussi actuellement que la sauvegarde
       soit au format <code class="command">INSERT</code> car <code class="command">COPY
        FROM</code> n'est pas supportée par la sécurité au niveau ligne.
      </p></dd><dt><span class="term"><code class="option">--filter=<em class="replaceable"><code>filename</code></em></code></span></dt><dd><p>
        Spécifie un nom de fichier à partir duquel lire les motifs des objets
        à exclure ou à inclure lors de la restauration. Les motifs sont interprétés
        selon les mêmes règles que
        <code class="option">-n</code>/<code class="option">--schema</code> pour inclure les objets
        dans les schémas,
        <code class="option">-N</code>/<code class="option">--exclude-schema</code> pour exclure
        les objets dans les schémas,
        <code class="option">-P</code>/<code class="option">--function</code> pour restaurer les
        fonctions mentionnées, <code class="option">-I</code>/<code class="option">--index</code> pour
        restaurer les index mentionnés,
        <code class="option">-t</code>/<code class="option">--table</code> pour restaurer les
        tables mentionnées ou <code class="option">-T</code>/<code class="option">--trigger</code> pour
        restaurer les triggers. Pour lire depuis
        <code class="literal">STDIN</code>, utilisez <code class="filename">-</code> comme nom
        de fichier. L'option <code class="option">--filter</code> peut être utilisée en
        même temps que les options listées ci-dessus pour inclure ou exclure
        des objets, et peut aussi être spécifiée plusieurs fois pour utiliser
        plusieurs fichiers de filtres.
       </p><p>
        Le fichier liste un motif de base de données par ligne en respectant le
        format suivant :
</p><pre class="synopsis">
{ include | exclude } { function | index | schema | table | trigger } <em class="replaceable"><code>MOTIF</code></em>
</pre><p>
       </p><p>
        Le premier mot clé indique si les objets correspondant au motif
        doivent être inclus ou exclus. Le deuxième mot clé précise le
        type d'objet à filtrer à l'aide du motif :
        </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
           <code class="literal">function</code> : fonctions, fonctionne comme
           l'option <code class="option">-P</code>/<code class="option">--function</code>. Ce
           mot clé peut seulement être utilisé avec le mot clé
           <code class="literal">include</code>.
          </p></li><li class="listitem"><p>
           <code class="literal">index</code> : index, fonctionne comme l'option
           <code class="option">-I</code>/<code class="option">--indexes</code>. Ce mot clé peut
           seulement être utilisé avec le mot clé <code class="literal">include</code>.
          </p></li><li class="listitem"><p>
           <code class="literal">schema</code> : schémas, fonctionne comme les
           options <code class="option">-n</code>/<code class="option">--schema</code> et
           <code class="option">-N</code>/<code class="option">--exclude-schema</code>.
          </p></li><li class="listitem"><p>
           <code class="literal">table</code> : tables, fonctionne comme l'option
           <code class="option">-t</code>/<code class="option">--table</code>. Ce mot clé peut
           seulement être utilisé avec le mot clé <code class="literal">include</code>.
          </p></li><li class="listitem"><p>
           <code class="literal">trigger</code> : triggers, fonctionne comme
           l'option <code class="option">-T</code>/<code class="option">--trigger</code>. Ce mot
           clé peut seulement être utilisé avec le mot clé
           <code class="literal">include</code>.
          </p></li></ul></div><p>
       </p><p>
        Les lignes commençant avec <code class="literal">#</code> sont considérées
        comme des commentaires et, de ce fait, sont ignorées. Les
        commentaires peuvent aussi être placés à la suite d'une ligne de motif
        d'objet. Les lignes vides sont elles-aussi ignorées. Voir
        <a class="xref" href="app-psql.html#APP-PSQL-PATTERNS" title="Motifs">Motifs</a> pour savoir comment réaliser
        l'échappement dans les motifs.
       </p></dd><dt><span class="term"><code class="option">--if-exists</code></span></dt><dd><p>
       Utilise des commandes <code class="literal">DROP ... IF EXISTS</code> pour
       supprimer des objets dans le mode <code class="option">--clean</code>. Cela
       permet de supprimer les erreurs <span class="quote">« <span class="quote">does not exist</span> »</span> qui
       seraient sinon renvoyées. Cette option n'est pas valide sauf si
       <code class="option">--clean</code> est aussi spécifiée.
      </p></dd><dt><span class="term"><code class="option">--no-comments</code></span></dt><dd><p>
       Ne génère pas les commandes pour restaurer les commentaires, même si
       l'archive en contient.
      </p></dd><dt><span class="term"><code class="option">--no-data</code></span></dt><dd><p>
       Ne génère pas les commandes pour restaurer les données, même si l'archive
       en contient.
      </p></dd><dt><span class="term"><code class="option">--no-data-for-failed-tables</code></span></dt><dd><p>
       Par défaut, les données de la table sont restaurées même si la commande
       de création de cette table a échoué (par exemple parce qu'elle existe
       déjà). Avec cette option, les données de cette table seront ignorées.
       Ce comportement est utile si la base cible contient déjà des données
       pour cette table. Par exemple, les tables supplémentaires des
       extensions de <span class="productname">PostgreSQL</span> comme
       <span class="productname">PostGIS</span> pourraient avoir déjà été créées et
       remplies sur la base cible ; indiquer cette option empêche l'ajout
       de données dupliquées ou obsolètes.
      </p><p>
       Cette option est seulement efficace lors de la restauration directe
       d'une base, pas lors de la réalisation d'une sortie de script SQL.
      </p></dd><dt><span class="term"><code class="option">--no-policies</code></span></dt><dd><p>
       Ne génère pas les commandes pour restaurer les politiques de sécurité
       au niveau ligne, même si l'archive en contient.
      </p></dd><dt><span class="term"><code class="option">--no-publications</code></span></dt><dd><p>
       Ne génère pas les commandes pour restaurer les publications,
       même si l'archive en contient.
      </p></dd><dt><span class="term"><code class="option">--no-schema</code></span></dt><dd><p>
       Ne génère pas les commandes pour restaurer le schéma (définitions des données),
       même si l'archive en contient.
      </p></dd><dt><span class="term"><code class="option">--no-security-labels</code></span></dt><dd><p>
       Ne génère pas les commandes pour restaurer les labels de sécurité,
       même si l'archive en contient.
      </p></dd><dt><span class="term"><code class="option">--no-statistics</code></span></dt><dd><p>
       Ne génère pas les commandes pour restaurer les statistiques,
       même si l'archive en contient.
      </p></dd><dt><span class="term"><code class="option">--no-subscriptions</code></span></dt><dd><p>
       Ne génère pas les commandes pour restaurer les souscriptions, même si
       l'archive en contient.
      </p></dd><dt><span class="term"><code class="option">--no-table-access-method</code></span></dt><dd><p>
       Ne génère pas les commandes pour sélectionner les méthodes d'accès aux
       tables. Avec cette option, tous les objets seront créés avec la méthode
       d'accès aux tables par défaut lors de la restauration.
      </p></dd><dt><span class="term"><code class="option">--no-tablespaces</code></span></dt><dd><p>
       Ne sélectionne pas les tablespaces. Avec cette option, tous les objets
       seront créés dans le tablespace par défaut lors de la restauration.
      </p></dd><dt><span class="term"><code class="option">--restrict-key=<em class="replaceable"><code>restrict_key</code></em></code></span></dt><dd><p>
       Utilise la chaîne fournie comme clé de <code class="command">\restrict</code> dans
       <span class="application">psql</span> dans la sortie de la sauvegarde. Cela
       peut seulement être indiqué pour les sauvegardes textes, autrement dit
       quand l'option <code class="option">--file</code> est utilisée. Si aucune clé de
       restriction n'est indiquée, <span class="application">pg_restore</span> en
       générera une aléatoirement si nécessaire. Les clés doivent contenir
       uniquement des caractères alphanumériques.
      </p><p>
       Cette option a principalement pour but des tests et d'autres scénarios
       nécessitant une sortie répétable (par exemple pour comparer les fichiers
       de sauvegarde). Ce n'est pas recommandé pour une utilisation standard, car
       un serveur malicieux avec une connaissance de la clé pourrait injecter un
       code arbitraire qui sera exécuté sur la machine qui lance
       <span class="application">psql</span> avec la sauvegarde en sortie.
      </p></dd><dt><span class="term"><code class="option">--section=<em class="replaceable"><code>nom_section</code></em></code></span></dt><dd><p>
       Restaure seulement la section mentionnée. Le nom de la section peut être
       <code class="option">pre-data</code>, <code class="option">data</code> ou
       <code class="option">post-data</code>. Cette option peut être spécifiée plus d'une
       fois pour sélectionner plusieurs sections. La valeur par défaut est
       toutes les sections.
      </p><p>
       La section data contient toutes les données des tables ainsi que la
       définition des Large Objects. Les éléments post-data consistent en la
       définition des index, triggers, règles et contraintes (autres que les
       contraintes de vérification). Les éléments pre-data consistent en tous
       les autres éléments de définition.
      </p></dd><dt><span class="term"><code class="option">--statistics</code></span></dt><dd><p>
       Exporte les commandes pour restaurer les statistiques, si l'archive
       les contient. C'est la valeur par défaut.
      </p></dd><dt><span class="term"><code class="option">--statistics-only</code></span></dt><dd><p>
       Restaure uniquement les statistiques, sans le schéma (définitions des données) ni les données.
      </p></dd><dt><span class="term"><code class="option">--strict-names</code></span></dt><dd><p>
       Requiert que chaque qualificateur de schéma (<code class="option">-n</code> /
       <code class="option">--schema</code>) et table (<code class="option">-t</code> /
       <code class="option">--table</code>) corresponde à au moins un schéma ou une table
       présent dans le fichier à restaurer.
      </p></dd><dt><span class="term"><code class="option">--transaction-size=<em class="replaceable"><code>N</code></em></code></span></dt><dd><p>
       Exécute la restauration sous forme d'une série de transactions, chacune
       traitant jusqu'à <em class="replaceable"><code>N</code></em>
       objets de la base de données. Cette option implique
       <code class="option">--exit-on-error</code>.
      </p><p>
       <code class="option">--transaction-size</code> propose un choix intermédiaire
       entre le comportement par défaut (une transaction par commande SQL) et
       l'option <code class="option">-1</code>/<code class="option">--single-transaction</code>
       (une seule transaction pour tous les objets restaurés). Alors que
       <code class="option">--single-transaction</code> a la surcharge la moins
       importante, cela pourrait se révéler peu pratique pour les grosses
       bases de données du fait du verrou pris par la transaction sur chaque
       objet restauré, risquant d'épuiser tout l'espace mémoire du serveur
       disponible pour les verrous. Utiliser <code class="option">--transaction-size</code>
       avec une taille de quelques milliers d'objets offre quasiment les
       mêmes avantages en termes de performance tout en limitant la quantité de
       mémoire nécessaire pour les verrous.
      </p></dd><dt><span class="term"><code class="option">--use-set-session-authorization</code></span></dt><dd><p>
       Génère des commandes <code class="command">SET SESSION AUTHORIZATION</code> conformes
       au standard SQL au lieu des commandes <code class="command">ALTER OWNER</code>
       pour définir le propriétaire des objets. Cela rend l'export
       plus conforme aux standards, mais selon l'historique des objets contenus
       dans l'archive, la restauration pourrait ne pas s'effectuer correctement.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">pg_restore</span>, puis quitte.
      </p></dd></dl></div><p>
  </p><p>
   <span class="application">pg_restore</span> accepte également les arguments
   en ligne de commande suivants pour les paramètres de connexion :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>
       Spécifie le nom d'hôte de la machine sur laquelle le serveur de bases de
       données est en cours d'exécution. Si la valeur commence par une barre
       oblique (/), elle est interprétée comme le répertoire du socket de
       domaine Unix. Par défaut, la valeur est tirée de la variable
       d'environnement <code class="envar">PGHOST</code>, si elle est définie ;
       sinon, une connexion via socket de domaine Unix est tentée.
      </p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>
       Spécifie le port TCP ou l'extension du fichier socket de domaine Unix
       sur lequel le serveur écoute les connexions. La valeur par défaut est
       celle de la variable d'environnement <code class="envar">PGPORT</code>, si elle est
       définie. Dans le cas contraire, il s'agit de la valeur fournie à la
       compilation.
      </p></dd><dt><span class="term"><code class="option">-U
       <em class="replaceable"><code>nom_utilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nom_utilisateur</code></em></code></span></dt><dd><p>
       Spécifie le nom d'utilisateur utilisé pour la connexion.
      </p></dd><dt><span class="term"><code class="option">-w</code><br /></span><span class="term"><code class="option">--no-password</code></span></dt><dd><p>
       Ne jamais demander de mot de passe. Si le serveur requiert une
       authentification par mot de passe et qu'aucun mot de passe n'est disponible
       par un autre moyen (par exemple via le fichier <code class="filename">.pgpass</code>),
       la tentative de connexion échouera. Cette option peut être utile dans les
       scripts ou les traitements de type batch, où aucun utilisateur
       n'est présent pour saisir un mot de passe.
      </p></dd><dt><span class="term"><code class="option">-W</code><br /></span><span class="term"><code class="option">--password</code></span></dt><dd><p>
       Force <span class="application">pg_restore</span> à demander un mot de passe
       avant la connexion à une base de données.
      </p><p>
       Cette option n'est jamais indispensable car
       <span class="application">pg_restore</span> demande automatiquement un mot de
       passe si le serveur exige une authentification par mot de passe.
       Néanmoins, <span class="application">pg_restore</span> perd une tentative de
       connexion pour tester si le serveur requiert un mot de passe. Dans
       certains cas, il est préférable d'ajouter l'option <code class="option">-W</code>
       pour éviter cette tentative de connexion supplémentaire.
      </p></dd><dt><span class="term"><code class="option">--role=<em class="replaceable"><code>nom_rôle</code></em></code></span></dt><dd><p>
       Spécifie un rôle à utiliser pour la restauration. Avec cette option,
       <span class="application">pg_restore</span> émet une commande <code class="command">SET
        ROLE</code> <em class="replaceable"><code>nom_rôle</code></em>
       après s'être connecté à la base de données. C'est utile quand l'utilisateur
       authentifié (indiqué par <code class="option">-U</code>) n'a pas les droits dont
       <span class="application">pg_restore</span> a besoin, mais peut basculer vers un
       rôle qui les a. Certaines installations ont une politique qui est
       contre se connecter directement en tant que superutilisateur, et
       l'utilisation de cette option permet aux restaurations de se faire
       sans violer cette politique.
      </p></dd></dl></div><p>
  </p></div>

## Environnement { id="id-1.9.4.19.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGOPTIONS</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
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

## Diagnostics { id="APP-PGRESTORE-DIAGNOSTICS" }

<div class="pgContent"><p>
   Lorsqu'une connexion directe à la base de données est spécifiée à l'aide de
   l'option <code class="option">-d</code>, <span class="application">pg_restore</span> exécute
   en interne des instructions <acronym class="acronym">SQL</acronym>. Si vous rencontrez des
   problèmes lors de l'exécution de <span class="application">pg_restore</span>,
   assurez-vous que vous pouvez interroger la base de données,
   par exemple à l'aide de <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle"><span class="application">psql</span></span></a>.
   Par ailleurs, tous les paramètres de connexion par défaut et variables
   d'environnement utilisés par la bibliothèque cliente
   <span class="application">libpq</span> s'appliquent.
  </p></div>

## Notes { id="APP-PGRESTORE-NOTES" }

<div class="pgContent"><p>
   Si votre installation contient des ajouts locaux dans la base de données
   <code class="literal">template1</code>, veillez à charger la sortie de
   <span class="application">pg_restore</span> dans une base réellement vide ;
   dans le cas contraire, vous risquez d'obtenir des erreurs dues à des
   définitions en double des objets ajoutés. Pour créer une base vide sans
   ajouts locaux, copiez-la depuis <code class="literal">template0</code> plutôt que
   <code class="literal">template1</code>, par exemple :
   </p></div>

```sql
CREATE DATABASE foo WITH TEMPLATE template0;
   
```

<div class="pgContent"><p>
  </p><p>
   Les limitations de <span class="application">pg_restore</span> sont détaillées
   ci-dessous.

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Lors de la restauration des données dans une table préexistante, si
      l'option <code class="option">--disable-triggers</code> est utilisée,
      <span class="application">pg_restore</span> génère des commandes pour désactiver
      les triggers sur les tables utilisateur avant l'insertion des données,
      puis génère les commandes pour les réactiver après l'insertion.
      Si la restauration est interrompue en cours de traitement, les catalogues
      système pourraient se retrouver dans un état incohérent.
     </p></li><li class="listitem"><p>
      <span class="application">pg_restore</span> ne peut pas restaurer les « Large
      Objects » de manière sélective, par exemple uniquement ceux associés à
      une table spécifique. Si une archive contient des « Large Objects », alors
      ils seront tous restaurés, ou aucun s'ils sont exclus à l'aide de
      <code class="option">-L</code>, <code class="option">-t</code> ou d'autres options.
     </p></li></ul></div><p>
  </p><p>
   Voir aussi la documentation de <a class="xref" href="app-pgdump.html" title="pg_dump"><span class="refentrytitle"><span class="application">pg_dump</span></span></a> pour les
   détails sur les limitations de <span class="application">pg_dump</span>.
  </p><p>
   Par défaut, <code class="command">pg_restore</code> restaure les statistiques de
   l'optimiseur si elles sont incluses dans l'archive. Si toutes les statistiques
   ne sont pas restaurées, il peut être utile d'exécuter
   <code class="command">ANALYZE</code> sur chaque table restaurée afin que l'optimiseur
   dispose de statistiques utiles.
   Voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-STATISTICS" title="24.1.3. Maintenir les statistiques de l'optimiseur">Section 24.1.3</a> et <a class="xref" href="routine-vacuuming.html#AUTOVACUUM" title="24.1.6. Le démon auto-vacuum">Section 24.1.6</a>
   pour plus d'informations.
  </p></div>

## Exemples { id="APP-PGRESTORE-EXAMPLES" }

<div class="pgContent"><p>
   Supposons que nous avons exporté une base nommée
   <code class="literal">ma_base</code> dans un fichier d'archive au format
   personnalisé :

   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>pg_dump -Fc ma_base &gt; ma_base.dump</code></strong>
   </pre><p>
  </p><p>
   Pour supprimer la base et la re-créer à partir de l'export :

   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>dropdb ma_base</code></strong>
<code class="prompt">$</code> <strong class="userinput"><code>pg_restore -C -d postgres ma_base.dump</code></strong>
   </pre><p>

   La base nommée avec l'option <code class="option">-d</code> peut être toute base de
   données existante dans l'instance ;
   <span class="application">pg_restore</span> l'utilise seulement pour exécuter la
   commande <code class="command">CREATE DATABASE</code> pour
   <code class="literal">ma_base</code>. Avec <code class="option">-C</code>, les données sont
   toujours restaurées dans la base de données dont le nom apparaît dans
   l'export.
  </p><p>
   Pour charger l'export dans une nouvelle base nommée
   <code class="literal">nouvelle_base</code> :

   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>createdb -T template0 nouvelle_base</code></strong>
<code class="prompt">$</code> <strong class="userinput"><code>pg_restore -d nouvelle_base db.dump</code></strong>
   </pre><p>

   Notez que nous n'utilisons pas <code class="option">-C</code> et que nous nous sommes
   connectés directement sur la base à restaurer. De plus, notez que nous
   clonons la nouvelle base à partir de <code class="literal">template0</code> et non
   pas de <code class="literal">template1</code>, pour s'assurer qu'elle est vide.
  </p><p>
   Pour réordonner les éléments de la base de données, il est tout d'abord
   nécessaire de générer la table des matières de l'archive :
   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_restore -l ma_base.dump &gt; ma_base.liste</code></strong>
   </pre><p>
   Le fichier de liste se compose d'un en-tête et d'une ligne pour chaque élément,
   par exemple :
   </p><pre class="programlisting">;
; Archive created at Mon Sep 14 13:55:39 2009
;     dbname: DBDEMOS
;     TOC Entries: 81
;     Compression: 9
;     Dump Version: 1.10-0
;     Format: CUSTOM
;     Integer: 4 bytes
;     Offset: 8 bytes
;     Dumped from database version: 8.3.5
;     Dumped by pg_dump version: 8.3.8
;
;
; Selected TOC Entries:
;
3; 2615 2200 SCHEMA - public pasha
1861; 0 0 COMMENT - SCHEMA public pasha
1862; 0 0 ACL - public pasha
317; 1247 17715 TYPE public composite pasha
319; 1247 25899 DOMAIN public domain0 pasha
   </pre><p>
   Les points-virgules introduisent un commentaire, et les numéros en début de
   ligne font référence à l'identifiant interne attribué à chaque élément dans l'archive.
  </p><p>
   Les lignes dans le fichier peuvent être commentées, supprimées et
   réordonnées. Par exemple :
   </p><pre class="programlisting">10; 145433 TABLE map_resolutions postgres
;2; 145344 TABLE species postgres
;4; 145359 TABLE nt_header postgres
6; 145402 TABLE species_records postgres
;8; 145416 TABLE ss_old postgres
   </pre><p>
   peut être utilisé en entrée de <span class="application">pg_restore</span> et ne
   restaure que les éléments 10 et 6 dans cet ordre :
   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>pg_restore -L mabase.liste mabase.fichier</code></strong>
   </pre><p>
  </p></div>

## Voir aussi { id="id-1.9.4.19.11" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-pgdump.html" title="pg_dump"><span class="refentrytitle"><span class="application">pg_dump</span></span></a>, <a class="xref" href="app-pg-dumpall.html" title="pg_dumpall"><span class="refentrytitle"><span class="application">pg_dumpall</span></span></a>, <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle"><span class="application">psql</span></span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-pgrecvlogical.html" title="pg_recvlogical"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_recvlogical</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-client.html" title="Applications client de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/app-pgrestore.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgverifybackup.html" title="pg_verifybackup">pg_verifybackup <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/app-pgrestore.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/pg_restore.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
