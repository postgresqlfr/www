---
title: "pg_verifybackup"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="reference-client.html">Applications client de PostgreSQL</a></span> » <span class="breadcrumb-node"><span class="application">pg_verifybackup</span></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/app-pgverifybackup.html">17</a> / <a href="../16/app-pgverifybackup.html">16</a> / <a href="../15/app-pgverifybackup.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="app-pgrestore.html" title="pg_restore">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference-client.html" title="Applications client de PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-psql.html" title="psql">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top"><span class="application">pg_restore</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">psql</span></td></tr></table></div><a id="APP-PGVERIFYBACKUP"></a><div class="titlepage"></div><a id="id-1.9.4.20.1" class="indexterm"></a></div>

## <span class="refentrytitle"><span class="application">pg\_verifybackup</span></span>

<div class="pgContent"><p>pg_verifybackup — 
   Vérifie l'intégrité d'une sauvegarde de base d'une instance
   <span class="productname">PostgreSQL</span>
  </p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.9.4.20.4.1"><code class="command">pg_verifybackup</code> [<em class="replaceable"><code>option</code></em>...]</p></div></div>

## Description { id="id-1.9.4.20.5" }

<div class="pgContent"><p>
   <span class="application">pg_verifybackup</span> est utilisé pour contrôler
   l'intégrité d'une sauvegarde d'une instance effectuée avec
   <code class="command">pg_basebackup</code>, grâce au manifeste de sauvegarde
   (<code class="literal">backup_manifest</code>) généré par le serveur au moment de la
   sauvegarde de base. La sauvegarde peut être stockée au format « plain » ou au
   format « tar » ; cela inclut les sauvegardes au format tar compressées avec
   n'importe quel algorithme supporté par <span class="application">pg_basebackup</span>.
   Cependant, à l'heure actuelle, la vérification des <code class="literal">WAL</code> est prise
   en charge uniquement pour les sauvegardes au format « plain ». Par conséquent, si la
   sauvegarde est stockée au format « tar », l'option <code class="literal">-n, --no-parse-wal</code>
   doit être utilisée.
  </p><p>
   Notez que la validation effectuée par
   <span class="application">pg_verifybackup</span> n'effectue pas toutes les
   vérifications effectuées par un serveur qui cherche à utiliser cette
   sauvegarde, et ne pourrait pas le faire. Même si vous utilisez cet outil,
   vous devez toujours procéder à des tests de restauration, vérifier que les
   bases de données résultantes fonctionnent comme prévu, et semblent contenir
   les bonnes données. Cependant, <span class="application">pg_verifybackup</span>
   peut détecter de nombreux problèmes courants, dus au stockage ou une erreur
   de l'utilisateur.
  </p><p>
   La vérification de sauvegarde s'effectue en quatre étapes. Premièrement,
   <code class="literal">pg_verifybackup</code> lit le fichier
   <code class="literal">backup_manifest</code>. S'il n'existe pas, ne peut être lu, est
   malformé, ne correspond pas à l'identifiant du système avec un
   <code class="filename">pg_control</code> du répertoire de sauvegarde, ou échoue à la
   vérification avec sa propre somme de contrôle interne,
   <code class="literal">pg_verifybackup</code> quittera avec une erreur fatale.
  </p><p>
   Deuxièmement, <code class="literal">pg_verifybackup</code> tentera de vérifier que
   les fichiers de données en place sur le disque à ce moment sont exactement
   les mêmes que les fichiers que le serveur voulait envoyer, à quelques
   exceptions près listées plus bas. Les fichiers en trop ou manquants seront
   détectés, avec quelques exceptions. Cette étape ignore la présence ou la
   modification de <code class="literal">postgresql.auto.conf</code>,
   <code class="literal">standby.signal</code>, et <code class="literal">recovery.signal</code>,
   car il est prévisible que la procédure de sauvegarde les crée ou les
   modifie. Il n'y aura pas non plus de plainte à propos d'un fichier
   <code class="literal">backup_manifest</code> dans le répertoire cible, ou quoi que ce
   soit dans <code class="literal">pg_wal</code>, bien que ces fichiers ne soient pas
   listés dans le manifeste de sauvegarde. Seuls les fichiers sont
   contrôlés ; la présence ou l'absence des répertoires n'est pas
   vérifiée, ou indirectement : si un répertoire manque, tout fichier
   qu'il aurait dû contenir sera forcément porté manquant.
  </p><p>
   Ensuite, <code class="literal">pg_verifybackup</code> calcule les sommes de contrôle
   de tous les fichiers, les compare aux valeurs du manifeste, et émet des
   erreurs pour tous les fichiers où la somme de contrôle calculée ne
   correspond pas à celle du manifeste. Cette étape n'est pas effectuée pour
   les fichiers qui ont produit des erreurs à l'étape précédente, puisqu'il
   est déjà connu qu'ils sont problématiques. Les fichiers ignorés à l'étape
   précédente sont aussi ignorés à celle-ci.
  </p><p>
   Enfin, <code class="literal">pg_verifybackup</code> va utiliser le manifeste pour
   vérifier que les enregistrements des journaux de transaction nécessaires à
   la restauration de la sauvegarde sont présents, et peuvent être lus et
   analysés. Le <code class="literal">backup_manifest</code> contient des informations
   sur les enregistrements nécessaires des journaux.
   <code class="literal">pg_verifybackup</code> les utilise pour invoquer
   <code class="literal">pg_waldump</code> et analyser les journaux. L'option
   <code class="literal">--quiet</code> peut être utilisée pour que
   <code class="literal">pg_waldump</code> ne renvoie que les erreurs, sans générer
   d'autre sortie. Bien qu'à ce niveau les vérifications soient suffisantes
   pour détecter les problèmes évidents, comme des fichiers manquants ou une
   somme de contrôle incohérente, elles ne sont pas assez complètes pour
   détecter tous les problèmes possibles pouvant arriver lors d'une tentative
   de restauration. Par exemple, un bug du serveur générant des journaux de
   transaction avec les bonnes sommes de contrôle, mais spécifiant des
   opérations absurdes, ne peut être détecté par cette méthode.
  </p><p>
   Notez que s'il y a des fichiers WAL en plus, non nécessaires pour restaurer
   la sauvegarde, ils ne seront pas vérifiés par cet outil, bien qu'un appel
   séparé à <code class="literal">pg_waldump</code> permet de le faire. Notez aussi que
   la vérification des journaux est spécifique à chaque version : vous
   devez utiliser la version de <code class="literal">pg_verifybackup</code>, et donc de
   <code class="literal">pg_waldump</code>, qui correspond à la sauvegarde à vérifier.
   En revanche, les tests d'intégrité des fichiers devraient fonctionner avec
   toutes les versions du serveur qui génèrent un fichier
   <code class="literal">backup_manifest</code>.
  </p></div>

