<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>J.3. Construire la documentation avec Make</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="docguide-toolsets.html" title="J.2. Ensemble d'outils" /><link rel="next" href="docguide-build-meson.html" title="J.4. Construire la documentation avec Meson" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="docguide.html">Documentation</a></span> » <span class="breadcrumb-node">Construire la documentation avec Make</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="docguide-toolsets.html" title="J.2. Ensemble d'outils">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="docguide.html" title="Annexe J. Documentation">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="docguide-build-meson.html" title="J.4. Construire la documentation avec Meson">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">J.2. Ensemble d'outils </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> J.4. Construire la documentation avec Meson</td></tr></table></div><div class="sect1" id="DOCGUIDE-BUILD"><div class="titlepage"><div><div><h2 class="title" style="clear: both">J.3. Construire la documentation avec Make <a href="#DOCGUIDE-BUILD" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-HTML">J.3.1. HTML</a></span></dt><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-MANPAGES">J.3.2. Pages man (de manuel)</a></span></dt><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-PDF">J.3.3. PDF</a></span></dt><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-PLAIN-TEXT">J.3.4. Fichiers texte</a></span></dt><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-SYNTAX-CHECK">J.3.5. Vérification syntaxique</a></span></dt></dl></div><p>
   Lorsque tout est en place, se placer dans le répertoire
   <code class="filename">doc/src/sgml</code> et lancer une des commandes décrites dans
   les sections suivantes afin de produire la documentation. (Il est impératif
   d'utiliser la version GNU de make.)
  </p><div class="sect2" id="DOCGUIDE-BUILD-HTML"><div class="titlepage"><div><div><h3 class="title">J.3.1. HTML <a href="#DOCGUIDE-BUILD-HTML" class="id_link">#</a></h3></div></div></div><p>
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
   </p></div><div class="sect2" id="DOCGUIDE-BUILD-MANPAGES"><div class="titlepage"><div><div><h3 class="title">J.3.2. Pages man (de manuel) <a href="#DOCGUIDE-BUILD-MANPAGES" class="id_link">#</a></h3></div></div></div><p>
    Nous utilisons les feuilles de style XSL DocBook pour convertir les pages
    de références <span class="productname">DocBook</span> dans un format *roff
    compatible avec les pages man. Pour créer les pages man, utiliser les
    commandes :
    </p><pre class="screen">
<code class="prompt">doc/src/sgml$ </code><strong class="userinput"><code>make man</code></strong>
    </pre><p>
   </p></div><div class="sect2" id="DOCGUIDE-BUILD-PDF"><div class="titlepage"><div><div><h3 class="title">J.3.3. PDF <a href="#DOCGUIDE-BUILD-PDF" class="id_link">#</a></h3></div></div></div><p>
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
      </p></div><div class="sect2" id="DOCGUIDE-BUILD-PLAIN-TEXT"><div class="titlepage"><div><div><h3 class="title">J.3.4. Fichiers texte <a href="#DOCGUIDE-BUILD-PLAIN-TEXT" class="id_link">#</a></h3></div></div></div><p>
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
      </p></div><div class="sect2" id="DOCGUIDE-BUILD-SYNTAX-CHECK"><div class="titlepage"><div><div><h3 class="title">J.3.5. Vérification syntaxique <a href="#DOCGUIDE-BUILD-SYNTAX-CHECK" class="id_link">#</a></h3></div></div></div><p>
       Fabriquer la documentation peut prendre beaucoup de temps. Il existe
       cependant une méthode, qui ne prend que quelques secondes, permettant juste
       de vérifier que la syntaxe est correcte dans les fichiers de
       documentation :
       </p><pre class="screen"><code class="prompt">doc/src/sgml$ </code><strong class="userinput"><code>make check</code></strong>
       </pre><p>
      </p></div></div></div></body></html>