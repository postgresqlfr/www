<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>Chapitre 18. Installation à partir du code source sur Windows</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="installation-platform-notes.html" title="17.7. Notes spécifiques à des plateformes" /><link rel="next" href="install-windows-full.html" title="18.1. Construire avec Visual C++ ou le Microsoft Windows SDK" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-node">Installation à partir du code source sur
  <span class="productname">Windows</span></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="installation-platform-notes.html" title="17.7. Notes spécifiques à des plateformes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="admin.html" title="Partie III. Administration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="install-windows-full.html" title="18.1. Construire avec Visual C++ ou le&#10;   Microsoft Windows SDK">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">17.7. Notes spécifiques à des plateformes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 18.1. Construire avec <span class="productname">Visual C++</span> ou le
   <span class="productname">Microsoft Windows SDK</span></td></tr></table></div><div class="chapter" id="INSTALL-WINDOWS"><div class="titlepage"><div><div><h2 class="title">Chapitre 18. Installation à partir du code source sur
  <span class="productname">Windows</span></h2></div></div></div><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="install-windows-full.html">18.1. Construire avec <span class="productname">Visual C++</span> ou le
   <span class="productname">Microsoft Windows SDK</span></a></span></dt><dd><dl><dt><span class="sect2"><a href="install-windows-full.html#INSTALL-WINDOWS-FULL-REQUIREMENTS">18.1.1. Prérequis</a></span></dt><dt><span class="sect2"><a href="install-windows-full.html#INSTALL-WINDOWS-FULL-64-BIT">18.1.2. Considérations spéciales pour Windows 64 bits</a></span></dt><dt><span class="sect2"><a href="install-windows-full.html#INSTALL-WINDOWS-FULL-BUILD">18.1.3. Construction</a></span></dt><dt><span class="sect2"><a href="install-windows-full.html#INSTALL-WINDOWS-FULL-CLEAN-INST">18.1.4. Nettoyage et installation</a></span></dt><dt><span class="sect2"><a href="install-windows-full.html#INSTALL-WINDOWS-FULL-REG-TESTS">18.1.5. Exécuter les tests de régression</a></span></dt></dl></dd></dl></div><a id="id-1.6.5.2" class="indexterm"></a><p>
  Il est recommandé que la plupart des utilisateurs téléchargent la
  distribution binaire pour Windows, disponible sous la forme d'un package
  d'installation graphique à partir du site web du projet
  <span class="productname">PostgreSQL</span> sur <a class="ulink" href="https://www.postgresql.org/download/" target="_top">https://www.postgresql.org/download/</a>. La compilation à partir
  des sources n'est destinée qu'aux personnes qui développent
  <span class="productname">PostgreSQL</span> ou des extensions.
 </p><p>
  Il existe différentes façons de construire PostgreSQL sur
  <span class="productname">Windows</span>. La façon la plus simple de le faire
  avec les outils Microsoft est d'installer
  <span class="productname">Visual Studio 2026</span>, et d'utiliser son compilateur. Il est aussi
  possible de construire PostgreSQL avec <span class="productname">Microsoft Visual C++
  2015 à 2026</span>. Dans certains cas, il faut installer le
  <span class="productname">Windows SDK</span> en plus du compilateur.
 </p><p>
  Il est aussi possible de construire PostgreSQL avec les outils de
  compilation GNU fournis par <span class="productname">MinGW</span>, ou avec
  <span class="productname">Cygwin</span> pour les anciennes versions de
  <span class="productname">Windows</span>.
 </p><p>
  <span class="productname">MinGW</span> ou
  <span class="productname">Cygwin</span> utilisent le système habituel de
  compilation (voir <a class="xref" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Chapitre 17</a>, et les notes spécifiques
  dans <a class="xref" href="installation-platform-notes.html#INSTALLATION-NOTES-MINGW" title="17.7.4. MinGW/Windows Natif">Section 17.7.4</a> et <a class="xref" href="installation-platform-notes.html#INSTALLATION-NOTES-CYGWIN" title="17.7.2. Cygwin">Section 17.7.2</a>). Pour produire des binaires natifs 64 bits
  dans ces environnements, utilisez les outils de
  <span class="productname">MinGW-w64</span>. Ils peuvent également être
  utilisés pour cross-compiler vers des systèmes
  <span class="productname">Windows</span> 32 et 64 bits sur d'autres machines,
  comme <span class="productname">Linux</span> et
  <span class="productname">macOS</span>. <span class="productname">Cygwin</span>
  n'est pas recommandé pour un serveur de
  production, et ne devrait être utilisé qu'à destination
  d'anciennes versions de <span class="productname">Windows</span>, où la
  construction native ne fonctionne pas. Les exécutables officiels sont construits avec
  <span class="productname">Visual Studio</span>.
 </p><p>
  Les exécutables natifs de <span class="application">psql</span> ne supportent
  pas l'édition de la ligne de commande. La version de psql construite avec
  <span class="productname">Cygwin</span> la supporte,
  donc elle devrait être utilisée là où on a besoin d'un psql
  interactif sous <span class="productname">Windows</span>.
 </p></div></div></body></html>