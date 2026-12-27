---
title: "oid2name"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib-prog.html">Programmes supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="contrib-prog-client.html">Applications clients</a></span> » <span class="breadcrumb-node">oid2name</span><div class="supported-versions">Supported Versions: <a href="../18/oid2name.html">18</a> / <a href="../17/oid2name.html">17</a> / <a href="../16/oid2name.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-prog-client.html" title="G.1. Applications clients">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib-prog-client.html" title="G.1. Applications clients">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="vacuumlo.html" title="vacuumlo">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">G.1. Applications clients </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">vacuumlo</span></td></tr></table></div><a id="OID2NAME"></a><div class="titlepage"></div><a id="id-1.11.8.4.3.1" class="indexterm"></a></div>

## <span class="refentrytitle">oid2name</span>

<div class="pgContent"><p>oid2name — résoudre les OID et les noms de fichiers dans le répertoire des
   données de <span class="productname">PostgreSQL</span></p></div>

## Synopsis

<div class="pgContent"><div class="cmdsynopsis"><p id="id-1.11.8.4.3.4.1"><code class="command">oid2name</code> [<em class="replaceable"><code>option</code></em>...]</p></div></div>

## Description { id="id-1.11.8.4.3.5" }

<div class="pgContent"><p>
   <span class="application">oid2name</span> est un outil qui aide les
   administrateurs à examiner la structure des fichiers utilisée par
   PostgreSQL. Pour l'utiliser, vous devez connaître la structure de
   fichiers utilisée de la base de données. Elle est décrite dans <a class="xref" href="storage.html" title="Chapitre 73. Stockage physique de la base de données">Chapitre 73</a>.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Le nom <span class="quote">« <span class="quote">oid2name</span> »</span> est historique, et est maintenant plutôt
    contradictoire car la plupart du temps, quand vous l'utiliserez, vous
    aurez besoin de connaître les numéros des filenode des tables (qui sont le
    nom des fichiers visibles dans les répertoires des bases de données).
    Assurez-vous de bien comprendre la différence entre les OID des tables et
    leur filenode !
   </p></div><p>
   <span class="application">oid2name</span> se connecte à une base de données cible
   et extrait OID, filenode, et/ou nom de table. Vous pouvez aussi afficher
   les OID des bases et des tablespaces.
  </p></div>

## Options { id="id-1.11.8.4.3.6" }