## Options { id="id-1.9.4.20.6" }

<div class="pgContent"><p>
   <span class="application">pg_verifybackup</span> accepte les arguments suivants
   en ligne de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-e</code><br /></span><span class="term"><code class="option">--exit-on-error</code></span></dt><dd><p>
       Sort dès qu'un problème avec la sauvegarde est détecté. Si cette
       option n'est pas spécifiée, <code class="literal">pg_verifybackup</code> va
       continuer à vérifier la sauvegarde après la détection d'un problème,
       et rapportera tous les problèmes en tant qu'erreurs.
      </p></dd><dt><span class="term"><code class="option">-F <em class="replaceable"><code>format</code></em></code><br /></span><span class="term"><code class="option">--format=<em class="replaceable"><code>format</code></em></code></span></dt><dd><p>
       Spécifie le format de la sauvegarde. <em class="replaceable"><code>format</code></em>
       peut être l'un des suivants :

       </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">p</code><br /></span><span class="term"><code class="literal">plain</code></span></dt><dd><p>
           La sauvegarde se compose de fichiers simples avec la même disposition que le
           répertoire de données et les tablespaces du serveur source.
          </p></dd><dt><span class="term"><code class="literal">t</code><br /></span><span class="term"><code class="literal">tar</code></span></dt><dd><p>
           La sauvegarde se compose de fichiers tar, qui peuvent être compressés.
           Une sauvegarde valide inclut le répertoire de données principal dans un fichier nommé
           <code class="filename">base.tar</code>, les fichiers WAL dans
           <code class="filename">pg_wal.tar</code> et des fichiers tar distincts pour
           chaque tablespace, nommés d'après l'OID de ce tablespace. Si la sauvegarde
           est compressée, l'extension de compression correspondante est ajoutée à la
           fin de chaque nom de fichier.
          </p></dd></dl></div></dd><dt><span class="term"><code class="option">-i <em class="replaceable"><code>path</code></em></code><br /></span><span class="term"><code class="option">--ignore=<em class="replaceable"><code>path</code></em></code></span></dt><dd><p>
       Ignore le fichier ou répertoire spécifié (à exprimer avec un chemin
       relatif), lors de la comparaison des fichiers effectivement dans la
       sauvegarde avec ceux listés dans le fichier
       <code class="literal">backup_manifest</code>. Si un répertoire est spécifié,
       cette option affecte toute l'arborescence en-dessous. Les plaintes sur
       des fichiers excédentaires ou manquants, des différences de taille, ou
       des incohérences de sommes de contrôle, seront supprimées si le chemin
       relatif correspond à celui spécifié. Cette option peut être répétée
       plusieurs fois.
      </p></dd><dt><span class="term"><code class="option">-m <em class="replaceable"><code>path</code></em></code><br /></span><span class="term"><code class="option">--manifest-path=<em class="replaceable"><code>path</code></em></code></span></dt><dd><p>
       Utiliser le fichier manifeste au chemin spécifié, plutôt que celui à
       la racine du répertoire de sauvegarde.
      </p></dd><dt><span class="term"><code class="option">-n</code><br /></span><span class="term"><code class="option">--no-parse-wal</code></span></dt><dd><p>
       N'essaie pas d'analyser les journaux de transactions nécessaires à la
       restauration de la sauvegarde.
      </p></dd><dt><span class="term"><code class="option">-P</code><br /></span><span class="term"><code class="option">--progress</code></span></dt><dd><p>
       Active le statut de progression. L'activer va afficher un rapport de
       progression lors de la vérification des sommes de contrôle.
      </p><p>
       This option cannot be used together with the option
       <code class="option">--quiet</code>.
      </p></dd><dt><span class="term"><code class="option">-q</code><br /></span><span class="term"><code class="option">--quiet</code></span></dt><dd><p>
       N'affiche rien si la sauvegarde est vérifiée avec succès.
      </p></dd><dt><span class="term"><code class="option">-s</code><br /></span><span class="term"><code class="option">--skip-checksums</code></span></dt><dd><p>
       Ne vérifie pas les sommes de contrôle. La présence ou l'absence des
       fichiers et leur taille sera toujours contrôlée. C'est beaucoup plus
       rapide, car il n'y a pas besoin de lire les fichiers eux-mêmes.
      </p></dd><dt><span class="term"><code class="option">-w <em class="replaceable"><code>path</code></em></code><br /></span><span class="term"><code class="option">--wal-directory=<em class="replaceable"><code>path</code></em></code></span></dt><dd><p>
       Essaie d'analyser les fichiers WAL stockés dans le répertoire indiqué,
       plutôt que ceux dans <code class="literal">pg_wal</code>. Ce peut être utile si
       la sauvegarde est stockée dans un emplacement différent des archives
       des journaux.
      </p></dd></dl></div><p>
  </p><p>
   D'autres options sont disponibles :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version de <span class="application">pg_verifybackup</span> et
       sort.
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande
       de <span class="application">pg_verifybackup</span>,
       puis sort.
      </p></dd></dl></div><p>
  </p></div>

