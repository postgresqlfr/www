---
title: "Chapitre 39. Triggers (triggers)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-node">Triggers (triggers)</span><div class="supported-versions">Supported Versions: <a href="../18/triggers.html">18</a> / <a href="../17/triggers.html">17</a> / <a href="../16/triggers.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="extend-pgxs.html" title="38.18. Outils de construction d'extension">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="server-programming.html" title="Partie V. Programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="trigger-definition.html" title="39.1. Aperçu du comportement des triggers">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">38.18. Outils de construction d'extension </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 39.1. Aperçu du comportement des triggers</td></tr></table></div></div>

## Chapitre 39\. Triggers (triggers) { id="TRIGGERS" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="trigger-definition.html">39.1. Aperçu du comportement des triggers</a></span></dt><dt><span class="sect1"><a href="trigger-datachanges.html">39.2. Visibilité des modifications des données</a></span></dt><dt><span class="sect1"><a href="trigger-interface.html">39.3. Écrire des fonctions triggers en C</a></span></dt><dt><span class="sect1"><a href="trigger-example.html">39.4. Un exemple complet de trigger</a></span></dt></dl></div><a id="id-1.8.4.2" class="indexterm"></a><p>
  Ce chapitre fournit des informations générales sur l'écriture des fonctions
  pour trigger. Ces fonctions peuvent être écrites dans
  la plupart des langages de procédure disponibles incluant
  <span class="application">PL/pgSQL</span> (<a class="xref" href="plpgsql.html" title="Chapitre 43. PL/pgSQL -- Langage de procédures SQL">Chapitre 43</a>),
  <span class="application">PL/Tcl</span> (<a class="xref" href="pltcl.html" title="Chapitre 44. PL/Tcl -- Langage de procédures Tcl">Chapitre 44</a>),
  <span class="application">PL/Perl</span> (<a class="xref" href="plperl.html" title="Chapitre 45. PL/Perl -- Langage de procédures Perl">Chapitre 45</a>) et
  <span class="application">PL/Python</span> (<a class="xref" href="plpython.html" title="Chapitre 46. PL/Python -- Langage de procédures Python">Chapitre 46</a>). Après avoir
  lu ce chapitre, vous devriez consulter le chapitre sur votre langage de
  procédure favori pour découvrir les spécificités de l'écriture de triggers dans ce langage.
 </p><p>
  Il est aussi possible d'écrire une fonction trigger en C, bien que la plupart
  des gens trouvent plus facile d'utiliser un des langages de procédure. Il est
  actuellement impossible d'écrire une fonction trigger en simple SQL.
 </p></div>
