---
title: "pg_archivecleanup"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_archivecleanup</span></span><div class="supported-versions">Supported Versions: <a href="../18/pgarchivecleanup.html">18</a> / <strong>17</strong> / <a href="../16/pgarchivecleanup.html">16</a> / <a href="../15/pgarchivecleanup.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="app-initdb.html" title="initdb"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> initdb</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/pgarchivecleanup.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgchecksums.html" title="pg_checksums">pg_checksums <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="PGARCHIVECLEANUP"></a><div class="titlepage"></div><a id="id-1.9.5.4.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_archivecleanup</span></span>

<div class="pgContent"><p>pg_archivecleanup — nettoie les archives des journaux de transactions
   <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.5.4.4.1"><code class="command">pg_archivecleanup</code> [<em class="replaceable"><code>option</code></em>...]  <em class="replaceable"><code>emplacementarchive</code></em>   <em class="replaceable"><code>fichierwalaconserver</code></em> </p></div></div>

## Description { id="id-1.9.5.4.5" }

<div class="pgContent"><p>
   <span class="application">pg_archivecleanup</span> est conçu pour être utilisé
   avec le paramètre <code class="literal">archive_cleanup_command</code> pour nettoyer
   les archives de journaux de transactions quand un serveur standby est
   utilisé (voir <a class="xref" href="warm-standby.html" title="26.2. Serveurs secondaires par transfert de journaux">Section 26.2</a>).
   <span class="application">pg_archivecleanup</span> peut aussi être utilisé en tant
   que programme autonome pour nettoyer les archives des journaux de
   transactions.
  </p><p>
   Pour configurer un serveur standby à utiliser
   <span class="application">pg_archivecleanup</span>, placez ceci dans le fichier
   de configuration <code class="filename">postgresql.conf</code> :
   </p><pre class="programlisting">
archive_cleanup_command = 'pg_archivecleanup <em class="replaceable"><code>emplacementarchive</code></em> %r'
   </pre><p>
   où <em class="replaceable"><code>emplacementarchive</code></em> est le répertoire où se
   trouvent les fichiers à nettoyer.
  </p><p>
   Lorsqu'il est utilisé dans <a class="xref" href="runtime-config-wal.html#GUC-ARCHIVE-CLEANUP-COMMAND">archive_cleanup_command</a>, tous
   les fichiers WAL précédant logiquement la valeur de l'argument
   <code class="literal">%r</code> seront supprimés de
   <em class="replaceable"><code>emplacementarchive</code></em>. Ceci minimise le nombre de
   fichiers à conserver tout en préservant la possibilité de redémarrer après
   un crash. L'utilisation de ce paramètre est approprié si
   <em class="replaceable"><code>emplacementarchive</code></em> est une aire temporaire pour
   ce serveur standby particulier. Cela n'est <span class="emphasis"><em>pas</em></span> le cas
   quand <em class="replaceable"><code>emplacementarchive</code></em> est conçu comme une
   aire d'archivage sur le long terme ou si plusieurs serveurs standby
   récupèrent les journaux à partir de ce même emplacement.
  </p><p>
   Lorsqu'il est utilisé en tant que programme autonome, tous les fichiers WAL
   qui précèdent logiquement <em class="replaceable"><code>fichierwalaconserver</code></em>
   seront supprimés de <em class="replaceable"><code>emplacementarchive</code></em>. Dans ce
   mode, si vous donnez un nom de fichier <code class="filename">.partial</code> ou
   <code class="filename">.backup</code>, alors seul le préfixe du fichier sera utilisé
   comme <em class="replaceable"><code>fichierwalaconserver</code></em>. Ce traitement d'un
   nom de fichier <code class="filename">.backup</code> vous permet de supprimer tous
   les fichiers WAL archivés avant une sauvegarde de base spécifique, sans
   erreur. L'exemple suivant supprime tous les fichiers plus anciens que le
   nom <code class="filename">000000010000003700000010</code> :
   </p><pre class="programlisting">
pg_archivecleanup -d archive 000000010000003700000010.00000020.backup

