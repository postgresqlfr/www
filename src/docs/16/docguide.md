---
title: "Annexe J. Documentation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-node">Documentation</span><div class="supported-versions">Supported Versions: <a href="../18/docguide.html">18</a> / <a href="../17/docguide.html">17</a> / <strong>16</strong> / <a href="../15/docguide.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="git.html" title="I.1. Récupérer les sources via Git">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="appendixes.html" title="Partie VIII. Annexes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="docguide-docbook.html" title="J.1. DocBook">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">I.1. Récupérer les sources via <span class="productname">Git</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> J.1. DocBook</td></tr></table></div></div>

## Annexe J\. Documentation { id="DOCGUIDE" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="docguide-docbook.html">J.1. DocBook</a></span></dt><dt><span class="sect1"><a href="docguide-toolsets.html">J.2. Ensemble d'outils</a></span></dt><dd><dl><dt><span class="sect2"><a href="docguide-toolsets.html#DOCGUIDE-TOOLSETS-INST-FEDORA-ET-AL">J.2.1. Installation sur Fedora, RHEL et dérivés</a></span></dt><dt><span class="sect2"><a href="docguide-toolsets.html#DOCGUIDE-TOOLSETS-INST-FREEBSD">J.2.2. Installation sur FreeBSD</a></span></dt><dt><span class="sect2"><a href="docguide-toolsets.html#DOCGUIDE-TOOLSETS-INST-DEBIAN">J.2.3. Paquetages Debian</a></span></dt><dt><span class="sect2"><a href="docguide-toolsets.html#DOCGUIDE-TOOLSETS-INST-MACOS">J.2.4. macOS</a></span></dt><dt><span class="sect2"><a href="docguide-toolsets.html#DOCGUIDE-TOOLSETS-CONFIGURE">J.2.5. Détection par <code class="command">configure</code></a></span></dt></dl></dd><dt><span class="sect1"><a href="docguide-build.html">J.3. Construire la documentation avec Make</a></span></dt><dd><dl><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-HTML">J.3.1. HTML</a></span></dt><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-MANPAGES">J.3.2. Pages man (de manuel)</a></span></dt><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-PDF">J.3.3. PDF</a></span></dt><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-PLAIN-TEXT">J.3.4. Fichiers texte</a></span></dt><dt><span class="sect2"><a href="docguide-build.html#DOCGUIDE-BUILD-SYNTAX-CHECK">J.3.5. Vérification syntaxique</a></span></dt></dl></dd><dt><span class="sect1"><a href="docguide-build-meson.html">J.4. Construire la documentation avec Meson</a></span></dt><dt><span class="sect1"><a href="docguide-authoring.html">J.5. Écriture de la documentation</a></span></dt><dd><dl><dt><span class="sect2"><a href="docguide-authoring.html#DOCGUIDE-AUTHORING-EMACS">J.5.1. Emacs</a></span></dt></dl></dd><dt><span class="sect1"><a href="docguide-style.html">J.6. Guide des styles</a></span></dt><dd><dl><dt><span class="sect2"><a href="docguide-style.html#DOCGUIDE-STYLE-REF-PAGES">J.6.1. Pages de références</a></span></dt></dl></dd></dl></div><p>
  <span class="productname">PostgreSQL</span> fournit quatre formats principaux
  de documentation :

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     le texte brut, pour les informations de pré-installation ;
    </p></li><li class="listitem"><p>
     <acronym class="acronym">HTML</acronym>, pour la lecture en ligne et les références ;
    </p></li><li class="listitem"><p>
     PDF, pour l'impression ;
    </p></li><li class="listitem"><p>
     les pages man (de manuel), pour la référence rapide.
    </p></li></ul></div><p>

  De plus, un certain nombre de fichiers <code class="filename">README</code> peuvent
  être trouvés à divers endroits de l'arbre des sources de
  <span class="productname">PostgreSQL</span>. Ils renseignent
  l'utilisateur sur différents points d'implantation.
 </p><p>
  La documentation <acronym class="acronym">HTML</acronym> et les pages de manuel
  font parties de la distribution standard et sont installées par
  défaut. Les documents au format PDF sont disponibles
  indépendemment par téléchargement.
 </p></div>
