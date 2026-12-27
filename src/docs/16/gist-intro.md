---
title: "68.1. Introduction"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="gist.html">Index GiST</a></span> » <span class="breadcrumb-node">Introduction</span><div class="supported-versions">Supported Versions: <strong>16</strong> / <a href="../15/gist-intro.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="gist.html" title="Chapitre 68. Index GiST">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="gist.html" title="Chapitre 68. Index GiST">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="gist-builtin-opclasses.html" title="68.2. Classes d'opérateur internes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 68. Index GiST </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 68.2. Classes d'opérateur internes</td></tr></table></div></div>

## 68\.1\. Introduction { id="GIST-INTRO" }

<div class="pgContent"><p>
   <acronym class="acronym">GiST</acronym> est un acronyme de <span class="foreignphrase"><em class="foreignphrase">Generalized
    Search Tree</em></span>, c'est-à-dire arbre de recherche généralisé.
   C'est une méthode d'accès balancée à structure de type arbre,
   qui agit comme un modèle de base dans lequel il est possible d'implanter
   des schémas d'indexage arbitraires. B-trees, R-trees et de nombreux autres
   schémas d'indexage peuvent être implantés en <acronym class="acronym">GiST</acronym>.
  </p><p>
   <acronym class="acronym">GiST</acronym> a pour avantage d'autoriser le développement
   de types de données personnalisés avec les méthodes d'accès appropriées, par
   un expert en types de données, plutôt que par un expert en
   bases de données.
  </p><p>
   Quelques informations disponibles ici sont dérivées du <a class="ulink" href="http://gist.cs.berkeley.edu/" target="_top">site web</a> du projet d'indexage
   GiST de l'université de Californie à Berkeley et de la <a class="ulink" href="http://www.sai.msu.su/~megera/postgres/gist/papers/concurrency/access-methods-for-next-generation.pdf.gz" target="_top">thèse
    de Marcel Kornacker,
    Méthodes d'accès pour les systèmes de bases de données de la prochaine
    génération</a>. L'implantation <acronym class="acronym">GiST</acronym> de
   <span class="productname">PostgreSQL</span> est principalement maintenu
   par Teodor Sigaev et Oleg Bartunov. Leur <a class="ulink" href="http://www.sai.msu.su/~megera/postgres/gist/" target="_top">site web</a> fournit
   de plus amples informations.
  </p></div>