<div class="pgContent"><p>
   <span class="application">oid2name</span> accepte les arguments suivants en ligne
   de commande :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-f <em class="replaceable"><code>filenode</code></em></code><br /></span><span class="term"><code class="option">--filenode=<em class="replaceable"><code>filenode</code></em></code></span></dt><dd><p>affiche des informations sur la table identifiée par
       <em class="replaceable"><code>filenode</code></em></p></dd><dt><span class="term"><code class="option">-i</code><br /></span><span class="term"><code class="option">--indexes</code></span></dt><dd><p>inclut les index et séquences dans la liste</p></dd><dt><span class="term"><code class="option">-o <em class="replaceable"><code>oid</code></em></code><br /></span><span class="term"><code class="option">--oid=<em class="replaceable"><code>oid</code></em></code></span></dt><dd><p>affiche des informations sur la table d'OID
       <em class="replaceable"><code>oid</code></em></p></dd><dt><span class="term"><code class="option">-q</code><br /></span><span class="term"><code class="option">--quiet</code></span></dt><dd><p>omet les en-têtes (utile pour scripter)</p></dd><dt><span class="term"><code class="option">-s</code><br /></span><span class="term"><code class="option">--tablespaces</code></span></dt><dd><p>affiche les OID des tablespaces</p></dd><dt><span class="term"><code class="option">-S</code><br /></span><span class="term"><code class="option">--system-objects</code></span></dt><dd><p>inclut les objets systèmes (ceux compris dans les schémas
       <code class="option">information_schema</code>, <code class="option">pg_toast</code> et
       <code class="option">pg_catalog</code>)
      </p></dd><dt><span class="term"><code class="option">-t <em class="replaceable"><code>tablename_pattern</code></em></code><br /></span><span class="term"><code class="option">--table=<em class="replaceable"><code>tablename_pattern</code></em></code></span></dt><dd><p>affiche des informations sur les tables dont le nom
       correspond au motif <em class="replaceable"><code>motif_nom_table</code></em></p></dd><dt><span class="term"><code class="option">-V</code><br /></span><span class="term"><code class="option">--version</code></span></dt><dd><p>
       Affiche la version d'<span class="application">oid2name</span>, puis quitte.
      </p></dd><dt><span class="term"><code class="option">-x</code><br /></span><span class="term"><code class="option">--extended</code></span></dt><dd><p>affiche plus d'informations sur chaque objet
       affiché : nom du tablespace, nom du schéma et OID
      </p></dd><dt><span class="term"><code class="option">-?</code><br /></span><span class="term"><code class="option">--help</code></span></dt><dd><p>
       Affiche l'aide sur les arguments en ligne de commande de
       <span class="application">oid2name</span>, puis quitte.
      </p></dd></dl></div><p>
  </p><p>
   <span class="application">oid2name</span> accepte aussi les arguments suivants
   sur la ligne de commande, en tant que paramètres de connexion :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="option">-d <em class="replaceable"><code>nom_base</code></em></code><br /></span><span class="term"><code class="option">--dbname=<em class="replaceable"><code>nom_base</code></em></code></span></dt><dd><p>base de données où se connecter</p></dd><dt><span class="term"><code class="option">-h <em class="replaceable"><code>hôte</code></em></code><br /></span><span class="term"><code class="option">--host=<em class="replaceable"><code>hôte</code></em></code></span></dt><dd><p>hôte du serveur de base de données</p></dd><dt><span class="term"><code class="option">-H <em class="replaceable"><code>host</code></em></code></span></dt><dd><p>hôte du serveur de base de données. L'utilisation de ce
       paramètre est <span class="emphasis"><em>dépréciée</em></span> à compter de
       <span class="productname">PostgreSQL</span> 12.</p></dd><dt><span class="term"><code class="option">-p <em class="replaceable"><code>port</code></em></code><br /></span><span class="term"><code class="option">--port=<em class="replaceable"><code>port</code></em></code></span></dt><dd><p>port du serveur de base de données</p></dd><dt><span class="term"><code class="option">-U <em class="replaceable"><code>nom_utilisateur</code></em></code><br /></span><span class="term"><code class="option">--username=<em class="replaceable"><code>nom_utilisateur</code></em></code></span></dt><dd><p>nom d'utilisateur pour la connexion</p></dd></dl></div><p>
  </p><p>
   Pour afficher des tables spécifiques, sélectionnez les tables à afficher en
   utilisant <code class="option">-o</code>, <code class="option">-f</code> et/ou
   <code class="option">-t</code>. <code class="option">-o</code> prend un OID, <code class="option">-f</code>
   prend un filenode, et <code class="option">-t</code> prend un nom de table (en fait,
   c'est un modèle de type <code class="literal">LIKE</code>, donc vous pouvez utiliser
   <code class="literal">foo%</code> par exemple). Vous pouvez utiliser autant d'options
   que vous le souhaitez, et la liste incluera tous les objets en se basant
   sur chaque option. Mais notez que ces options peuvent seulement afficher
   des objets appartenant à la base de données indiquée par l'option
   <code class="option">-d</code>.
  </p><p>
   Si vous n'utilisez pas <code class="option">-o</code>, <code class="option">-f</code> et
   <code class="option">-t</code>, mais que vous passez l'option <code class="option">-d</code>,
   cela listera toutes les tables dans la base nommée par l'option
   <code class="option">-d</code>. Dans ce mode, les options <code class="option">-S</code> et
   <code class="option">-i</code> contrôlent ce qui est listé.
  </p><p>
   Si vous ne passez pas non plus <code class="option">-d</code>, cela affichera une
   liste des OID de bases de données. Autrement, vous pouvez passer l'option
   <code class="option">-s</code> pour obtenir une liste des tablespaces.
  </p></div>

## Environnement { id="id-1.11.8.4.3.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="envar">PGHOST</code><br /></span><span class="term"><code class="envar">PGPORT</code><br /></span><span class="term"><code class="envar">PGUSER</code></span></dt><dd><p>
      Paramètres de connexion par défaut.
     </p></dd></dl></div><p>
   Cet utilitaire, comme la plupart des autres utilitaires
   <span class="productname">PostgreSQL</span>, utilise également les variables
   d'environnement supportées par <span class="application">libpq</span> (voir <a class="xref" href="libpq-envars.html" title="34.15. Variables d'environnement">Section 34.15</a>).
  </p><p>
   La variable d'environnement <code class="envar">PG_COLOR</code> indique s'il
   faut utiliser la couleur dans les messages de diagnostic. Les valeurs
   possibles sont <code class="literal">always</code>, <code class="literal">auto</code> et
   <code class="literal">never</code>.
  </p></div>

## Notes { id="id-1.11.8.4.3.8" }

<div class="pgContent"><p>
   <span class="application">oid2name</span> requiert une base de données en cours
   d'exécution avec des catalogues systèmes non corrompus. Du coup, son
   utilisation est assez limitée si le but est de restaurer certains objets
   après une corruption importante de la base de données.
  </p></div>

