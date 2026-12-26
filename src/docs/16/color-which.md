<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>N.2. Configurer les couleurs</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="color-when.html" title="N.1. Quand les couleurs sont utilisées" /><link rel="next" href="appendix-obsolete.html" title="Annexe O. Fonctionnalités obsolètes ou renommées" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="color.html">Support des couleurs</a></span> » <span class="breadcrumb-node">Configurer les couleurs</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="color-when.html" title="N.1. Quand les couleurs sont utilisées">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="color.html" title="Annexe N. Support des couleurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="appendix-obsolete.html" title="Annexe O. Fonctionnalités obsolètes ou renommées">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">N.1. Quand les couleurs sont utilisées </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Annexe O. Fonctionnalités obsolètes ou renommées</td></tr></table></div><div class="sect1" id="COLOR-WHICH"><div class="titlepage"><div><div><h2 class="title" style="clear: both">N.2. Configurer les couleurs <a href="#COLOR-WHICH" class="id_link">#</a></h2></div></div></div><p>
   Les couleurs actuellement utilisées sont configurées en utilisant la variable
   d'environnement <code class="envar">PG_COLORS</code><a id="id-1.11.15.5.2.2" class="indexterm"></a>
   (notez le pluriel). Sa valeur est une liste de
   <code class="literal"><em class="replaceable"><code>clé</code></em>=<em class="replaceable"><code>valeur</code></em></code>
   séparés par des virgules. Les clés spécifient la couleur utilisée à tel usage.
   Les valeurs suivent les spécifications SGR (Select Graphic Rendition), qui sont
   interprétées par le terminal.
  </p><p>
   Les clés suivantes sont actuellement en usage :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">error</code></span></dt><dd><p>
       Utilisé pour surligner le texte <span class="quote">« <span class="quote">error</span> »</span> dans les messages
       d'erreur.
      </p></dd><dt><span class="term"><code class="literal">warning</code></span></dt><dd><p>
       Utilisé pour surligner le texte <span class="quote">« <span class="quote">warning</span> »</span> dans les messages
       d'avertissement.
      </p></dd><dt><span class="term"><code class="literal">note</code></span></dt><dd><p>
       Utilisé pour surligner les textes <span class="quote">« <span class="quote">detail</span> »</span> et
      <span class="quote">« <span class="quote">hint</span> »</span> dans ces messages</p></dd><dt><span class="term"><code class="literal">locus</code></span></dt><dd><p>
       Utilisé pour surligner l'information d'emplacement (i.e. le nom du
       programme et le nom de fichier) dans les messages.
      </p></dd></dl></div><p>
  </p><p>
   La valeur par défaut est <code class="literal">error=01;31:warning=01;35:note=01;36:locus=01</code>
   (<code class="literal">01;31</code> = rouge en gras, <code class="literal">01;35</code> = magenta en gras,
   <code class="literal">01;36</code> = cyan en gras, <code class="literal">01</code> = couleur par défaut
   en gras).
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Le format des spécifications couleurs est aussi utilisé par d'autres
    paquets de programmes comme <span class="productname">GCC</span>, <span class="productname">GNU
     coreutils</span> et <span class="productname">GNU grep</span>.
   </p></div></div></div></body></html>