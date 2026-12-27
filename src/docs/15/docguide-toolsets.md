---
title: "J.2. Ensemble d'outils"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="docguide.html">Documentation</a></span> » <span class="breadcrumb-node">Ensemble d'outils</span><div class="supported-versions">Supported Versions: <a href="../18/docguide-toolsets.html">18</a> / <a href="../17/docguide-toolsets.html">17</a> / <a href="../16/docguide-toolsets.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="docguide-docbook.html" title="J.1. DocBook">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="docguide.html" title="Annexe J. Documentation">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="docguide-build.html" title="J.3. Construire la documentation">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">J.1. DocBook </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> J.3. Construire la documentation</td></tr></table></div></div>

## J\.2\. Ensemble d'outils { id="DOCGUIDE-TOOLSETS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="docguide-toolsets.html#id-1.11.11.5.4">J.2.1. Installation sur Fedora, RHEL et dérivés</a></span></dt><dt><span class="sect2"><a href="docguide-toolsets.html#id-1.11.11.5.5">J.2.2. Installation sur FreeBSD</a></span></dt><dt><span class="sect2"><a href="docguide-toolsets.html#id-1.11.11.5.6">J.2.3. Paquetages Debian</a></span></dt><dt><span class="sect2"><a href="docguide-toolsets.html#id-1.11.11.5.7">J.2.4. macOS</a></span></dt><dt><span class="sect2"><a href="docguide-toolsets.html#id-1.11.11.5.8">J.2.5. Installation manuelle à partir des sources</a></span></dt><dt><span class="sect2"><a href="docguide-toolsets.html#DOCGUIDE-TOOLSETS-CONFIGURE">J.2.6. Détection par <code class="command">configure</code></a></span></dt></dl></div><p>
   Les outils qui suivent sont utilisés pour produire la documentation.
   Certains sont optionnels (comme mentionné).

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><a class="ulink" href="https://www.oasis-open.org/docbook/" target="_top">DTD DocBook</a></span></dt><dd><p>
       Il s'agit de la définition de DocBook elle-même. C'est actuellement la
       version 4.5 qui est utilisée. Vous avez besoin de la variante
       <acronym class="acronym">XML</acronym> de la DTD DocBook, et non pas <acronym class="acronym">SGML</acronym>, de
       même version. Ils seront généralement dans des paquets séparés.
      </p></dd><dt><span class="term"><a class="ulink" href="https://github.com/docbook/wiki/wiki/DocBookXslStylesheets" target="_top">DocBook XSL Stylesheets</a></span></dt><dd><p>
       Ils contiennent les instructions de traitement pour convertir les
       sources DocBook vers d'autres formats, comme par exemple le
       <acronym class="acronym">HTML</acronym>.
      </p><p>
       La version minimale requise est actuellement la 1.77.0, mais il est
       recommandé d'utiliser la dernière version disponible pour de meilleurs
       résultats.
      </p></dd><dt><span class="term"><a class="ulink" href="http://xmlsoft.org/" target="_top">Libxml2</a> for <code class="command">xmllint</code></span></dt><dd><p>
       Cette bibliothèque et l'outil <code class="command">xmllint</code> qu'il contient
       sont utilisés pour traiter du XML. Beaucoup de développeurs ont déjà
       <span class="application">Libxml2</span> installé car il est aussi utilisé
       lors de la compilation de PostgreSQL. Néanmoins, notez que
       <code class="command">xmllint</code> doit être installé à partir d'un sous-paquet
       séparé.
      </p></dd><dt><span class="term"><a class="ulink" href="http://xmlsoft.org/XSLT/" target="_top">Libxslt</a> pour <code class="command">xsltproc</code></span></dt><dd><p>
       <code class="command">xsltproc</code> est un processeur XSLT, c'est-à-dire, un
       programme pour convertir le XML vers d'autres formats en utilisant des
       fichiers de style XSLT.
      </p></dd><dt><span class="term"><a class="ulink" href="https://xmlgraphics.apache.org/fop/" target="_top">FOP</a></span></dt><dd><p>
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

### J\.2\.1\. Installation sur Fedora, RHEL et dérivés { id="id-1.11.11.5.4" }

<div class="pgContent"><p>
    Pour installer les packages requis, lancez :
    </p><pre class="programlisting">
yum install docbook-dtds docbook-style-xsl libxslt fop
    </pre><p>
   </p></div>

### J\.2\.2\. Installation sur FreeBSD { id="id-1.11.11.5.5" }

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

### J\.2\.3\. Paquetages Debian { id="id-1.11.11.5.6" }

<div class="pgContent"><p>
    Un ensemble complet de paquetages d'outils de documentation est
    disponible pour <span class="productname">Debian GNU/Linux</span>.
    Pour l'installer, il suffit de taper :
    </p><pre class="programlisting">apt-get install docbook-xml docbook-xsl libxml2-utils xsltproc fop
    </pre><p>
   </p></div>

