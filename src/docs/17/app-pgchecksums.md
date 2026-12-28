---
title: "pg_checksums"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_checksums</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-pgchecksums.html">18</a> / <strong>17</strong> / <a href="../16/app-pgchecksums.html">16</a> / <a href="../15/app-pgchecksums.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="pgarchivecleanup.html" title="pg_archivecleanup"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_archivecleanup</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/app-pgchecksums.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgcontroldata.html" title="pg_controldata">pg_controldata <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="APP-PGCHECKSUMS"></a><div class="titlepage"></div><a id="id-1.9.5.5.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_checksums</span></span>

<div class="pgContent"><p>pg_checksums — Active, désactive ou vérifie les sommes de contrôle des fichiers
   de données d'une instance <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.5.5.4.1"><code class="command">pg_checksums</code> [<em class="replaceable"><code>option</code></em>...] [[ <code class="option">-D</code>  |   <code class="option">--pgdata</code> ]<em class="replaceable"><code>RÉPERTOIRE_DONNÉES</code></em>]</p></div></div>

## Description { id="R1-APP-PGCHECKSUMS-1" }

<div class="pgContent"><p>
   <span class="application">pg_checksums</span> vérifie, active ou désactive les
   sommes de contrôle des fichiers de données d'une instance
   <span class="productname">PostgreSQL</span>. Le serveur doit être arrêté
   proprement avant d'exécuter <span class="application">pg_checksums</span>.
   Lors de la vérification des sommes de contrôle, le code de retour vaut zéro
   s'il n'y a pas d'erreur et différent de zéro s'il y a au moins une erreur
   détectée. Lors de l'activation ou de la désactivation des sommes de
   contrôle, le code de retour est différent de zéro si l'opération a échoué.
  </p><p>
   Lors de la vérification des sommes de contrôle, chaque fichier de l'instance
   est parcouru. Lors de l'activation des sommes de contrôle, chaque bloc des
   fichiers de l'instance dont le checksum a changé est réécrit. La
   désactivation des sommes de contrôle ne fait que mettre à jour le fichier
   <code class="filename">pg_control</code>.
  </p></div>

## Options { id="id-1.9.5.5.6" }

<div class="pgContent"><p>
   Les options suivantes sont disponibles en ligne de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-D <em class="replaceable"><code>REPERTOIRE</code></em></code><br /></span><span class="term"><code class="option">--pgdata=<em class="replaceable"><code>REPERTOIRE</code></em></code></span></dt><dd><p>
       Spécifie le répertoire où l'instance de base de données est hébergée.
      </p></dd><dt><span class="term"><code class="option">-c</code><br /></span><span class="term"><code class="option">--check</code></span></dt><dd><p>
       Vérifie les sommes de contrôle. Il s'agit du mode par défaut si rien
       d'autre n'est spécifié.
      </p></dd><dt><span class="term"><code class="option">-d</code><br /></span><span class="term"><code class="option">--disable</code></span></dt><dd><p>
       Désactive les sommes de contrôle.
      </p></dd><dt><span class="term"><code class="option">-e</code><br /></span><span class="term"><code class="option">--enable</code></span></dt><dd><p>
       Active les sommes de contrôle.
      </p></dd><dt><span class="term"><code class="option">-f <em class="replaceable"><code>filenode</code></em></code><br /></span><span class="term"><code class="option">--filenode=<em class="replaceable"><code>filenode</code></em></code></span></dt><dd><p>
       Ne valide les sommes de contrôle que pour la relation ayant le nom de fichier
       <em class="replaceable"><code>filenode</code></em>.
      </p></dd><dt><span class="term"><code class="option">-N</code><br /></span><span class="term"><code class="option">--no-sync</code></span></dt><dd><p>
       Par défaut, <code class="command">pg_checksums</code> va attendre que tous les
       fichiers soient écrits proprement sur disque. Cette option force
       <code class="command">pg_checksums</code> à rendre la main sans attendre, ce qui
       est plus rapide, mais signifie qu'un arrêt impropre du système
       d'exploitation laissera le répertoire de données ciblé dans un état
       corrompu. Généralement, cette option est utile pour des tests mais ne
       devrait pas être utilisée sur une installation de production. Cette
       option n'a pas d'effet lorsque <code class="literal">--check</code> est utilisée.
      </p></dd><dt><span class="term"><code class="option">-P</code><br /></span><span class="term"><code class="option">--progress</code></span></dt><dd><p>
       Active le suivi de la progression. Activer cette option produira un
       rapport de progression lors des phases de vérification ou d'activation
       des sommes de contrôle.
      </p></dd><dt><span class="term"><code class="option">--sync-method=<em class="replaceable"><code>methode</code></em></code></span></dt><dd><p>
       Quand il est initialisé à <code class="literal">fsync</code>, qui est la valeur
       par défaut, <code class="command">pg_checksums</code> va ouvrir récursivement
       tous les fichiers du répertoire de données et les synchroniser sur
       disque. La recherche des fichiers suivra les liens symboliques pour
       le répertoire des journaux de transactions et chaque tablespace
       configuré.
      </p><p>
       Sur Linux, <code class="literal">syncfs</code> peut être utilisé à la place
       pour demander au système d'exploitation de synchroniser les systèmes
       de fichiers complets qui contiennent le répertoire des données, les
       journaux de transactions et chaque tablespace. Voir
       <a class="xref" href="runtime-config-error-handling.html#GUC-RECOVERY-INIT-SYNC-METHOD">recovery_init_sync_method</a> pour plus d'informations
       sur les points importants à connaître lors de l'utilisation de
       <code class="literal">syncfs</code>.
      </p><p>
       Cette option n'a aucun effet quand <code class="option">--no-sync</code> est
       utilisé.
      </p></dd><dt><span class="term"><code class="option">-v</code><br /></span><span class="term"><code class="option">--verbose</code></span></dt><dd><p>
       Active l'affichage verbeux. Affichera tous les fichiers vérifiés.
      </p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">pg_checksums</span> puis
       quitte.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">pg_checksums</span> puis quitte.
      </p></dd></dl></div><p>
  </p></div>

