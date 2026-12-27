---
title: "J.2. Ensemble d'outils"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="docguide.html">Documentation</a></span> » <span class="breadcrumb-node">Ensemble d'outils</span><div class="supported-versions">Supported Versions: <a href="../18/docguide-toolsets.html">18</a> / <a href="../17/docguide-toolsets.html">17</a> / <strong>16</strong> / <a href="../15/docguide-toolsets.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="docguide-docbook.html" title="J.1. DocBook">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="docguide.html" title="Annexe J. Documentation">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="docguide-build.html" title="J.3. Construire la documentation avec Make">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">J.1. DocBook </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> J.3. Construire la documentation avec Make</td></tr></table></div></div>

## J\.2\. Ensemble d'outils { id="DOCGUIDE-TOOLSETS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="docguide-toolsets.html#DOCGUIDE-TOOLSETS-INST-FEDORA-ET-AL">J.2.1. Installation sur Fedora, RHEL et dérivés</a></span></dt><dt><span class="sect2"><a href="docguide-toolsets.html#DOCGUIDE-TOOLSETS-INST-FREEBSD">J.2.2. Installation sur FreeBSD</a></span></dt><dt><span class="sect2"><a href="docguide-toolsets.html#DOCGUIDE-TOOLSETS-INST-DEBIAN">J.2.3. Paquetages Debian</a></span></dt><dt><span class="sect2"><a href="docguide-toolsets.html#DOCGUIDE-TOOLSETS-INST-MACOS">J.2.4. macOS</a></span></dt><dt><span class="sect2"><a href="docguide-toolsets.html#DOCGUIDE-TOOLSETS-CONFIGURE">J.2.5. Détection par <code class="command">configure</code></a></span></dt></dl></div><p>
   Les outils qui suivent sont utilisés pour produire la documentation.
   Certains sont optionnels (comme mentionné).

   </p><div class="variablelist"><dl class="variablelist"><dt id="DOCGUIDE-TOOLSETS-DOCBOOK-DTD"><span class="term"><a class="ulink" href="https://www.oasis-open.org/docbook/" target="_top">DTD DocBook</a></span> <a href="#DOCGUIDE-TOOLSETS-DOCBOOK-DTD" class="id_link">#</a></dt><dd><p>
       Il s'agit de la définition de DocBook elle-même. C'est actuellement la
       version 4.5 qui est utilisée. Vous avez besoin de la variante
       <acronym class="acronym">XML</acronym> de la DTD DocBook, et non pas <acronym class="acronym">SGML</acronym>, de
       même version. Ils seront généralement dans des paquets séparés.
      </p></dd><dt id="DOCGUIDE-TOOLSETS-DOCBOOK-XSL"><span class="term"><a class="ulink" href="https://github.com/docbook/wiki/wiki/DocBookXslStylesheets" target="_top">DocBook XSL Stylesheets</a></span> <a href="#DOCGUIDE-TOOLSETS-DOCBOOK-XSL" class="id_link">#</a></dt><dd><p>
       Ils contiennent les instructions de traitement pour convertir les
       sources DocBook vers d'autres formats, comme par exemple le
       <acronym class="acronym">HTML</acronym>.
      </p><p>
       La version minimale requise est actuellement la 1.77.0, mais il est
       recommandé d'utiliser la dernière version disponible pour de meilleurs
       résultats.
      </p></dd><dt id="DOCGUIDE-TOOLSETS-LIBXML2"><span class="term"><a class="ulink" href="http://xmlsoft.org/" target="_top">Libxml2</a> for <code class="command">xmllint</code></span> <a href="#DOCGUIDE-TOOLSETS-LIBXML2" class="id_link">#</a></dt><dd><p>
       Cette bibliothèque et l'outil <code class="command">xmllint</code> qu'il contient
       sont utilisés pour traiter du XML. Beaucoup de développeurs ont déjà
       <span class="application">Libxml2</span> installé car il est aussi utilisé
       lors de la compilation de PostgreSQL. Néanmoins, notez que
       <code class="command">xmllint</code> doit être installé à partir d'un sous-paquet
       séparé.
      </p></dd><dt id="DOCGUIDE-TOOLSETS-LIBXSLT"><span class="term"><a class="ulink" href="http://xmlsoft.org/XSLT/" target="_top">Libxslt</a> pour <code class="command">xsltproc</code></span> <a href="#DOCGUIDE-TOOLSETS-LIBXSLT" class="id_link">#</a></dt><dd><p>
       <code class="command">xsltproc</code> est un processeur XSLT, c'est-à-dire, un
       programme pour convertir le XML vers d'autres formats en utilisant des
       fichiers de style XSLT.
      </p></dd><dt id="DOCGUIDE-TOOLSETS-FOP"><span class="term"><a class="ulink" href="https://xmlgraphics.apache.org/fop/" target="_top">FOP</a></span> <a href="#DOCGUIDE-TOOLSETS-FOP" class="id_link">#</a></dt><dd><p>
       Il s'agit d'un programme pour convertir, entre autres choses, du XML
       vers du PDF. Il est uniquement nécessaire si vous voulez construire la
       documentation au format PDF.
      </p></dd></dl></div><p>
  </p><p>
   Différentes méthodes d'installation sont détaillées ci-après pour
   les divers outils nécessaires au
   traitement de la documentation. Il peut exister d'autres types de
   distributions empaquetées de ces outils. Tout
   changement du statut d'un paquetage peut être rapporté auprès de
   la liste de discussion de la
   documentation, afin d'inclure ces informations ici-même.
  </p></div>

