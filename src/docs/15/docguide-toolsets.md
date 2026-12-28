---
title: "J.2. Ensemble d'outils"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="docguide.html">Documentation</a></span> » <span class="breadcrumb-node">Ensemble d'outils</span><div class="supported-versions">Supported Versions: <a href="../18/docguide-toolsets.html">18</a> / <a href="../17/docguide-toolsets.html">17</a> / <a href="../16/docguide-toolsets.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="docguide-docbook.html" title="J.1. DocBook"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> J.1. DocBook</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="docguide.html" title="Annexe J. Documentation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/docguide-toolsets.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="docguide-build.html" title="J.3. Construire la documentation">J.3. Construire la documentation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="docguide-docbook.html" title="J.1. DocBook"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> J.1. DocBook</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="docguide.html" title="Annexe J. Documentation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/docguide-toolsets.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="docguide-build.html" title="J.3. Construire la documentation">J.3. Construire la documentation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/docguide-toolsets.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/docguide.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
