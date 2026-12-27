---
title: "Chapitre 24. Localisation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-node">Localisation</span><div class="supported-versions">Supported Versions: <a href="../18/charset.html">18</a> / <a href="../17/charset.html">17</a> / <strong>16</strong> / <a href="../15/charset.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="manage-ag-tablespaces.html" title="23.6. Tablespaces">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="admin.html" title="Partie III. Administration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="locale.html" title="24.1. Support des locales">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">23.6. Tablespaces </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 24.1. Support des locales</td></tr></table></div></div>

## Chapitre 24\. Localisation { id="CHARSET" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="locale.html">24.1. Support des locales</a></span></dt><dd><dl><dt><span class="sect2"><a href="locale.html#LOCALE-OVERVIEW">24.1.1. Aperçu</a></span></dt><dt><span class="sect2"><a href="locale.html#LOCALE-BEHAVIOR">24.1.2. Comportement</a></span></dt><dt><span class="sect2"><a href="locale.html#LOCALE-SELECTING-LOCALES">24.1.3. Sélectionner les locales</a></span></dt><dt><span class="sect2"><a href="locale.html#LOCALE-PROVIDERS">24.1.4. Fournisseurs de locale</a></span></dt><dt><span class="sect2"><a href="locale.html#ICU-LOCALES">24.1.5. Locales ICU</a></span></dt><dt><span class="sect2"><a href="locale.html#LOCALE-PROBLEMS">24.1.6. Problèmes</a></span></dt></dl></dd><dt><span class="sect1"><a href="collation.html">24.2. Support des collations</a></span></dt><dd><dl><dt><span class="sect2"><a href="collation.html#COLLATION-CONCEPTS">24.2.1. Concepts</a></span></dt><dt><span class="sect2"><a href="collation.html#COLLATION-MANAGING">24.2.2. Gestion des collations</a></span></dt><dt><span class="sect2"><a href="collation.html#ICU-CUSTOM-COLLATIONS">24.2.3. Collations personalisées ICU</a></span></dt></dl></dd><dt><span class="sect1"><a href="multibyte.html">24.3. Support des jeux de caractères</a></span></dt><dd><dl><dt><span class="sect2"><a href="multibyte.html#MULTIBYTE-CHARSET-SUPPORTED">24.3.1. Jeux de caractères supportés</a></span></dt><dt><span class="sect2"><a href="multibyte.html#MULTIBYTE-SETTING">24.3.2. Choisir le jeu de caractères</a></span></dt><dt><span class="sect2"><a href="multibyte.html#MULTIBYTE-AUTOMATIC-CONVERSION">24.3.3. Conversion automatique d'encodage entre serveur et client</a></span></dt><dt><span class="sect2"><a href="multibyte.html#MULTIBYTE-CONVERSIONS-SUPPORTED">24.3.4. Conversions disponibles entre jeux de caractères</a></span></dt><dt><span class="sect2"><a href="multibyte.html#MULTIBYTE-FURTHER-READING">24.3.5. Pour aller plus loin</a></span></dt></dl></dd></dl></div><p>
  Ce chapitre décrit les fonctionnalités
  de régionalisation (ou localisation) disponibles,
  du point de vue de l'administrateur.
  <span class="productname">PostgreSQL</span> fournit deux approches
  différentes pour la gestion de la localisation :

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     l'utilisation des fonctionnalités de locales du système d'exploitation
     pour adapter à la locale l'ordre des tris, le formatage des chiffres, la
     traduction des messages et d'autres aspects. Ceci est couvert dans <a class="xref" href="locale.html" title="24.1. Support des locales">Section 24.1</a> et <a class="xref" href="collation.html" title="24.2. Support des collations">Section 24.2</a> ;
    </p></li><li class="listitem"><p>
     la fourniture d'un certain nombre d'encodages différents, afin de pouvoir
     stocker du texte dans toutes les langues, et de la capacité à traduire
     l'encodage entre client et serveur.
     Ceci est couvert dans <a class="xref" href="multibyte.html" title="24.3. Support des jeux de caractères">Section 24.3</a>.
    </p></li></ul></div><p>
 </p></div>
