---
title: "J.5. Écriture de la documentation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="docguide.html">Documentation</a></span> » <span class="breadcrumb-node">Écriture de la documentation</span><div class="supported-versions">Supported Versions: <a href="../18/docguide-authoring.html">18</a> / <strong>17</strong> / <a href="../16/docguide-authoring.html">16</a> / <a href="../15/docguide-authoring.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="docguide-build-meson.html" title="J.4. Construire la documentation avec Meson">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="docguide.html" title="Annexe J. Documentation">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="docguide-style.html" title="J.6. Guide des styles">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">J.4. Construire la documentation avec Meson </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> J.6. Guide des styles</td></tr></table></div></div>

## J\.5\. Écriture de la documentation { id="DOCGUIDE-AUTHORING" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="docguide-authoring.html#DOCGUIDE-AUTHORING-EMACS">J.5.1. Emacs</a></span></dt></dl></div><p>
      Les sources de la documentation sont généralement modifiés avec un
      éditeur disposant d'un mode d'édition XML, et encore plus s'il a
      certaines connaissances des langages du schéma XML pour qu'il puisse
      connaître la syntaxe <span class="productname">DocBook</span>.
     </p><p>
      Notez que pour des raisons historiques, les fichiers sources de la
      documentation sont nommés avec une extension <code class="filename">.sgml</code>
      même si ce sont maintenant des fichiers XML. Donc vous aurez besoin
      d'ajuster la configuration de votre éditeur pour configurer le bon
      mode.
     </p></div>

### J\.5\.1\. Emacs { id="DOCGUIDE-AUTHORING-EMACS" }

<div class="pgContent"><p>
       <span class="productname">nXML Mode</span>, qui est fourni avec
       <span class="productname">Emacs</span>, est le mode le plus commun pour
       éditer des documents <acronym class="acronym">XML</acronym> avec
       <span class="productname">Emacs</span>. Il vous permettra d'utiliser
       <span class="application">Emacs</span> pour insérer les balises et vérifier
       la cohérence des balises. Il supporte
       <span class="productname">DocBook</span> directement. Vérifiez le <a class="ulink" href="https://www.gnu.org/software/emacs/manual/html_mono/nxml-mode.html" target="_top">
        manuel nXML</a> pour une documentation détaillée.
      </p><p>
       <code class="filename">src/tools/editors/emacs.samples</code> contient les
       configurations recommendées pour ce mode.
      </p></div>
