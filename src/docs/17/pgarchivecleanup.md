---
title: "pg_archivecleanup"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_archivecleanup</span></span><div class="supported-versions">Supported Versions: <a href="../18/pgarchivecleanup.html">18</a> / <strong>17</strong> / <a href="../16/pgarchivecleanup.html">16</a> / <a href="../15/pgarchivecleanup.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="app-initdb.html" title="initdb">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-server.html" title="Applications relatives au serveur PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-pgchecksums.html" title="pg_checksums">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">initdb</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">pg_checksums</span></td></tr></table></div><a id="PGARCHIVECLEANUP"></a><div class="titlepage"></div><a id="id-1.9.5.4.1" class="indexterm"></a></div>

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
    </p></li></ul></div></div>
