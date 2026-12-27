---
title: "pg_checksums"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-server.html">Applications relatives au serveur PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_checksums</span></span><div class="supported-versions">Supported Versions: <a href="../18/app-pgchecksums.html">18</a> / <strong>17</strong> / <a href="../16/app-pgchecksums.html">16</a> / <a href="../15/app-pgchecksums.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pgarchivecleanup.html" title="pg_archivecleanup">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-server.html" title="Applications relatives au serveur PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-pgcontroldata.html" title="pg_controldata">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">pg_archivecleanup</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">pg_controldata</span></td></tr></table></div><a id="APP-PGCHECKSUMS"></a><div class="titlepage"></div><a id="id-1.9.5.5.1" class="indexterm"></a></div>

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
  </p></div>
