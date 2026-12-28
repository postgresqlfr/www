---
title: "36.18. Outils de construction d'extension"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Outils de construction d'extension</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/extend-pgxs.html">17</a> / <a href="../16/extend-pgxs.html">16</a> / <a href="../15/extend-pgxs.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="extend-extensions.html" title="36.17. Empaqueter des objets dans une extension"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 36.17. Empaqueter des objets dans une extension</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="extend.html" title="Chapitre 36. Étendre SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/extend-pgxs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="triggers.html" title="Chapitre 37. Triggers (triggers)">Chapitre 37. Triggers (triggers) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 36\.18\. Outils de construction d'extension { id="EXTEND-PGXS" }

<div class="pgContent"><a id="id-1.8.3.21.2" class="indexterm"></a><p>
   Si vous comptez distribuer vos propres modules d'extension <span class="productname">PostgreSQL</span>,
   la mise en œuvre d'un système de construction multiplateforme sera réellement difficile.
   Cependant, <span class="productname">PostgreSQL</span> met à disposition des outils pour construire
   des extensions, appelés <acronym class="acronym">PGXS</acronym>, permettant à de simples extensions d'être
   construites sur un serveur déjà installé. <acronym class="acronym">PGXS</acronym> est principalement destiné
   aux extensions qui incluent du code C, bien qu'il puisse être utilisé aussi pour des extensions composées
   exclusivement de code SQL. <acronym class="acronym">PGXS</acronym> n'a pas toutefois été conçu pour être un framework
   de construction universel qui pourrait construire tout logiciel s'interfaçant avec <span class="productname">PostgreSQL</span>.
   Il automatise simplement des règles de construction communes pour des extensions simples. Pour des paquetages
   plus complexes, vous aurez toujours besoin d'écrire vos propres systèmes de construction.
  </p><p>
   Pour utiliser le système <acronym class="acronym">PGXS</acronym> pour votre extension, vous
   devez écrire un simple makefile. Dans ce makefile, vous devez définir
   plusieurs variables et inclure le makefile de <acronym class="acronym">PGXS</acronym>.
   Voici un exemple qui construit une extension nommée
   <code class="literal">isbn_issn</code>, qui consiste en une bibliothèque qui contient
   du code C, un fichier de contrôle d'extension, un script SQL, un fichier
   d'en-tête (seulement nécessaire si les autres modules pourraient avoir
   besoin d'accéder aux fonctions de l'extension sans passer par le SQL) et
   une documentation texte :
   </p><pre class="programlisting">
MODULES = isbn_issn
EXTENSION = isbn_issn
DATA = isbn_issn--1.0.sql
DOCS = README.isbn_issn
HEADERS_isbn_issn = isbn_issn.h