## Exemples { id="id-1.9.4.20.7" }

<div class="pgContent"><p>
   Pour créer une sauvegarde de base du serveur sur
   <code class="literal">mydbserver</code>, et vérifier son intégrité :
   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>pg_basebackup -h mydbserver -D /usr/local/pgsql/data</code></strong>
<code class="prompt">$</code> <strong class="userinput"><code>pg_verifybackup /usr/local/pgsql/data</code></strong>
   </pre><p>
  </p><p>
   Pour créer une sauvegarde de base du serveur sur
   <code class="literal">mydbserver</code>, déplacer le manifeste hors du répertoire de
   la sauvegarde, et vérifier l'intégrité de la sauvegarde :
   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>pg_basebackup -h mydbserver -D /usr/local/pgsql/backup1234</code></strong>
<code class="prompt">$</code> <strong class="userinput"><code>mv /usr/local/pgsql/backup1234/backup_manifest /my/secure/location/backup_manifest.1234</code></strong>
<code class="prompt">$</code> <strong class="userinput"><code>pg_verifybackup -m /my/secure/location/backup_manifest.1234 /usr/local/pgsql/backup1234</code></strong>
   </pre><p>
  </p><p>
   Pour vérifier une sauvegarde, tout en ignorant un fichier ajouté
   manuellement au répertoire de sauvegarde, et aussi sauter la vérification
   des sommes de contrôle :
   </p><pre class="screen">
<code class="prompt">$</code> <strong class="userinput"><code>pg_basebackup -h mydbserver -D /usr/local/pgsql/data</code></strong>
<code class="prompt">$</code> <strong class="userinput"><code>edit /usr/local/pgsql/data/note.to.self</code></strong>
<code class="prompt">$</code> <strong class="userinput"><code>pg_verifybackup --ignore=note.to.self --skip-checksums /usr/local/pgsql/data</code></strong>
   </pre><p>
  </p></div>

## Voir aussi { id="id-1.9.4.20.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-pgbasebackup.html" title="pg_basebackup"><span class="refentrytitle"><span class="application">pg_basebackup</span></span></a></span></div>
