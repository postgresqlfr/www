---
title: "Chapitre 43. PL/Perl -- Langage de procédures Perl"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-node">PL/Perl  --  Langage de procédures Perl</span><div class="supported-versions">Supported Versions: <a href="../18/plperl.html">18</a> / <strong>17</strong> / <a href="../16/plperl.html">16</a> / <a href="../15/plperl.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl-procnames.html" title="42.12. Noms de procédure Tcl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="server-programming.html" title="Partie V. Programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plperl-funcs.html" title="43.1. Fonctions et arguments PL/Perl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">42.12. Noms de procédure Tcl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 43.1. Fonctions et arguments PL/Perl</td></tr></table></div></div>

## Chapitre 43\. PL/Perl \-\- Langage de procédures Perl { id="PLPERL" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="plperl-funcs.html">43.1. Fonctions et arguments PL/Perl</a></span></dt><dt><span class="sect1"><a href="plperl-data.html">43.2. Valeurs en PL/Perl</a></span></dt><dt><span class="sect1"><a href="plperl-builtins.html">43.3. Fonctions incluses</a></span></dt><dd><dl><dt><span class="sect2"><a href="plperl-builtins.html#PLPERL-DATABASE">43.3.1. Accès à la base de données depuis PL/Perl</a></span></dt><dt><span class="sect2"><a href="plperl-builtins.html#PLPERL-UTILITY-FUNCTIONS">43.3.2. Fonctions utiles en PL/Perl</a></span></dt></dl></dd><dt><span class="sect1"><a href="plperl-global.html">43.4. Valeurs globales dans PL/Perl</a></span></dt><dt><span class="sect1"><a href="plperl-trusted.html">43.5. Niveaux de confiance de PL/Perl</a></span></dt><dt><span class="sect1"><a href="plperl-triggers.html">43.6. Triggers PL/Perl</a></span></dt><dt><span class="sect1"><a href="plperl-event-triggers.html">43.7. Triggers sur événements avec PL/Perl</a></span></dt><dt><span class="sect1"><a href="plperl-under-the-hood.html">43.8. PL/Perl sous le capot</a></span></dt><dd><dl><dt><span class="sect2"><a href="plperl-under-the-hood.html#PLPERL-CONFIG">43.8.1. Configuration</a></span></dt><dt><span class="sect2"><a href="plperl-under-the-hood.html#PLPERL-MISSING">43.8.2. Limitations et fonctionnalités absentes</a></span></dt></dl></dd></dl></div><a id="id-1.8.10.2" class="indexterm"></a><a id="id-1.8.10.3" class="indexterm"></a><p>
  PL/Perl est un langage de procédures chargeable qui vous permet d'écrire des
  fonctions et procédures <span class="productname">PostgreSQL</span> dans le <a class="ulink" href="https://www.perl.org" target="_top">langage de programmation Perl</a>.
 </p><p>
  Le principal avantage habituellement cité quant à l'utilisation de Perl est que cela
  permet l'utilisation des nombreux opérateurs et fonctions de <span class="quote">« <span class="quote">gestion
   de chaînes</span> »</span> disponibles grâce à Perl dans des fonctions et procédures stockées.
  L'analyse de chaînes complexes se trouve facilitée par l'utilisation de Perl
  et des fonctions et structures de contrôle fournies dans PL/pgSQL.
 </p><p>
  Pour installer PL/Perl dans une base de données spécifique, utilisez
  <code class="literal">CREATE EXTENSION plperl</code>.
 </p><div class="tip"><h3 class="title">Astuce</h3><p>
   Si un langage est installé dans <code class="literal">template1</code>, toutes les
   bases de données créées ultérieurement disposeront automatiquement de ce
   langage.
  </p></div><div class="note"><h3 class="title">Note</h3><p>
   Les utilisateurs des paquetages sources doivent explicitement autoriser la
   construction de PL/Perl pendant le processus d'installation (se référer à
   la <a class="xref" href="installation.html" title="Chapitre 17. Procédure d'installation depuis le code source">Chapitre 17</a> pour plus d'informations). Les utilisateurs
   des paquetages binaires peuvent trouver PL/Perl dans un sous-paquetage
   séparé.
  </p></div></div>