PG_CONFIG = pg_config
PGXS := $(shell $(PG_CONFIG) --pgxs)
include $(PGXS)
   </pre><p>
   Les trois dernières lignes devraient toujours être les mêmes. En début de fichier, vous pouvez assigner des variables
   ou ajouter des règles <span class="application">make</span> personnalisées.
  </p><p>
   Définissez une de ces trois variables pour spécifier ce qui est construit :

   </p><div class="variablelist"><dl class="variablelist"><dt id="EXTEND-PGXS-MODULES"><span class="term"><code class="varname">MODULES</code></span> <a href="#EXTEND-PGXS-MODULES" class="id_link">#</a></dt><dd><p>
       liste des bibliothèques à construire depuis les fichiers sources communs (ne pas inclure les suffixes de bibliothèques dans la liste)
      </p></dd><dt id="EXTEND-PGXS-MODULE-BIG"><span class="term"><code class="varname">MODULE_big</code></span> <a href="#EXTEND-PGXS-MODULE-BIG" class="id_link">#</a></dt><dd><p>
       Une bibliothèque à construire depuis plusieurs fichiers source
       (listez les fichiers objets dans la variable <code class="varname">OBJS</code>).
      </p></dd><dt id="EXTEND-PGXS-PROGRAM"><span class="term"><code class="varname">PROGRAM</code></span> <a href="#EXTEND-PGXS-PROGRAM" class="id_link">#</a></dt><dd><p>
       Un programme exécutable à construire
       (listez les fichiers objet dans la variable <code class="varname">OBJS</code>).
      </p></dd></dl></div><p>

   Les variables suivantes peuvent aussi être définies :

   </p><div class="variablelist"><dl class="variablelist"><dt id="EXTEND-PGXS-EXTENSION"><span class="term"><code class="varname">EXTENSION</code></span> <a href="#EXTEND-PGXS-EXTENSION" class="id_link">#</a></dt><dd><p>
       Nom(s) de l'extension ; pour chaque nom, vous devez fournir un fichier
       <code class="literal"><em class="replaceable"><code>extension</code></em>.control</code>,
       qui sera installé dans le répertoire
       <code class="literal"><em class="replaceable"><code>prefix</code></em>/share/extension</code>
      </p></dd><dt id="EXTEND-PGXS-MODULEDIR"><span class="term"><code class="varname">MODULEDIR</code></span> <a href="#EXTEND-PGXS-MODULEDIR" class="id_link">#</a></dt><dd><p>
       Sous-répertoire de <code class="literal"><em class="replaceable"><code>prefix</code></em>/share</code>
       dans lequel les fichiers DATA et DOCS seront installés
       (s'il n'est pas défini, la valeur par défaut est <code class="literal">extension</code> si
       <code class="varname">EXTENSION</code> est défini et <code class="literal">contrib</code> dans le cas
       contraire)
      </p></dd><dt id="EXTEND-PGXS-DATA"><span class="term"><code class="varname">DATA</code></span> <a href="#EXTEND-PGXS-DATA" class="id_link">#</a></dt><dd><p>
       Fichiers divers à installer dans <code class="literal"><em class="replaceable"><code>prefix</code></em>/share/$MODULEDIR</code>
      </p></dd><dt id="EXTEND-PGXS-DATA-BUILT"><span class="term"><code class="varname">DATA_built</code></span> <a href="#EXTEND-PGXS-DATA-BUILT" class="id_link">#</a></dt><dd><p>
       Fichiers divers à installer dans
       <code class="literal"><em class="replaceable"><code>prefix</code></em>/share/$MODULEDIR</code>,
       qui nécessitent d'être construit au préalable
      </p></dd><dt id="EXTEND-PGXS-DATA-TSEARCH"><span class="term"><code class="varname">DATA_TSEARCH</code></span> <a href="#EXTEND-PGXS-DATA-TSEARCH" class="id_link">#</a></dt><dd><p>
       Fichiers divers à installer dans
       <code class="literal"><em class="replaceable"><code>prefix</code></em>/share/tsearch_data</code>
      </p></dd><dt id="EXTEND-PGXS-DOCS"><span class="term"><code class="varname">DOCS</code></span> <a href="#EXTEND-PGXS-DOCS" class="id_link">#</a></dt><dd><p>
       Fichiers divers à installer dans
       <code class="literal"><em class="replaceable"><code>prefix</code></em>/doc/$MODULEDIR</code>
      </p></dd><dt id="EXTEND-PGXS-HEADERS"><span class="term"><code class="varname">HEADERS</code><br /></span><span class="term"><code class="varname">HEADERS_built</code></span> <a href="#EXTEND-PGXS-HEADERS" class="id_link">#</a></dt><dd><p>
       Fichiers pour (en option construire et) installer sous
       <code class="literal"><em class="replaceable"><code>prefix</code></em>/include/server/$MODULEDIR/$MODULE_big</code>.
      </p><p>
       Contrairement à <code class="literal">DATA_built</code>, les fichiers dans
       <code class="literal">HEADERS_built</code> ne sont pas supprimés par la cible
       <code class="literal">clean</code> ; si vous voulez les supprimer, ajoutez
       les aussi à <code class="literal">EXTRA_CLEAN</code> ou ajoutez vos propres
       règles pour le faire.
      </p></dd><dt id="EXTEND-PGXS-HEADERS-MODULE"><span class="term"><code class="varname">HEADERS_$MODULE</code><br /></span><span class="term"><code class="varname">HEADERS_built_$MODULE</code></span> <a href="#EXTEND-PGXS-HEADERS-MODULE" class="id_link">#</a></dt><dd><p>
       fichiers à installer (après la construction si indiqué) sous
       <code class="literal"><em class="replaceable"><code>prefix</code></em>/include/server/$MODULEDIR/$MODULE</code>,
       où <code class="literal">$MODULE</code> doit être un nom de module utilisé dans
       <code class="literal">MODULES</code> ou <code class="literal">MODULE_big</code>.
      </p><p>
       Contrairement à <code class="literal">DATA_built</code>, les fichiers dans
       <code class="literal">HEADERS_built_$MODULE</code> ne sont pas supprimées par la
       cible <code class="literal">clean</code> ; si vous voulez les supprimer,
       ajoutez les aussi à <code class="literal">EXTRA_CLEAN</code> ou ajoutez vos
       propres règles pour le faire.
      </p><p>
       Il est autorisé d'utiliser les deux variables pour le même module ou
       toute combinaison, sauf si vous avez deux noms de module dans la liste
       <code class="literal">MODULES</code> qui diffèrent seulement par la présence d'un
       préfixe <code class="literal">built_</code>, qui causerait une ambiguité. Dans ce
       cas (peu) probable, vous devez utiliser seulement les variables
       <code class="literal">HEADERS_built_$MODULE</code>.
      </p></dd><dt id="EXTEND-PGXS-SCRIPTS"><span class="term"><code class="varname">SCRIPTS</code></span> <a href="#EXTEND-PGXS-SCRIPTS" class="id_link">#</a></dt><dd><p>
       Fichiers de scripts (non binaires) à installer dans
       <code class="literal"><em class="replaceable"><code>prefix</code></em>/bin</code>
      </p></dd><dt id="EXTEND-PGXS-SCRIPTS-BUILT"><span class="term"><code class="varname">SCRIPTS_built</code></span> <a href="#EXTEND-PGXS-SCRIPTS-BUILT" class="id_link">#</a></dt><dd><p>
       Fichiers de script (non binaires) à installer dans
       <code class="literal"><em class="replaceable"><code>prefix</code></em>/bin</code>,
       qui nécessitent d'être construit au préalable.
      </p></dd><dt id="EXTEND-PGXS-REGRESS"><span class="term"><code class="varname">REGRESS</code></span> <a href="#EXTEND-PGXS-REGRESS" class="id_link">#</a></dt><dd><p>
       Liste de tests de regression (sans suffixe), voir plus bas
      </p></dd><dt id="EXTEND-PGXS-REGRESS-OPTS"><span class="term"><code class="varname">REGRESS_OPTS</code></span> <a href="#EXTEND-PGXS-REGRESS-OPTS" class="id_link">#</a></dt><dd><p>
       Options supplémentaires à passer à <span class="application">pg_regress</span>
      </p></dd><dt id="EXTEND-PGXS-ISOLATION"><span class="term"><code class="varname">ISOLATION</code></span> <a href="#EXTEND-PGXS-ISOLATION" class="id_link">#</a></dt><dd><p>
       Liste de cas de tests d'isolation, voir ci-dessous pour plus de détails
      </p></dd><dt id="EXTEND-PGXS-ISOLATION-OPTS"><span class="term"><code class="varname">ISOLATION_OPTS</code></span> <a href="#EXTEND-PGXS-ISOLATION-OPTS" class="id_link">#</a></dt><dd><p>
       Options supplémentaires pour réussir
       <span class="application">pg_isolation_regress</span>
      </p></dd><dt id="EXTEND-PGXS-TAP-TESTS"><span class="term"><code class="varname">TAP_TESTS</code></span> <a href="#EXTEND-PGXS-TAP-TESTS" class="id_link">#</a></dt><dd><p>
       Option définissant si les tests TAP doivent être exécutées, voir
       ci-dessous.
      </p></dd><dt id="EXTEND-PGXS-NO-INSTALL"><span class="term"><code class="varname">NO_INSTALL</code></span> <a href="#EXTEND-PGXS-NO-INSTALL" class="id_link">#</a></dt><dd><p>
       Ne pas définir de cible <code class="literal">install</code>, utile pour les
       modules de test qui n'ont pas besoin que le produit soit installé
      </p></dd><dt id="EXTEND-PGXS-NO-INSTALLCHECK"><span class="term"><code class="varname">NO_INSTALLCHECK</code></span> <a href="#EXTEND-PGXS-NO-INSTALLCHECK" class="id_link">#</a></dt><dd><p>
       Ne pas définir de cible <code class="literal">installcheck</code>, utile par
       exemple si les tests nécessitent une configuration spéciale, ou
       n'utilisent pas pg_regress
      </p></dd><dt id="EXTEND-PGXS-EXTRA-CLEAN"><span class="term"><code class="varname">EXTRA_CLEAN</code></span> <a href="#EXTEND-PGXS-EXTRA-CLEAN" class="id_link">#</a></dt><dd><p>
       Fichiers supplémentaire à supprimer par la commande <code class="literal">make clean</code>
      </p></dd><dt id="EXTEND-PGXS-PG-CPPFLAGS"><span class="term"><code class="varname">PG_CPPFLAGS</code></span> <a href="#EXTEND-PGXS-PG-CPPFLAGS" class="id_link">#</a></dt><dd><p>
       Sera ajouté au début de <code class="varname">CPPFLAGS</code>
      </p></dd><dt id="EXTEND-PGXS-PG-CFLAGS"><span class="term"><code class="varname">PG_CFLAGS</code></span> <a href="#EXTEND-PGXS-PG-CFLAGS" class="id_link">#</a></dt><dd><p>
       Sera ajouté à <code class="varname">CFLAGS</code>
      </p></dd><dt id="EXTEND-PGXS-PG-CXXFLAGS"><span class="term"><code class="varname">PG_CXXFLAGS</code></span> <a href="#EXTEND-PGXS-PG-CXXFLAGS" class="id_link">#</a></dt><dd><p>
       Sera ajouté à <code class="varname">CXXFLAGS</code>
      </p></dd><dt id="EXTEND-PGXS-PG-LDFLAGS"><span class="term"><code class="varname">PG_LDFLAGS</code></span> <a href="#EXTEND-PGXS-PG-LDFLAGS" class="id_link">#</a></dt><dd><p>
       Sera ajouté au début de <code class="varname">LDFLAGS</code>
      </p></dd><dt id="EXTEND-PGXS-PG-LIBS"><span class="term"><code class="varname">PG_LIBS</code></span> <a href="#EXTEND-PGXS-PG-LIBS" class="id_link">#</a></dt><dd><p>
       Sera ajouté à la ligne d'édition de lien de <code class="varname">PROGRAM</code>
      </p></dd><dt id="EXTEND-PGXS-SHLIB-LINK"><span class="term"><code class="varname">SHLIB_LINK</code></span> <a href="#EXTEND-PGXS-SHLIB-LINK" class="id_link">#</a></dt><dd><p>
       Sera ajouté à la ligne d'édition de lien de <code class="varname">MODULE_big</code>
      </p></dd><dt id="EXTEND-PGXS-PG-CONFIG"><span class="term"><code class="varname">PG_CONFIG</code></span> <a href="#EXTEND-PGXS-PG-CONFIG" class="id_link">#</a></dt><dd><p>
       Chemin vers le programme <span class="application">pg_config</span> de l'installation
       de <span class="productname">PostgreSQL</span> pour laquelle construire la bibliothèque ou le binaire
       (l'utilisation de <code class="literal">pg_config</code> seul permet d'utiliser le premier accessible par votre
       <code class="varname">PATH</code>)
      </p></dd></dl></div><p>
  </p><p>
   Placez ce fichier de construction comme <code class="literal">Makefile</code> dans le répertoire
   qui contient votre extension. Puis vous pouvez exécuter la commande <code class="literal">make</code>
   pour compiler, et ensuite <code class="literal">make install</code> pour déployer le module. Par défaut,
   l'extension est compilée et installée pour l'installation de <span class="productname">PostgreSQL</span>
   qui correspond au premier programme <code class="command">pg_config</code> trouvé dans votre <code class="varname">PATH</code>.
   Vous pouvez utiliser une installation différente en définissant <code class="varname">PG_CONFIG</code> pour pointer
   sur le programme <code class="command">pg_config</code> de votre choix, soit dans le fichier makefile, soit
   à partir de la ligne de commande de la commande <code class="literal">make</code>.
  </p><p>
    Vous pouvez sélectionner un préfixe de répertoire distinct pour l'installation
    des fichiers de votre extension en définissant la variable <code class="command">make</code>
    <code class="varname">prefix</code> lors de l'exécution de <code class="literal">make install</code>
    comme suit :