## Environnement { id="id-1.9.5.5.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGDATA</code></span></dt><dd><p>
      Indique le répertoire de stockage de l'instance de bases de
      données ; peut être surchargé avec l'option <code class="option">-D</code>.
     </p></dd><dt><span class="term"><code class="envar">PG_COLOR</code></span></dt><dd><p>
      Indique s'il faut utiliser la couleur dans les messages de diagnostic.
      Les valeurs possibles sont <code class="literal">always</code>,
      <code class="literal">auto</code>, <code class="literal">never</code>.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.5.5.8" }

<div class="pgContent"><p>
   Activer les sommes de contrôle sur une grosse instance peut potentiellement
   prendre un long moment. Pendant cette opération, l'instance ou tout autre
   programme écrivant dans le répertoire des données ne peuvent pas être
   actifs. Dans le cas contraire, des pertes de données pourraient se produire.
  </p><p>
   Lors de l'utilisation de la réplication avec des outils qui copient
   directement les blocs des fichiers des relations (par exemple
   <a class="xref" href="app-pgrewind.html" title="pg_rewind"><span class="refentrytitle"><span class="application">pg_rewind</span></span></a>), l'activation ou la désactivation des
   sommes de contrôle peut mener à des corruptions de pages sous la forme de
   sommes de contrôle incorrectes si l'opération n'est pas menée de manière
   cohérente sur l'ensemble des nœuds. Lors de l'activation ou de la
   désactivation des sommes de contrôle dans un environnement répliqué, il est
   donc recommandé d'arrêter toutes les instances avant de les transformer une
   à une. Détruire toutes les instances secondaires, effectuant l'opération
   sur l'instance principale pour finalement recréer les secondaires de zéro
   est également considéré comme sûr.
  </p><p>
   Si <span class="application">pg_checksums</span> est annulé ou tué lors de
   l'activation ou de la désactivation des sommes de contrôle, la
   configuration des sommes de contrôle des fichiers de l'instance reste
   inchangée, et <span class="application">pg_checksums</span> peut être relancé
   pour effectuer à nouveau la même opération.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pgarchivecleanup.html" title="pg_archivecleanup"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> pg_archivecleanup</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="reference-server.html" title="Applications relatives au serveur PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/app-pgchecksums.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="app-pgcontroldata.html" title="pg_controldata">pg_controldata <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/app-pgchecksums.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/pg_checksums.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
