---
title: "Annexe I. Dépôt du code source"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-node">Dépôt du code source</span><div class="supported-versions">Supported Versions: <a href="../18/sourcerepo.html">18</a> / <a href="../17/sourcerepo.html">17</a> / <strong>16</strong> / <a href="../15/sourcerepo.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="external-extensions.html" title="H.4. Extensions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="appendixes.html" title="Partie VIII. Annexes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="git.html" title="I.1. Récupérer les sources via Git">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">H.4. Extensions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> I.1. Récupérer les sources via <span class="productname">Git</span></td></tr></table></div></div>

## Annexe I\. Dépôt du code source { id="SOURCEREPO" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="git.html">I.1. Récupérer les sources via <span class="productname">Git</span></a></span></dt></dl></div><p>
  Le code source de <span class="productname">PostgreSQL</span> est stocké et géré
  en utilisant le système de contrôle de version appelé
  <span class="productname">Git</span>. Un miroir public du dépôt maître est
  disponible ; il est mis à jour une minute après chaque changement du
  dépôt maître.
 </p><p>
  Notre wiki, <a class="ulink" href="https://wiki.postgresql.org/wiki/Working_with_Git" target="_top">https://wiki.postgresql.org/wiki/Working_with_Git</a>, contient
  des informations sur l'utilisation de Git.
 </p><p>
  Notez que la construction de <span class="productname">PostgreSQL</span> à partir
  du dépôt des sources nécessite des versions raisonnablement récentes de
  <span class="application">bison</span>, <span class="application">flex</span> et
  <span class="application">Perl</span>. Ces outils ne sont pas nécessaires pour
  construire à partir d'une archive tar distribuée car les fichiers générés par
  ces outils sont inclus dans l'archive tar. Les
  autres besoins en outillage sont les mêmes que ceux exposés dans <a class="xref" href="install-requirements.html" title="17.1. Prérequis">Section 17.1</a>.
 </p></div>
