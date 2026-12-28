---
title: "73.1. Emplacement des fichiers de la base de données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="storage.html">Stockage physique de la base de données</a></span> » <span class="breadcrumb-node">Emplacement des fichiers de la base de données</span><div class="supported-versions">Supported Versions: <a href="../18/storage-file-layout.html">18</a> / <a href="../17/storage-file-layout.html">17</a> / <a href="../16/storage-file-layout.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="storage.html" title="Chapitre 73. Stockage physique de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 73. Stockage physique de la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="storage.html" title="Chapitre 73. Stockage physique de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/storage-file-layout.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="storage-toast.html" title="73.2. TOAST">73.2. TOAST <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 73\.1\. Emplacement des fichiers de la base de données { id="STORAGE-FILE-LAYOUT" }

<div class="pgContent"><p>
   Cette section décrit le format de stockage au niveau des fichiers et
   répertoires.
  </p><p>
   Traditionnellement, les fichiers de configuration et les fichiers de données utilisés
   par une instance du serveur sont stockés ensemble dans le répertoire des données,
   habituellement référencé en tant que <code class="varname">PGDATA</code> (d'après le nom de
   la variable d'environnement qui peut être utilisé pour le définir). Un emplacement
   courant pour <code class="varname">PGDATA</code> est <code class="filename">/var/lib/pgsql/data</code>.
   Plusieurs groupes, gérés par différentes instances du serveur, peuvent exister sur
   la même machine.
  </p><p>
   Le répertoire <code class="varname">PGDATA</code> contient plusieurs sous-répertoires et
   fichiers de contrôle, comme indiqué dans le <a class="xref" href="storage-file-layout.html#PGDATA-CONTENTS-TABLE" title="Tableau 73.1. Contenu de PGDATA">Tableau 73.1</a>.
   En plus de ces éléments requis, les fichiers
   de configuration du groupe, <code class="filename">postgresql.conf</code>,
   <code class="filename">pg_hba.conf</code> et <code class="filename">pg_ident.conf</code> sont
   traditionnellement stockés dans <code class="varname">PGDATA</code> (bien qu'il soit possible de
   les placer ailleurs).
  </p><div class="table" id="PGDATA-CONTENTS-TABLE"><p class="title"><strong>Tableau 73.1. Contenu de <code class="varname">PGDATA</code></strong></p><div class="table-contents"><table class="table" summary="Contenu de PGDATA" border="1"><colgroup><col /><col /></colgroup><thead><tr><th>Élément</th><th>Description</th></tr></thead><tbody><tr><td><code class="filename">PG_VERSION</code></td><td>Un fichier contenant le numéro de version majeur de
       <span class="productname">PostgreSQL</span></td></tr><tr><td><code class="filename">base</code></td><td>Sous-répertoire contenant les sous-répertoires par base de
       données</td></tr><tr><td><code class="filename">current_logfiles</code></td><td>Fichier contenant le ou les fichiers de trace en cours d'écriture
       par le gestionnaire de traces.</td></tr><tr><td><code class="filename">global</code></td><td>Sous-répertoire contenant les tables communes au groupe, telles que
       <code class="structname">pg_database</code></td></tr><tr><td><code class="filename">pg_commit_ts</code></td><td>Sous-répertoire contenant des données d'horodatage des
       validations de transactions</td></tr><tr><td><code class="filename">pg_dynshmem</code></td><td>Sous-répertoire contenant les fichiers utilisés par le système de gestion
       de la mémoire partagée dynamique</td></tr><tr><td><code class="filename">pg_logical</code></td><td>Sous-répertoire contenant les données de statut pour le décodage logique</td></tr><tr><td><code class="filename">pg_multixact</code></td><td>Sous-répertoire contenant des données sur l'état des
       multi-transactions (utilisé pour les verrous de lignes partagées)</td></tr><tr><td><code class="filename">pg_notify</code></td><td>Sous-répertoire contenant les données de statut de LISTEN/NOTIFY</td></tr><tr><td><code class="filename">pg_replslot</code></td><td>Sous-répertoire contenant les données des slots de réplication</td></tr><tr><td><code class="filename">pg_serial</code></td><td>Sous-répertoire contenant des informations sur les transactions
       sérialisables validées</td></tr><tr><td><code class="filename">pg_snapshots</code></td><td>Sous-répertoire contenant les snapshots (images) exportés</td></tr><tr><td><code class="filename">pg_stat</code></td><td>Sous-répertoire contenant les fichiers permanents pour le sous-système de
       statistiques</td></tr><tr><td><code class="filename">pg_stat_tmp</code></td><td>Sous-répertoire contenant les fichiers temporaires pour le sous-système
       des statistiques</td></tr><tr><td><code class="filename">pg_subtrans</code></td><td>Sous-répertoire contenant les données d'états des
       sous-transactions</td></tr><tr><td><code class="filename">pg_tblspc</code></td><td>Sous-répertoire contenant les liens symboliques vers les espaces
       logiques</td></tr><tr><td><code class="filename">pg_twophase</code></td><td>Sous-répertoire contenant les fichiers d'état pour les transactions
       préparées</td></tr><tr><td><code class="filename">pg_wal</code></td><td>Sous-répertoire contenant les fichiers WAL (Write Ahead Log)</td></tr><tr><td><code class="filename">pg_xact</code></td><td>Sous-répertoire contenant les données d'état de validation des
       transactions</td></tr><tr><td><code class="filename">postgresql.auto.conf</code></td><td>Fichier utilisé pour les paramètres configurés avec la commande
       <code class="command">ALTER SYSTEM</code></td></tr><tr><td><code class="filename">postmaster.opts</code></td><td>Un fichier enregistrant les options en ligne de commande avec
       lesquelles le serveur a été lancé la dernière fois</td></tr><tr><td><code class="filename">postmaster.pid</code></td><td>Un fichier verrou contenant l'identifiant du processus postmaster en
       cours d'exécution (PID), le chemin du répertoire de données, la date et
       l'heure du lancement de postmaster, le numéro de port, le chemin du
       répertoire du socket de domaine Unix (pourrait être vide), la première adresse
       valide dans listen_address (adresse IP ou <code class="literal">*</code>, ou vide s'il
       n'y a pas d'écoute TCP) et l'identifiant du segment de mémoire partagé (ce
       fichier est supprimé à l'arrêt du serveur)</td></tr></tbody></table></div></div><br class="table-break" /><p>
   Pour chaque base de données dans le groupe, il existe un sous-répertoire dans
   <code class="varname">PGDATA</code><code class="filename">/base</code>, nommé d'après l'OID de la base de données
   dans <code class="structname">pg_database</code>. Ce sous-répertoire est l'emplacement par
   défaut pour les fichiers de la base de données; en particulier, ses
   catalogues système sont stockés ici.
  </p><p>
   Notez que les sections suivantes décrivent le comportement de la <a class="link" href="tableam.html" title="Chapitre 63. Définition de l'interface des méthodes d'accès aux tables">méthode d'accès table</a> interne nommée
   <code class="literal">heap</code> et des <a class="link" href="indexam.html" title="Chapitre 64. Définition de l'interface des méthodes d'accès aux index">méthodes d'accès
    index</a> internes. Du fait de la nature extensible de
   <span class="productname">PostgreSQL</span>, d'autres méthodes d'accès pourraient
   fonctionner différemment.
  </p><p>
   Chaque table et index est stocké dans un fichier séparé. Pour les relations
   ordinaires, ces fichiers sont nommés d'après le numéro
   <em class="firstterm">filenode</em> de la table ou de l'index. Ce numéro est stocké
   dans <code class="structname">pg_class</code>.<code class="structfield">relfilenode</code>.
   Pour les relations temporaires, le nom du fichier est de la forme
   <code class="literal">t<em class="replaceable"><code>BBB</code></em>_<em class="replaceable"><code>FFF</code></em></code>,
   où <em class="replaceable"><code>BBB</code></em> est l'identifiant du processus serveur qui a
   créé le fichier, et <em class="replaceable"><code>FFF</code></em> et le numéro
   <em class="firstterm">filenode</em>. Dans tous les cas, en plus du fichier principal
   (aussi appelé <span class="foreignphrase"><em class="foreignphrase">main fork</em></span>), chaque table et index
   a une <em class="firstterm">carte des espaces libres</em> (voir <a class="xref" href="storage-fsm.html" title="73.3. Carte des espaces libres">Section 73.3</a>), qui enregistre des informations sur l'espace libre
   disponible dans la relation. La carte des espaces libres est stockée dans un
   fichier dont le nom est le numéro filenode suivi du suffixe
   <code class="literal">_fsm</code>. Les tables ont aussi une <em class="firstterm">carte des
    visibilités</em>, stockée dans un fichier de suffixe
   <code class="literal">_vm</code>, pour tracer les pages connues comme n'ayant pas de
   lignes mortes. La carte des visibilités est décrite dans <a class="xref" href="storage-vm.html" title="73.4. Carte de visibilité">Section 73.4</a>. Les tables non tracées et les index disposent d'un
   troisième fichier, connu sous le nom de fichier d'initialisation. Son nom a
   pour suffixe <code class="literal">_init</code> (voir <a class="xref" href="storage-init.html" title="73.5. Fichier d'initialisation">Section 73.5</a>).
  </p><div class="caution"><h3 class="title">Attention</h3><p>
    Notez que, bien que le filenode de la table correspond souvent à son OID,
    cela n'est <span class="emphasis"><em>pas</em></span> nécessairement le cas ; certaines
    opérations, comme <code class="command">TRUNCATE</code>, <code class="command">REINDEX</code>,
    <code class="command">CLUSTER</code> et quelques formes d'<code class="command">ALTER TABLE</code> peuvent
    modifier le filenode tout en préservant l'OID. Évitez de supposer que filenode
    et OID sont identiques.
    De plus, pour certains catalogues système incluant
    <code class="structname">pg_class</code> lui-même,
    <code class="structname">pg_class</code>.<code class="structfield">relfilenode</code>
    contient zéro.  Le numéro filenode en cours est stocké dans une structure de
    données de bas niveau, et peut être obtenu avec la fonction
    <code class="function">pg_relation_filenode()</code>.
   </p></div><p>
   Quand une table ou un index dépasse 1 Go, il est divisé en
   <em class="firstterm">segments</em> d'un Go. Le nom du fichier du premier
   segment est identique au filenode ; les segments suivants sont nommés
   filenode.1, filenode.2, etc. Cette disposition évite des problèmes sur les
   plateformes qui ont des limitations sur les tailles des fichiers.
   (Actuellement, 1 Go est la taille du segment par défaut. Cette taille est
   ajustable en utilisant l'option <code class="option">--with-segsize</code> pour configurer
   avant de construire <span class="productname">PostgreSQL</span>.)
   En principe, les fichiers de la carte des espaces libres et de la carte de
   visibilité pourraient aussi nécessiter plusieurs segments, bien qu'il y ait
   peu de chance que cela arrive réellement.
  </p><p>
   Une table contenant des colonnes avec des entrées potentiellement volumineuses
   aura une table <em class="firstterm">TOAST</em> associée, qui est
   utilisée pour le stockage de valeurs de champs trop importantes pour
   conserver des lignes adéquates.
   <code class="structname">pg_class</code>.<code class="structfield">reltoastrelid</code> établit un lien entre
   une table et sa table <acronym class="acronym">TOAST</acronym>, si elle existe. Voir <a class="xref" href="storage-toast.html" title="73.2. TOAST">Section 73.2</a> pour plus d'informations.
  </p><p>
   Le contenu des tables et des index est discuté plus en détails dans <a class="xref" href="storage-page-layout.html" title="73.6. Emplacement des pages de la base de données">Section 73.6</a>.
  </p><p>
   Les tablespaces rendent ce scénario plus compliqué. Chaque espace
   logique défini par l'utilisateur contient un lien symbolique dans le répertoire
   <code class="varname">PGDATA</code><code class="filename">/pg_tblspc</code>, pointant vers le répertoire physique
   du tablespace (celui spécifié dans la commande <code class="command">CREATE
    TABLESPACE</code>). Ce lien symbolique est nommé d'après l'OID du tablespace.
   À l'intérieur du répertoire du tablespace, il existe un sous-répertoire
   avec un nom qui dépend de la version du serveur <span class="productname">PostgreSQL</span>,
   comme par exemple <code class="literal">PG_9.0_201008051</code>. (La raison de l'utilisation
   de ce sous-répertoire est que des versions successives de la base de données
   puissent utiliser le même emplacement indiqué par <code class="command">CREATE
    TABLESPACE</code> sans que cela provoque des conflits.) À l'intérieur de
   ce répertoire spécifique à la version, il existe un sous-répertoire
   pour chacune des bases de données contenant des éléments dans ce tablespace. Ce
   sous-répertoire est nommé d'après l'OID de la base. Les tables et les index
   sont enregistrés dans ce répertoire et suivent le schéma de nommage des filenodes. Le tablespace
   <code class="literal">pg_default</code> n'est pas accédé via <code class="filename">pg_tblspc</code> mais
   correspond à <code class="varname">PGDATA</code><code class="filename">/base</code>. De façon similaire,
   le tablespace <code class="literal">pg_global</code> n'est pas accédé via
   <code class="filename">pg_tblspc</code> mais correspond à <code class="varname">PGDATA</code><code class="filename">/global</code>.
  </p><p>
   La fonction <code class="function">pg_relation_filepath()</code> affiche le chemin
   entier (relatif à <code class="varname">PGDATA</code>) de toute relation. Il est souvent
   utile pour ne pas avoir à se rappeler toutes les différentes règles ci-dessus.
   Gardez néanmoins en tête que cette fonction donne seulement le nom du premier
   segment du fichier principal de la relation  --  vous pourriez avoir
   besoin d'ajouter le numéro de segment et/ou les extensions
   <code class="literal">_fsm</code>, <code class="literal">_vm</code> ou <code class="literal">_init</code> pour trouver tous les
   fichiers associés avec la relation.
  </p><p>
   Les fichiers temporaires (pour des opérations comme le tri de plus de données
   que ce que la mémoire peut contenir) sont créés à l'intérieur de <code class="varname">PGDATA</code><code class="filename">/base/pgsql_tmp</code>,
   ou dans un sous-répertoire <code class="filename">pgsql_tmp</code> du répertoire du
   tablespace si un tablespace autre que <code class="literal">pg_default</code> est
   indiqué pour eux. Le nom du fichier temporaire est de la forme
   <code class="filename">pgsql_tmp<em class="replaceable"><code>PPP</code></em>.<em class="replaceable"><code>NNN</code></em></code>,
   où <em class="replaceable"><code>PPP</code></em> est le PID du serveur propriétaire et
   <em class="replaceable"><code>NNN</code></em> distingue les différents fichiers temporaires de ce
   serveur.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="storage.html" title="Chapitre 73. Stockage physique de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 73. Stockage physique de la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="storage.html" title="Chapitre 73. Stockage physique de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/storage-file-layout.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="storage-toast.html" title="73.2. TOAST">73.2. TOAST <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/storage-file-layout.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/storage.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
