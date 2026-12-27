---
title: "Chapitre 35. Large Objects"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-node">Large Objects</span><div class="supported-versions">Supported Versions: <a href="../18/largeobjects.html">18</a> / <a href="../17/largeobjects.html">17</a> / <a href="../16/largeobjects.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="libpq-example.html" title="34.22. Exemples de programmes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-interfaces.html" title="Partie IV. Interfaces client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="lo-intro.html" title="35.1. Introduction">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">34.22. Exemples de programmes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 35.1. Introduction</td></tr></table></div></div>

## Chapitre 35\. Large Objects { id="LARGEOBJECTS" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="lo-intro.html">35.1. Introduction</a></span></dt><dt><span class="sect1"><a href="lo-implementation.html">35.2. Fonctionnalités de l'implantation</a></span></dt><dt><span class="sect1"><a href="lo-interfaces.html">35.3. Interfaces client</a></span></dt><dd><dl><dt><span class="sect2"><a href="lo-interfaces.html#LO-CREATE">35.3.1. Créer un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-IMPORT">35.3.2. Importer un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-EXPORT">35.3.3. Exporter un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-OPEN">35.3.4. Ouvrir un « Large Object » existant</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-WRITE">35.3.5. Écrire des données dans un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-READ">35.3.6. Lire des données à partir d'un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-SEEK">35.3.7. Recherche dans un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-TELL">35.3.8. Obtenir la position de recherche d'un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-TRUNCATE">35.3.9. Tronquer un « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-CLOSE">35.3.10. Fermer un descripteur de « Large Object »</a></span></dt><dt><span class="sect2"><a href="lo-interfaces.html#LO-UNLINK">35.3.11. Supprimer un objet large</a></span></dt></dl></dd><dt><span class="sect1"><a href="lo-funcs.html">35.4. Fonctions du côté serveur</a></span></dt><dt><span class="sect1"><a href="lo-examplesect.html">35.5. Programme d'exemple</a></span></dt></dl></div><a id="id-1.7.4.2" class="indexterm"></a><a id="id-1.7.4.3" class="indexterm"></a><p>
  <span class="productname">PostgreSQL</span> dispose de fonctionnalités concernant
  les <em class="firstterm">Large Objects</em>, fournissant un accès de style
  flux aux données utilisateurs stockées dans une structure spéciale. L'accès
  en flux est utile pour travailler avec des valeurs de données trop larges
  pour être manipulées convenablement en entier.
 </p><p>
  Ce chapitre décrit l'implantation, la programmation et les interfaces du
  langage de requêtes pour les données de type « Large Objects » dans
  <span class="productname">PostgreSQL</span>. Nous utilisons la bibliothèque C
  <span class="application">libpq</span> pour les exemples de ce chapitre mais la
  plupart des interfaces natives de programmation de
  <span class="productname">PostgreSQL</span> supportent des fonctionnalités
  équivalentes. D'autres interfaces pourraient utiliser l'interface des «
  Large Objects » en interne pour fournir un support générique des valeurs
  larges. Ceci n'est pas décrit ici.
 </p></div>