pg_archivecleanup:  keep WAL file "archive/000000010000003700000010" and later
pg_archivecleanup:  removing file "archive/00000001000000370000000F"
pg_archivecleanup:  removing file "archive/00000001000000370000000E"
   </pre><p>
  </p><p>
   <span class="application">pg_archivecleanup</span> suppose que
   <em class="replaceable"><code>emplacementarchive</code></em> est un répertoire accessible
   en lecture et écriture par l'utilisateur qui exécute le serveur.
  </p></div>

## Options { id="id-1.9.5.4.6" }

<div class="pgContent"><p>
   <span class="application">pg_archivecleanup</span> accepte les arguments suivant
   en ligne de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-b</code><br /></span><span class="term"><code class="option">--clean-backup-history</code></span></dt><dd><p>
       Supprime aussi les fichiers d'historique de sauvegarde.
       Voir <a class="xref" href="continuous-archiving.html#BACKUP-BASE-BACKUP" title="25.3.2. Réaliser une sauvegarde de base">Section 25.3.2</a> pour les détails sur les
       fichiers d'historique de sauvegarde.
      </p></dd><dt><span class="term"><code class="option">-d</code><br /></span><span class="term"><code class="option">--debug</code></span></dt><dd><p>
       Affiche plein de messages de debug sur <code class="filename">stderr</code>.
      </p></dd><dt><span class="term"><code class="option">-n</code><br /></span><span class="term"><code class="option">--dry-run</code></span></dt><dd><p>
       Affiche le nom des fichiers qui auraient été supprimés sur le sortie
       standard (<code class="filename">stdout</code>) (permet un test).
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">pg_archivecleanup</span>,
       puis quitte.
      </p></dd><dt><span class="term"><code class="option">-x <em class="replaceable"><code>extension</code></em></code><br /></span><span class="term"><code class="option">--strip-extension=<em class="replaceable"><code>extension</code></em></code></span></dt><dd><p>
       Fournit une
       extension qui sera supprimé de tous les noms de fichiers avant de
       décider s'ils doivent être supprimés. Ceci est utile pour nettoyer des
       archives qui ont été compressés lors du stockage et, de ce fait, ont
       une extension ajoutée par le programme de compression. Par exemple
       <code class="literal">-x .gz</code>.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">pg_archivecleanup</span>, puis quitte.
      </p></dd></dl></div><p>
  </p></div>

## Environnement { id="id-1.9.5.4.7" }

<div class="pgContent"><p>
   La variable d'environnement <code class="envar">PG_COLOR</code> indique s'il faut
   utiliser la couleur dans les messages de diagnostic. Les valeurs
   possibles sont <code class="literal">always</code>, <code class="literal">auto</code> et
   <code class="literal">never</code>.
  </p></div>

## Notes { id="id-1.9.5.4.8" }

<div class="pgContent"><p>
   <span class="application">pg_archivecleanup</span> est conçu pour fonctionner
   avec <span class="productname">PostgreSQL</span> 8.0 et les versions ultérieures
   lorsqu'il est utilisé comme outil autonome, ou avec
   <span class="productname">PostgreSQL</span> et ultérieures quand il est utilisé
   comme commande de nettoyage des archives.
  </p><p>
   <span class="application">pg_archivecleanup</span> est écrit en C et dispose d'un
   code facile à modifier, avec des sections désignées de telle façon qu'elles
   puissent être modifiées pour vos propres besoins.
  </p></div>

## Exemples { id="id-1.9.5.4.9" }

<div class="pgContent"><p>Sur des systèmes Linux ou Unix, vous pourriez utiliser :
   </p><pre class="programlisting">
archive_cleanup_command = 'pg_archivecleanup -d /mnt/standby/archive %r 2&gt;&gt;cleanup.log'
   </pre><p>
   où le répertoire d'archivage est situé physiquement sur le serveur standby,
   pour que le paramètre <code class="varname">archive_command</code> y accède via NFS
   mais que les fichiers soient locaux au standby.
   Cette commande va :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     produire une sortie de débuggage <code class="filename">cleanup.log</code>
    </p></li><li class="listitem"><p>
     supprimer les fichiers inutiles du répertoire d'archivage
    </p></li></ul></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="app-initdb.html" title="initdb"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> initdb</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/pgarchivecleanup.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgchecksums.html" title="pg_checksums">pg_checksums <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/pgarchivecleanup.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/pgarchivecleanup.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