### J\.2\.1\. Installation sur Fedora, RHEL et dérivés { id="DOCGUIDE-TOOLSETS-INST-FEDORA-ET-AL" }

<div class="pgContent"><p>
    Pour installer les packages requis, lancez :
    </p><pre class="programlisting">
yum install docbook-dtds docbook-style-xsl libxslt fop
    </pre><p>
   </p></div>

### J\.2\.2\. Installation sur FreeBSD { id="DOCGUIDE-TOOLSETS-INST-FREEBSD" }

<div class="pgContent"><p>
    Pour installer les paquets requis avec <code class="command">pkg</code>, utiliser :
    </p><pre class="programlisting">
pkg install docbook-xml docbook-xsl libxslt fop
    </pre><p>
   </p><p>
    Quand vous compilez la documentation depuis le répertoire
    <code class="filename">doc</code> vous aurez besoin d'utiliser
    <code class="command">gmake</code>, car le makefile fourni n'est pas correct pour le
    <code class="command">make</code> de FreeBSD.
   </p></div>

### J\.2\.3\. Paquetages Debian { id="DOCGUIDE-TOOLSETS-INST-DEBIAN" }

<div class="pgContent"><p>
    Un ensemble complet de paquetages d'outils de documentation est
    disponible pour <span class="productname">Debian GNU/Linux</span>.
    Pour l'installer, il suffit de taper :
    </p><pre class="programlisting">apt-get install docbook-xml docbook-xsl libxml2-utils xsltproc fop
    </pre><p>
   </p></div>

### J\.2\.4\. macOS { id="DOCGUIDE-TOOLSETS-INST-MACOS" }

<div class="pgContent"><p>
    Si vous utilisez MacPorts, les commandes suivantes vous aideront à la
    configuration du système :
</p><pre class="programlisting">
sudo port install docbook-xml docbook-xsl-nons libxslt fop
</pre><p>
    Si vous utilisez Homebrew, utilisez plutôt ceci :
</p><pre class="programlisting">
brew install docbook docbook-xsl libxslt fop
</pre><p>
   </p><p>
    Le programme fourni par Homebrew requiert la configuration de la variable
    d'environnement suivante :
</p><pre class="programlisting">
export XML_CATALOG_FILES=/usr/local/etc/xml/catalog
</pre><p>
    Sur les machines Apple Silicon, utilisez ceci :
</p><pre class="programlisting">
export XML_CATALOG_FILES=/opt/homebrew/etc/xml/catalog
</pre><p>
    Sans cela, <code class="command">xsltproc</code> renverra ce genre d'erreurs :
</p><pre class="programlisting">
I/O error : Attempt to load network entity http://www.oasis-open.org/docbook/xml/4.5/docbookx.dtd
postgres.sgml:21: warning: failed to load external entity "http://www.oasis-open.org/docbook/xml/4.5/docbookx.dtd"
...
    </pre><p>
   </p><p>
    Alors qu'il est possible d'utiliser les versions fournies par Apple de
    <code class="command">xmllint</code> et <code class="command">xsltproc</code> à la place de
    celles fournies par MacPorts ou Homebrew, vous aurez toujours besoin
    d'installer les DTD et feuilles de style DocBook, et de configurer un
    fichier catalogue qui pointe vers eux.
   </p></div>

### J\.2\.5\. Détection par <code class="command">configure</code> { id="DOCGUIDE-TOOLSETS-CONFIGURE" }

<div class="pgContent"><p>
    Avant de pouvoir construire la documentation, le script
    <code class="filename">configure</code> doit être lancé, comme cela se fait pour la
    construction des programmes <span class="productname">PostgreSQL</span>
    eux-mêmes. La fin de l'affichage de l'exécution de ce script doit
    ressembler à :
    </p><pre class="screen"><code class="computeroutput">checking for xmllint... xmllint
checking for xsltproc... xsltproc
checking for fop... fop
checking for dbtoepub... dbtoepub</code></pre><p>
    Si <code class="filename">xmllint</code> ou <code class="filename">xsltproc</code> est
    introuvable, vous ne pourrez pas construire la documentation.
    <code class="filename">fop</code> est seulement nécessaire pour construire la
    documentation en PDF. <code class="filename">dbtoepub</code> est seulement
    nécessaire pour construire la documentation en EPUB.
   </p><p>
   Si nécessaire, vous pouvez indiquer à <code class="filename">configure</code> où
   trouver ces programmes, par exemple
</p><pre class="screen">
./configure ... XMLLINT=/opt/local/bin/xmllint ...
</pre><p>
  </p><p>
   Si vous préférez construire <span class="productname">PostgreSQL</span> en
   utilisant Meson, exécutez à la place <code class="command">meson setup</code> comme
   décrit dans
   <a class="xref" href="install-meson.html" title="17.4. Compilation et installation avec Meson">Section 17.4</a>, et ensuite allez voir
   <a class="xref" href="docguide-build-meson.html" title="J.4. Construire la documentation avec Meson">Section J.4</a>.
  </p></div>