## Exemples { id="id-1.11.8.4.3.9" }

<div class="pgContent"><pre class="screen">
$ # quelles sont les bases disponibles ?
$ oid2name
All databases:
    Oid  Database Name  Tablespace
----------------------------------
  17228       alvherre  pg_default
  17255     regression  pg_default
  17227      template0  pg_default
      1      template1  pg_default

$ oid2name -s
All tablespaces:
     Oid  Tablespace Name
-------------------------
    1663       pg_default
    1664        pg_global
  155151         fastdisk
  155152          bigdisk

$ # OK, jetons un œil à la base alvherre
$ cd $PGDATA/base/17228

$ # récupérons les 10 premiers objets de la base dans le tablespace par défaut
$ # et triés par taille
$ ls -lS * | head -10
-rw-------  1 alvherre alvherre 136536064 sep 14 09:51 155173
-rw-------  1 alvherre alvherre  17965056 sep 14 09:51 1155291
-rw-------  1 alvherre alvherre   1204224 sep 14 09:51 16717
-rw-------  1 alvherre alvherre    581632 sep  6 17:51 1255
-rw-------  1 alvherre alvherre    237568 sep 14 09:50 16674
-rw-------  1 alvherre alvherre    212992 sep 14 09:51 1249
-rw-------  1 alvherre alvherre    204800 sep 14 09:51 16684
-rw-------  1 alvherre alvherre    196608 sep 14 09:50 16700
-rw-------  1 alvherre alvherre    163840 sep 14 09:50 16699
-rw-------  1 alvherre alvherre    122880 sep  6 17:51 16751

$ # à quoi correspond le fichier 155173 ?
$ oid2name -d alvherre -f 155173
From database "alvherre":
  Filenode  Table Name
----------------------
    155173    accounts

$ # vous pouvez demander plus d'un objet à la fois
$ oid2name -d alvherre -f 155173 -f 1155291
From database "alvherre":
  Filenode     Table Name
-------------------------
    155173       accounts
   1155291  accounts_pkey

$ # vous pouvez mélanger les options et obtenir plus de détails avec -x
$ oid2name -d alvherre -t accounts -f 1155291 -x
From database "alvherre":
  Filenode     Table Name      Oid  Schema  Tablespace
------------------------------------------------------
    155173       accounts   155173  public  pg_default
   1155291  accounts_pkey  1155291  public  pg_default

$ # affiche l'espace disque pour chaque objet d'une base de données
$ du [0-9]* |
&gt; while read SIZE FILENODE
&gt; do
&gt;   echo "$SIZE       `oid2name -q -d alvherre -i -f $FILENODE`"
&gt; done
16            1155287  branches_pkey
16            1155289  tellers_pkey
17561            1155291  accounts_pkey
...

$ # pareil, mais trié par taille
$ du [0-9]* | sort -rn | while read SIZE FN
&gt; do
&gt;   echo "$SIZE   `oid2name -q -d alvherre -f $FN`"
&gt; done
133466             155173    accounts
17561            1155291  accounts_pkey
1177              16717  pg_proc_proname_args_nsp_index
...

$ # Si vous voulez voir ce qu'il y a dans un tablespace, utilisez le répertoire
$ # pg_tblspc
$ cd $PGDATA/pg_tblspc
$ oid2name -s
All tablespaces:
     Oid  Tablespace Name
-------------------------
    1663       pg_default
    1664        pg_global
  155151         fastdisk
  155152          bigdisk

$ # quelle base de données a des objets dans le tablespace "fastdisk" ?
$ ls -d 155151/*
155151/17228/  155151/PG_VERSION

$ # Oh, quelle était la base de données 17228 ?
$ oid2name
All databases:
    Oid  Database Name  Tablespace
----------------------------------
  17228       alvherre  pg_default
  17255     regression  pg_default
  17227      template0  pg_default
      1      template1  pg_default

$ # Voyons si quels objets de cette base sont dans ce tablespace.
$ cd 155151/17228
$ ls -l
total 0
-rw-------  1 postgres postgres 0 sep 13 23:20 155156

$ # OK, c'est une table très petite, mais laquelle est-ce ?
$ oid2name -d alvherre -f 155156
From database "alvherre":
  Filenode  Table Name
----------------------
    155156         foo
  </pre></div>

## Auteur { id="id-1.11.8.4.3.10" }

<div class="pgContent"><p>
   B. Palmer <code class="email">&lt;<a class="email" href="mailto:bpalmer@crimelabs.net">bpalmer@crimelabs.net</a>&gt;</code>
  </p></div>
