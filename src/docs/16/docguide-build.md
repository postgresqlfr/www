---
title: "J.3. Construire la documentation avec Make"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="docguide.html">Documentation</a></span> » <span class="breadcrumb-node">Construire la documentation avec Make</span><div class="supported-versions">Supported Versions: <a href="../18/docguide-build.html">18</a> / <a href="../17/docguide-build.html">17</a> / <strong>16</strong> / <a href="../15/docguide-build.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="docguide-toolsets.html" title="J.2. Ensemble d&#x27;outils"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> J.2. Ensemble d&#x27;outils</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="docguide.html" title="Annexe J. Documentation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/docguide-build.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="docguide-build-meson.html" title="J.4. Construire la documentation avec Meson">J.4. Construire la documentation avec Meson <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## J\.3\. Construire la documentation avec Make { id="DOCGUIDE-BUILD" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-HTML">J.3.1. HTML</a></span></dt><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-MANPAGES">J.3.2. Pages man (de manuel)</a></span></dt><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-PDF">J.3.3. PDF</a></span></dt><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-PLAIN-TEXT">J.3.4. Fichiers texte</a></span></dt><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-SYNTAX-CHECK">J.3.5. Vérification syntaxique</a></span></dt></dl></div><p>
   Lorsque tout est en place, se placer dans le répertoire
   <code class="filename">doc/src/sgml</code> et lancer une des commandes décrites dans
   les sections suivantes afin de produire la documentation. (Il est impératif
   d'utiliser la version GNU de make.)
  </p></div>

### J\.3\.1\. HTML { id="DOCGUIDE-BUILD-HTML" }

<div class="pgContent"><p>
    Pour engendrer la version <acronym class="acronym">HTML</acronym> de la
    documentation, effectuer :
</p><pre class="screen"><code class="prompt">doc/src/sgml$ </code><strong class="userinput"><code>make html</code></strong></pre><p>
    Il s'agit également de la cible par défaut. La sortie apparaît dans le
    sous-répertoire <code class="filename">html</code>.
   </p><p>
    Pour générer la documentation HTML avec la feuille de style utilisée sur
    <a class="ulink" href="https://www.postgresql.org/docs/current/" target="_top">postgresql.org</a> à
    la place de la feuille de style par défaut, utilisez :
</p><pre class="screen">
<code class="prompt">doc/src/sgml$ </code><strong class="userinput"><code>make STYLE=website html</code></strong>
    </pre><p>
   </p><p>
    Si l'option <code class="literal">STYLE=website</code> est utilisé, les fichiers
    HTML générés incluent des références aux feuilles de style intégrées sur
    <a class="ulink" href="https://www.postgresql.org/docs/current/" target="_top">postgresql.org</a>
    et nécessite l'accès réseau pour les visualiser.
   </p></div>

### J\.3\.2\. Pages man (de manuel) { id="DOCGUIDE-BUILD-MANPAGES" }

<div class="pgContent"><p>
    Nous utilisons les feuilles de style XSL DocBook pour convertir les pages
    de références <span class="productname">DocBook</span> dans un format *roff
    compatible avec les pages man. Pour créer les pages man, utiliser les
    commandes :
    </p><pre class="screen">
<code class="prompt">doc/src/sgml$ </code><strong class="userinput"><code>make man</code></strong>
    </pre><p>
   </p></div>

### J\.3\.3\. PDF { id="DOCGUIDE-BUILD-PDF" }

<div class="pgContent"><p>
    Pour produire un rendu PDF de la documentation en utilisant
    <span class="productname">FOP</span>, vous pouvez utiliser l'une des commandes
    suivantes, en fonction du format de papier préféré :
    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Pour un format A4 :
       </p><pre class="screen"><code class="prompt">doc/src/sgml$ </code><strong class="userinput"><code>make postgres-A4.pdf</code></strong></pre><p>
      </p></li><li class="listitem"><p>
       Pour un format U.S. letter :
</p><pre class="screen"><code class="prompt">doc/src/sgml$ </code><strong class="userinput"><code>make postgres-US.pdf</code></strong></pre><p>
      </p></li></ul></div><p>
   </p><p>
    Puisque la documentation de PostgreSQL est assez grosse,
    <span class="productname">FOP</span> nécessitera une quantité de mémoire
    significative.  À cause de ça, sur certains systèmes, la compilation
    échouera avec un message d'erreur lié à la mémoire.  Cela peut généralement
    être corrigé en configurant les réglages de mémoire Java dans le fichier de
    configuration <code class="filename">~/.foprc</code>, par exemple :
 </p><pre class="programlisting">
# FOP binary distribution
FOP_OPTS='-Xmx1500m'
# Debian
JAVA_ARGS='-Xmx1500m'
# Red Hat
ADDITIONAL_FLAGS='-Xmx1500m'
       </pre><p>
    Il y a une quantité minimale de mémoire qui est nécessaire, et utiliser
    plus de mémoire à l'air de rendre les choses plus rapides jusqu'à un
    certain point.  Sur les systèmes disposant de très peu de mémoire (moins
    d'1 Go), la compilation sera soit très lente du faire de l'utilisation du
    SWAP ou ne fonctionnera pas du tout.
   </p><p>
    Dans sa configuration par défaut, <span class="productname">FOP</span>
    émettra un message <code class="literal">INFO</code> pour chaque page. Le niveau
    de trace peut être changé via le fichier
    <code class="filename">~/.foprc</code> :
</p><pre class="programlisting">
LOGCHOICE=-Dorg.apache.commons.logging.Log=​org.apache.commons.logging.impl.SimpleLog
LOGLEVEL=-Dorg.apache.commons.logging.simplelog.defaultlog=WARN
</pre><p>
   </p><p>
       D'autres processeurs XSL-FO peuvent également être utilisés
       manuellement, mais le processus de compilation automatique ne supporte
       que FOP.
      </p></div>

### J\.3\.4\. Fichiers texte { id="DOCGUIDE-BUILD-PLAIN-TEXT" }

<div class="pgContent"><p>
       Les instructions d'installation sont aussi distribuées sous la forme d'un
       fichier texte, au cas où cela se révélerait nécessaire (par exemple si
       des outils plus avancés n'étaient pas disponibles). Le fichier
       <code class="filename">INSTALL</code> correspond au <a class="xref" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Chapitre 17</a>,
       avec quelques changements mineurs pour tenir compte de contextes différents.
       Pour recréer le fichier, se placer dans le répertoire
       <code class="filename">doc/src/sgml</code> et entrer la commande
       <strong class="userinput"><code>make INSTALL</code></strong>. Pour construire la sortie texte, il faut
       disposer de <span class="productname">Pandoc</span> version 1.13, ou une version
       ultérieure, en tant qu'outil de construction supplémentaire.
      </p><p>
       Dans le passé, les notes de versions et les instructions pour les tests de
       régression étaient aussi distribuées sous la forme de fichiers textes mais
       ce n'est plus le cas.
      </p></div>

### J\.3\.5\. Vérification syntaxique { id="DOCGUIDE-BUILD-SYNTAX-CHECK" }

<div class="pgContent"><p>
       Fabriquer la documentation peut prendre beaucoup de temps. Il existe
       cependant une méthode, qui ne prend que quelques secondes, permettant juste
       de vérifier que la syntaxe est correcte dans les fichiers de
       documentation :
       </p><pre class="screen"><code class="prompt">doc/src/sgml$ </code><strong class="userinput"><code>make check</code></strong>
       </pre><p>
      </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="docguide-toolsets.html" title="J.2. Ensemble d&#x27;outils"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> J.2. Ensemble d&#x27;outils</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="docguide.html" title="Annexe J. Documentation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/docguide-build.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="docguide-build-meson.html" title="J.4. Construire la documentation avec Meson">J.4. Construire la documentation avec Meson <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/docguide-build.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/docguide.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