</p><pre class="programlisting">
make install prefix=/usr/local/postgresql
</pre><p>
    Cela installera les fichiers de contrôle d'extension et SQL dans
    <code class="filename">/usr/local/postgresql/share</code> et les modules partagés dans
    <code class="filename">/usr/local/postgresql/lib</code>. Si le préfixe n'inclut pas
    les chaînes <code class="literal">postgres</code> ou
    <code class="literal">pgsql</code>, par exemple :
</p><pre class="programlisting">
make install prefix=/usr/local/extras
</pre><p>
    Ensuite, <code class="literal">postgresql</code> sera ajouté aux noms de répertoire,
    installant les fichiers de contrôle et SQL dans
    <code class="filename">/usr/local/extras/share/postgresql/extension</code> et les
    modules partagés dans <code class="filename">/usr/local/extras/lib/postgresql</code>.
    Dans tous les cas, vous devrez définir
    <a class="xref" href="runtime-config-client.html#GUC-EXTENSION-CONTROL-PATH">extension_control_path</a> et
    <a class="xref" href="runtime-config-client.html#GUC-DYNAMIC-LIBRARY-PATH">dynamic_library_path</a> pour permettre au
    serveur <span class="productname">PostgreSQL</span> de trouver les fichiers :
</p><pre class="programlisting">
extension_control_path = '/usr/local/extras/share/postgresql:$system'
dynamic_library_path = '/usr/local/extras/lib/postgresql:$libdir'
</pre><p>
   </p><p>
   Vous pouvez aussi exécuter <code class="literal">make</code> dans un répertoire en
   dehors de l'arborescence des sources de votre extension, notamment si
   vous voulez séparer le répertoire de construction. Cette procédure est
   aussi appelée une construction
   <a id="id-1.8.3.21.8.2" class="indexterm"></a><em class="firstterm">VPATH</em>.
   Voici comment :
   </p><pre class="programlisting">
