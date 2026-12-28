---
title: "26.1. Sauvegarde SQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="backup.html">Sauvegardes et restaurations</a></span> » <span class="breadcrumb-node">Sauvegarde <acronym class="acronym">SQL</acronym></span><div class="supported-versions">Supported Versions: <a href="../18/backup-dump.html">18</a> / <a href="../17/backup-dump.html">17</a> / <strong>16</strong> / <a href="../15/backup-dump.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="backup.html" title="Chapitre 26. Sauvegardes et restaurations"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 26. Sauvegardes et restaurations</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="backup.html" title="Chapitre 26. Sauvegardes et restaurations"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/backup-dump.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="backup-file.html" title="26.2. Sauvegarde de niveau système de fichiers">26.2. Sauvegarde de niveau système de fichiers <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 26\.1\. Sauvegarde <acronym class="acronym">SQL</acronym> { id="BACKUP-DUMP" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="backup-dump.html#BACKUP-DUMP-RESTORE">26.1.1. Restaurer la sauvegarde</a></span></dt><dt><span class="sect2"><a href="backup-dump.html#BACKUP-DUMP-ALL">26.1.2. Utilisation de <span class="application">pg_dumpall</span></a></span></dt><dt><span class="sect2"><a href="backup-dump.html#BACKUP-DUMP-LARGE">26.1.3. Gérer les grosses bases de données</a></span></dt></dl></div><p>
   Le principe est de produire un fichier texte de commandes SQL
   (appelé <span class="quote">« <span class="quote">fichier dump</span> »</span>), qui, si on le renvoie au serveur,
   recrée une base de données identique à celle sauvegardée.
   <span class="productname">PostgreSQL</span> propose pour cela le programme
   utilitaire <a class="xref" href="app-pgdump.html" title="pg_dump"><span class="refentrytitle"><span class="application">pg_dump</span></span></a>. L'usage basique est :

   </p><pre class="synopsis">pg_dump <em class="replaceable"><code>base_de_donnees</code></em> &gt; <em class="replaceable"><code>fichier_sauvegarde</code></em></pre><p>

   <span class="application">pg_dump</span> écrit son résultat sur la sortie
   standard. Son utilité est expliquée plus loin. Bien que la commande
   ci-dessus crée un fichier texte, <span class="application">pg_dump</span> peut
   créer des fichiers dans d'autres formats qui permettent le parallélisme et
   un contrôle plus fin de la restauration des objets.
  </p><p>
   <span class="application">pg_dump</span> est un programme client
   <span class="productname">PostgreSQL</span> classique (mais plutôt intelligent).
   Cela signifie que la sauvegarde peut être effectuée depuis n'importe quel
   ordinateur ayant accès à la base. Mais <span class="application">pg_dump</span>
   n'a pas de droits spéciaux. En particulier, il doit avoir un accès en
   lecture à toutes les tables que vous voulez sauvegarder, donc pour
   sauvegarder une base complète, vous devez pratiquement toujours utiliser
   un superutilisateur. si vous n'avez pas les droits suffisants pour
   sauvegarder la base entière, vous pouvez toujours sauvegarder les parties
   pour lesquels vous avez le droit d'accès en utilisant des options telles
   que <code class="option">-n <em class="replaceable"><code>schéma</code></em></code> et <code class="option">-t
   <em class="replaceable"><code>table</code></em></code>.)
  </p><p>
   Pour préciser le serveur de bases de données que
   <span class="application">pg_dump</span> doit contacter, on utilise les options
   de ligne de commande <code class="option">-h
   <em class="replaceable"><code>serveur</code></em></code> et <code class="option">-p
   <em class="replaceable"><code>port</code></em></code>. Le serveur par défaut est le
   serveur local ou celui indiqué par la variable d'environnement
   <code class="envar">PGHOST</code>. De la même façon, le port par défaut est indiqué
   par la variable d'environnement <code class="envar">PGPORT</code> ou, en son absence,
   par la valeur par défaut précisée à la compilation. Le serveur a
   normalement reçu les mêmes valeurs par défaut à la compilation.
  </p><p>
   Comme tout programme client <span class="productname">PostgreSQL</span>,
   <span class="application">pg_dump</span> se connecte par défaut avec
   l'utilisateur de base de données de même nom que l'utilisateur système
   courant. L'utilisation de l'option <code class="option">-U</code> ou de la variable
   d'environnement <code class="envar">PGUSER</code> permettent de modifier le
   comportement par défaut. Les connexions de
   <span class="application">pg_dump</span> sont soumises aux mécanismes normaux
   d'authentification des programmes clients (décrits dans le <a class="xref" href="client-authentication.html" title="Chapitre 21. Authentification du client">Chapitre 21</a>).
  </p><p>
   Un des gros avantages de <span class="application">pg_dump</span> sur les autres
   méthodes de sauvegarde décrites après est que la sortie de
   <span class="application">pg_dump</span> peut être généralement re-chargée dans
   des versions plus récentes de <span class="productname">PostgreSQL</span>, alors
   que les sauvegardes au niveau fichier et les sauvegardes continues sont
   toutes les deux très spécifiques à la version du serveur.
   <span class="application">pg_dump</span> est aussi la seule méthode qui
   fonctionnera lors du transfert d'une base de données vers une machine
   d'une architecture différente (comme par exemple d'un serveur 32 bits à un
   serveur 64 bits).
  </p><p>
   Les sauvegardes créées par <span class="application">pg_dump</span> sont
   cohérentes, ce qui signifie que la sauvegarde représente une image de la
   base de données au moment où commence l'exécution de
   <span class="application">pg_dump</span>. <span class="application">pg_dump</span> ne
   bloque pas les autres opérations sur la base lorsqu'il fonctionne
   (sauf celles qui nécessitent un verrou exclusif, comme la plupart des
   formes d'<code class="command">ALTER TABLE</code>.)
  </p></div>

### 26\.1\.1\. Restaurer la sauvegarde { id="BACKUP-DUMP-RESTORE" }

<div class="pgContent"><p>
    Les fichiers texte créés par <span class="application">pg_dump</span> peuvent
    être lus par le programme <span class="application">psql</span> en utilisant sa
    configuration par défaut. La syntaxe
    générale d'une commande de restauration est :

</p><pre class="synopsis">psql -X <em class="replaceable"><code>base_de_donnees</code></em> &lt; <em class="replaceable"><code>fichier_sauvegarde</code></em></pre><p>

    où <em class="replaceable"><code>fichier_sauvegarde</code></em> est le
    fichier en sortie de la commande <span class="application">pg_dump</span>. La
    base de données <em class="replaceable"><code>base_de_donnees</code></em> n'est pas créée par cette
    commande. Elle doit être créée à partir de <code class="literal">template0</code>
    avant d'exécuter <span class="application">psql</span> (par exemple avec
    <code class="literal">createdb -T template0 <em class="replaceable"><code>base_de_donnees</code></em></code>).
    Pour s'assurer que <span class="application">psql</span> s'exécute avec sa
    configuration par défaut, utilisez l'option <code class="option">-X</code>
    (<code class="option">--no-psqlrc</code>).
    <span class="application">psql</span> propose des options similaires à celles
    de <span class="application">pg_dump</span> pour indiquer le serveur de bases
    de données sur lequel se connecter et le nom d'utilisateur à utiliser. La
    page de référence de <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a> donne plus
    d'informations.
   </p><p>
    Les sauvegardes binaires doivent être restaurées en utilisant
    l'outil <a class="xref" href="app-pgrestore.html" title="pg_restore"><span class="refentrytitle"><span class="application">pg_restore</span></span></a>.
   </p><p>
    Tous les utilisateurs possédant des objets ou ayant certains droits sur
    les objets de la base sauvegardée doivent exister préalablement à la
    restauration de la sauvegarde. S'ils n'existent pas, la restauration
    échoue pour la création des objets dont ils sont propriétaires ou sur
    lesquels ils ont des droits (quelque fois, cela est souhaitable mais ce
    n'est pas toujours le cas).
   </p><p>
    Par défaut, le script <span class="application">psql</span> continue de
    s'exécuter après la détection d'une erreur SQL. Vous pouvez exécuter
    <span class="application">psql</span> avec la variable
    <code class="literal">ON_ERROR_STOP</code> configurée pour modifier ce
    comportement. <span class="application">psql</span> quitte alors avec un code
    d'erreur 3 si une erreur SQL survient :

</p><pre class="programlisting">psql -X --set ON_ERROR_STOP=on <em class="replaceable"><code>base_de_données</code></em> &lt; <em class="replaceable"><code>fichier_sauvegarde</code></em></pre><p>

    Dans tous les cas, une sauvegarde partiellement restaurée est obtenue. Si
    cela n'est pas souhaitable, il est possible d'indiquer que la sauvegarde
    complète doit être restaurée au cours d'une transaction unique. De ce
    fait, soit la restauration est validée dans son ensemble, soit elle est
    entièrement annulée. Ce mode est choisi en passant l'option
    <code class="option">-1</code> ou <code class="option">--single-transaction</code> en ligne de
    commande à <span class="application">psql</span>. Dans ce mode, la plus petite
    erreur peut annuler une restauration en cours depuis plusieurs heures.
    Néanmoins, c'est probablement préférable au nettoyage manuel d'une base
    rendu complexe par une sauvegarde partiellement restaurée.
   </p><p>
    La capacité de <span class="application">pg_dump</span> et
    <span class="application">psql</span> à écrire et à lire dans des tubes permet
    de sauvegarder une base de données directement d'un serveur sur un autre.
    Par exemple :

</p><pre class="programlisting">pg_dump -h <em class="replaceable"><code>serveur1</code></em> <em class="replaceable"><code>base_de_donnees</code></em> | psql -X -h <em class="replaceable"><code>serveur2</code></em> <em class="replaceable"><code>base_de_donnees</code></em></pre><p>

   </p><div class="important"><h3 class="title">Important</h3><p>
     Les fichiers de sauvegarde produits par <span class="application">pg_dump</span>
     sont relatifs à <code class="literal">template0</code>. Cela signifie que chaque
     langage, procédure, etc. ajouté à <code class="literal">template1</code> est aussi
     sauvegardé par <span class="application">pg_dump</span>. En conséquence, si une
     base <code class="literal">template1</code> modifiée est utilisée lors de la
     restauration, il faut créer la base vide à partir de
     <code class="literal">template0</code>, comme dans l'exemple ci-dessus.
    </p></div><p>
    Après la restauration d'une sauvegarde, il est conseillé d'exécuter <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a> sur chaque base
    de données pour que l'optimiseur de requêtes dispose de statistiques
    utiles ; voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-STATISTICS" title="25.1.3. Maintenir les statistiques de l'optimiseur">Section 25.1.3</a> et <a class="xref" href="routine-vacuuming.html#AUTOVACUUM" title="25.1.6. Le démon auto-vacuum">Section 25.1.6</a> pour plus d'informations. Pour plus de conseils
    sur le chargement efficace de grosses quantités de données dans
    <span class="productname">PostgreSQL</span>, on peut se référer à la <a class="xref" href="populate.html" title="14.4. Remplir une base de données">Section 14.4</a>.
   </p></div>

### 26\.1\.2\. Utilisation de <span class="application">pg\_dumpall</span> { id="BACKUP-DUMP-ALL" }

<div class="pgContent"><p>
    <span class="application">pg_dump</span> ne sauvegarde qu'une seule base à la
    fois, et ne sauvegarde pas les informations relatives aux rôles et
    <span class="foreignphrase"><em class="foreignphrase">tablespaces</em></span> (parce que ceux-ci portent sur
    l'ensemble des bases du cluster, et non sur une base particulière). Pour
    permettre une sauvegarde aisée de tout le contenu d'une instance, le
    programme <a class="xref" href="app-pg-dumpall.html" title="pg_dumpall"><span class="refentrytitle"><span class="application">pg_dumpall</span></span></a> est fourni.
    <span class="application">pg_dumpall</span> sauvegarde toutes les bases de
    données d'une instance <span class="productname">PostgreSQL</span> et préserve
    les données communes à l'instance, telles que les rôles et tablespaces.
    L'utilisation basique de cette commande est :

</p><pre class="synopsis">pg_dumpall &gt; <em class="replaceable"><code>fichier_sauvegarde</code></em></pre><p>

    Le fichier de sauvegarde résultant peut être restauré avec
    <span class="application">psql</span> :

</p><pre class="synopsis">psql -X -f <em class="replaceable"><code>fichier_sauvegarde</code></em> postgres</pre><p>

    (N'importe quelle base de données peut être utilisée pour la connexion
    mais si le rechargement est exécuté sur une instance vide, il est
    préférable d'utiliser <code class="literal">postgres</code>.) Il faut
    obligatoirement avoir le profil superutilisateur pour restaurer une
    sauvegarde faite avec <span class="application">pg_dumpall</span>, afin de
    pouvoir restaurer les informations sur les rôles et les tablespaces. Si
    les <span class="foreignphrase"><em class="foreignphrase">tablespaces</em></span> sont utilisés, il faut
    s'assurer que leurs chemins sauvegardés sont appropriés à la nouvelle
    installation.
   </p><p>
    <span class="application">pg_dumpall</span> fonctionne en émettant des commandes
    pour recréer les rôles, les <span class="foreignphrase"><em class="foreignphrase">tablespaces</em></span> et
    les bases vides, puis en invoquant <span class="application">pg_dump</span>
    pour chaque base de données. Cela signifie que, bien que chaque base de
    données est cohérente en interne, les images des différentes bases de
    données ne sont pas synchronisées.
   </p><p>
    Les données globales à l'instance peuvent être sauvegardées seules en
    utilisant l'option <code class="option">--globals-only</code> de
    <span class="application">pg_dumpall</span>. Ceci est nécessaire pour
    sauvegarder entièrement l'instance si la commande
    <span class="application">pg_dump</span> est utilisée pour sauvegarder les
    bases individuelles.
   </p></div>

### 26\.1\.3\. Gérer les grosses bases de données { id="BACKUP-DUMP-LARGE" }

<div class="pgContent"><p>
    Certains systèmes d'exploitation ont des limites sur la taille maximale
    des fichiers qui peuvent poser problème lors de la création de gros
    fichiers de sauvegarde avec <span class="application">pg_dump</span>.
    Heureusement, <span class="application">pg_dump</span> peut écrire sur la
    sortie standard, donc vous pouvez utiliser les outils Unix standards pour
    contourner ce problème potentiel. Il existe plusieurs autres
    méthodes :
   </p><p><strong>Compresser le fichier de sauvegarde. </strong>
     Tout programme de compression habituel est utilisable. Par exemple
     <span class="application">gzip</span> :

</p><pre class="programlisting">pg_dump <em class="replaceable"><code>base_de_donnees</code></em> | gzip &gt; <em class="replaceable"><code>nom_fichier</code></em>.gz</pre><p>

     Pour restaurer :

</p><pre class="programlisting">gunzip -c <em class="replaceable"><code>nom_fichier</code></em>.gz | psql <em class="replaceable"><code>base_de_donnees</code></em></pre><p>

     ou

</p><pre class="programlisting">cat <em class="replaceable"><code>nom_fichier</code></em>.gz | gunzip | psql <em class="replaceable"><code>base_de_donnees</code></em></pre><p>
    </p><p><strong>Couper le fichier avec <code class="command">split</code>. </strong>
     La commande <code class="command">split</code> permet de découper le fichier en
     fichiers plus petits, de taille acceptable par le système de fichiers
     sous-jacent. Par exemple, pour faire des morceaux de 2 Go :

</p><pre class="programlisting">pg_dump <em class="replaceable"><code>base_de_donnees</code></em> | split -b 2G - <em class="replaceable"><code>nom_fichier</code></em></pre><p>

     Pour restaurer :

</p><pre class="programlisting">cat <em class="replaceable"><code>nom_fichier</code></em>* | psql <em class="replaceable"><code>base_de_donnees</code></em></pre><p>

     Si vous utilisez GNU <span class="application">split</span>, il est possible de
     l'utiliser avec <span class="application">gzip</span> :

</p><pre class="programlisting">
pg_dump <em class="replaceable"><code>dbname</code></em> | split -b 2G --filter='gzip &gt; $FILE.gz'
</pre><p>

     Le résultat peut être restauré en utilisant <code class="command">zcat</code>.
    </p><p><strong>Utilisation du format de sauvegarde personnalisé de
     <span class="application">pg_dump</span>. </strong>
     Si <span class="productname">PostgreSQL</span> est installé sur un système où
     la bibliothèque de compression <span class="application">zlib</span> est
     disponible, le format de sauvegarde personnalisé peut être utilisé pour
     compresser les données à la volée. Pour les bases de données
     volumineuses, cela produit un fichier de sauvegarde d'une taille
     comparable à celle du fichier produit par <code class="command">gzip</code>, avec
     l'avantage supplémentaire de permettre de restaurer des tables
     sélectivement. La commande qui suit sauvegarde une base de données en
     utilisant ce format de sauvegarde :

</p><pre class="programlisting">pg_dump -Fc <em class="replaceable"><code>base_de_donnees</code></em> &gt; <em class="replaceable"><code>nom_fichier</code></em></pre><p>

     Le format de sauvegarde personnalisé ne produit pas un script utilisable
     par <span class="application">psql</span>. Ce script doit être restauré avec
     <span class="application">pg_restore</span>, par exemple :

</p><pre class="programlisting">
pg_restore -d <em class="replaceable"><code>nom_base</code></em> <em class="replaceable"><code>nom_fichier</code></em></pre><p>

     Voir les pages de référence de <a class="xref" href="app-pgdump.html" title="pg_dump"><span class="refentrytitle"><span class="application">pg_dump</span></span></a> et <a class="xref" href="app-pgrestore.html" title="pg_restore"><span class="refentrytitle"><span class="application">pg_restore</span></span></a> pour plus de détails.

    </p><p>
    Pour les très grosses bases de données, il peut être nécessaire de
    combiner <code class="command">split</code> avec une des deux autres approches.
   </p><p><strong>Utiliser la fonctionnalité de sauvegarde en parallèle de
     <span class="application">pg_dump</span>. </strong>
     Pour accélérer la sauvegarde d'une grosse base de données, vous pouvez
     utiliser le mode parallélisé de <span class="application">pg_dump</span>. Cela
     sauvegardera plusieurs tables à la fois. Vous pouvez contrôler le degré
     de parallélisme avec le paramètre <code class="command">-j</code>. Les sauvegardes
     en parallèle n'acceptent que le format répertoire.

</p><pre class="programlisting">pg_dump -j <em class="replaceable"><code>num</code></em> -F d -f <em class="replaceable"><code>sortie.dir</code></em> <em class="replaceable"><code>nom_base</code></em></pre><p>

     Vous pouvez utiliser <code class="command">pg_restore -j</code> pour restaurer une
     sauvegarde en parallèle. Ceci fonctionnera pour n'importe quelle
     archive, qu'elle soit dans le mode personnalisé ou répertoire. Elle n'a
     pas besoin d'avoir été créée avec le mode parallélisé de
     <code class="command">pg_dump</code>.
    </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="backup.html" title="Chapitre 26. Sauvegardes et restaurations"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 26. Sauvegardes et restaurations</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="backup.html" title="Chapitre 26. Sauvegardes et restaurations"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/backup-dump.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="backup-file.html" title="26.2. Sauvegarde de niveau système de fichiers">26.2. Sauvegarde de niveau système de fichiers <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/backup-dump.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/backup.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
