<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>J.5. Écriture de la documentation</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="docguide-build-meson.html" title="J.4. Construire la documentation avec Meson" /><link rel="next" href="docguide-style.html" title="J.6. Guide des styles" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="docguide.html">Documentation</a></span> » <span class="breadcrumb-node">Écriture de la documentation</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="docguide-build-meson.html" title="J.4. Construire la documentation avec Meson">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="docguide.html" title="Annexe J. Documentation">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="docguide-style.html" title="J.6. Guide des styles">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">J.4. Construire la documentation avec Meson </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> J.6. Guide des styles</td></tr></table></div><div class="sect1" id="DOCGUIDE-AUTHORING"><div class="titlepage"><div><div><h2 class="title" style="clear: both">J.5. Écriture de la documentation <a href="#DOCGUIDE-AUTHORING" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="docguide-authoring.html#DOCGUIDE-AUTHORING-EMACS">J.5.1. Emacs</a></span></dt></dl></div><p>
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
     </p><div class="sect2" id="DOCGUIDE-AUTHORING-EMACS"><div class="titlepage"><div><div><h3 class="title">J.5.1. Emacs <a href="#DOCGUIDE-AUTHORING-EMACS" class="id_link">#</a></h3></div></div></div><p>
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
      </p></div></div></div></body></html>