### J\.2\.4\. macOS { id="id-1.11.11.5.7" }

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

### J\.2\.5\. Installation manuelle à partir des sources { id="id-1.11.11.5.8" }

<div class="pgContent"><p>
    L'installation manuelle des outils DocBook est quelque peu
    complexe. Il est donc préférable d'utiliser des
    paquetages pré-compilés. Seule une procédure de mise en
    œuvre standard, qui utilise des répertoires d'installation
    standard et sans fonctionnalités particulières, est ici décrite. Pour
    les détails, on peut étudier la
    documentation respective de chaque paquetage et lire les
    documents d'introduction à <acronym class="acronym">SGML</acronym>.
   </p></div>

#### J\.2\.5\.1\. Installer OpenSP { id="id-1.11.11.5.8.3" }

<div class="pgContent"><p>
     L'installation d'OpenSP fournit un processus de compilation
     <code class="literal">./configure; make; make install</code> de style GNU.  Les
     détails peuvent être trouvés dans la distribution source d'OpenSP. En un
     mot :
     </p><pre class="synopsis">
./configure --enable-default-catalog=/usr/local/etc/sgml/catalog
make
make install
     </pre><p>

     Veillez à vous rappeler de l'endroit où vous stockez le <span class="quote">« <span class="quote">catalogue
      par défaut</span> »</span>; vous en aurez besoin ci-dessous.  Vous pouvez
     également le laisser de côté, mais vous aurez alors besoin de positionner
     la variable d'environnement <code class="envar">SGML_CATALOG_FILES</code> pour qu'elle
     point vers le fichier à chaque fois que vous utilisez l'un des programme
     d'OpenSP.  (Cette méthode est également envisageable si OpenSP est déjà
     installé et que vous voulez installer le reste de la suite d'outil
     localement.)
    </p></div>

#### J\.2\.5\.2\. Installation du kit <acronym class="acronym">DTD</acronym> de <span class="productname">DocBook</span> { id="id-1.11.11.5.8.4" }

<div class="pgContent"><div class="procedure"><ol class="procedure" type="1"><li class="step"><p>
       Récupérer la distribution <a class="ulink" href="http://www.docbook.org/sgml/4.5/docbook-4.2.zip" target="_top">DocBook
        V4.2</a>.
      </p></li><li class="step"><p>
       Créer le répertoire
       <code class="filename">/usr/local/share/sgml/docbook-4.2</code> et
       s'y placer. (L'emplacement exact importe peu mais
       celui-ci a le bénéfice d'être cohérent avec le schéma
       d'installation proposé ici.)
       </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>mkdir /usr/local/share/sgml/docbook-4.2</code></strong>
<code class="prompt">$ </code><strong class="userinput"><code>cd /usr/local/share/sgml/docbook-4.2</code></strong></pre><p>
      </p></li><li class="step"><p>
       Décompresser l'archive.
</p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>unzip -a ...../docbook-4.2.zip</code></strong></pre><p>
       (L'archive décompresse ses fichier dans le répertoire courant.)
      </p></li><li class="step"><p>
       Éditer le fichier
       <code class="filename">/usr/local/share/sgml/catalog</code> (ou celui précisé
       à jade lors de l'installation) et y placer une
       ligne similaire à celle-ci :
</p><pre class="programlisting">CATALOG "docbook-4.2/docbook.cat"
       </pre><p>
      </p></li><li class="step"><p>
       Télécharger l'archive contenant les <a class="ulink" href="http://www.oasis-open.org/cover/ISOEnts.zip" target="_top">entités de
        caractères ISO 8879</a>, la décompresser et placer les
       fichiers dans le même répertoire que celui des fichiers de
       DocBook.
       </p><pre class="screen"><code class="prompt">$ </code><strong class="userinput"><code>cd /usr/local/share/sgml/docbook-4.2</code></strong>
<code class="prompt">$ </code><strong class="userinput"><code>unzip ...../ISOEnts.zip</code></strong></pre><p>
      </p></li><li class="step"><p>
      Lancer la commande suivante dans le répertoire contenant les
      fichiers DocBook et ISO :
</p><pre class="programlisting">perl -pi -e 's/iso-(.*).gml/ISO\1/g' docbook.cat
       </pre><p>
       (Cette opération permet de corriger les mélanges entre le
       fichier de catalogue de DocBook et les noms réels des
       fichiers contenant les entités de caractères ISO.)
      </p></li></ol></div></div>

### J\.2\.6\. Détection par <code class="command">configure</code> { id="DOCGUIDE-TOOLSETS-CONFIGURE" }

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
  </p></div>