mkdir build_dir
cd build_dir
make -f /path/to/extension/source/tree/Makefile
make -f /path/to/extension/source/tree/Makefile install
   </pre><p>
  </p><p>
   Autrement, vous pouvez configurer un répertoire pour une construction VPATH
   d'une façon similaire à ce qui est fait pour le code du moteur. Une façon
   de le faire revient à utiliser le script
   <code class="filename">config/prep_buildtree</code>. Une fois que cela est fait, vous
   pouvez lancer la construction en configurant la variable
   <code class="varname">VPATH</code> de <code class="literal">make</code> ainsi 
   </p><pre class="programlisting">
make VPATH=/path/to/extension/source/tree
make VPATH=/path/to/extension/source/tree install
   </pre><p>
   Cette procédure peut fonctionner avec une grande variété de disposition de
   répertoires.
  </p><p>
   Les scripts listés dans la variable <code class="varname">REGRESS</code> sont utilisés pour
   des tests de regression de votre module, qui peut être invoqué par <code class="literal">make
    installcheck</code> après avoir effectué <code class="literal">make install</code>. Pour que
   cela fonctionne, vous devez lancer le serveur <span class="productname">PostgreSQL</span> préalablement.
   Les fichiers de script listés dans la variable <code class="varname">REGRESS</code> doivent
   apparaître dans le sous-répertoire appelé <code class="literal">sql/</code> du répertoire
   de votre extension. Ces fichiers doivent avoir l'extension <code class="literal">.sql</code>,
   qui ne doit pas être inclus dans la liste <code class="varname">REGRESS</code> du makefile.
   Pour chaque test, il doit aussi y avoir un fichier qui contient les résultats attendus
   dans un sous-répertoire nommé <code class="literal">expected</code>, avec le même nom mais l'extension
   <code class="literal">.out</code>. La commande <code class="literal">make installcheck</code> exécute chaque
   script de test avec <span class="application">psql</span>, et compare la sortie résultante
   au fichier de résultat correspondant. Toute différence sera écrite dans le fichier
   <code class="literal">regression.diffs</code> au format <code class="command">diff -c</code>. Notez que
   l'exécution d'un test qui ne dispose pas des fichiers nécessaires sera rapportée comme
   une erreur dans le test, donc assurez-vous que tous les fichiers nécessaires soient présents.
  </p><p>
   Les scripts listés dans la variable <code class="varname">ISOLATION</code> sont
   utilisés pour des tests sur le comportement en cas de stress dû à des
   sessions concurrentes avec votre module, tests qui peuvent être invoqués
   par <code class="literal">make installcheck</code> après avoir exécuté <code class="literal">make
    install</code>. Pour que ceci fonctionne, vous devez avoir un serveur
   <span class="productname">PostgreSQL</span> fonctionnel. Les fichiers scripts
   listés dans <code class="varname">ISOLATION</code> doivent apparaître dans un
   sous-répertoire nommé <code class="literal">specs/</code> du répertoire de votre
   extension. Ces fichiers doivent avoir une extension
   <code class="literal">.spec</code>, qui ne doit pas être incluse dans la liste
   <code class="varname">ISOLATION</code> du makefile. Pour chaque test, il doit aussi
   y avoir un fichier contenant la sortie attendue dans un sous-répertoire
   nommé <code class="literal">expected/</code>, avec le même nom et une extension
   <code class="literal">.out</code>. <code class="literal">make installcheck</code> exécute
   chaque script de test et compare la sortie résultante au fichier
   correspondant attendu. Toute différence sera écrite dans le fichier
   <code class="literal">output_iso/regression.diffs</code> au format <code class="command">diff
    -c</code>. Notez qu'essayer d'exécuter un test dont le fichier attendu
   manque sera rapporté comme un problème, donc assurez-vous que vous avez
   tous les fichiers attendus.
  </p><p>
   <code class="literal">TAP_TESTS</code> active l'utilisation des tests TAP. Les données
   de chaque exécution sont présentes dans un sous-répertoire nommé
   <code class="literal">tmp_check/</code>. Voir aussi <a class="xref" href="regress-tap.html" title="31.4. Tests TAP">Section 31.4</a>
   pour plus de détails.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Le moyen le plus simple de créer les fichiers nécessaires est de créer des fichiers vides,
    puis d'effectuer un jeu d'essai (qui bien sûr retournera des anomalies). Étudiez les
    résultats trouvés dans le répertoire <code class="literal">results</code> (for tests in <code class="literal">REGRESS</code>), or
    <code class="literal">output_iso/results/</code> directory (for tests in
    <code class="literal">ISOLATION</code>),  et copiez-les dans le répertoire
    <code class="literal">expected/</code> s'ils correspondent à ce que vous attendiez du test correspondant.
   </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="extend-extensions.html" title="36.17. Empaqueter des objets dans une extension"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 36.17. Empaqueter des objets dans une extension</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="extend.html" title="Chapitre 36. Étendre SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/extend-pgxs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="triggers.html" title="Chapitre 37. Triggers (triggers)">Chapitre 37. Triggers (triggers) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/extend-pgxs.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/extend.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
