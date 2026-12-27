---
title: "1. Définition de PostgreSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="preface.html">Préface</a></span> » <span class="breadcrumb-node">Définition de <span class="productname">PostgreSQL</span></span><div class="supported-versions">Supported Versions: <a href="../18/intro-whatis.html">18</a> / <strong>17</strong> / <a href="../16/intro-whatis.html">16</a> / <a href="../15/intro-whatis.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="preface.html" title="Préface">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="preface.html" title="Préface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="history.html" title="2. Bref historique de PostgreSQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Préface </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 2. Bref historique de <span class="productname">PostgreSQL</span></td></tr></table></div></div>

## 1\. Définition de <span class="productname">PostgreSQL</span> { id="INTRO-WHATIS" }

<div class="pgContent"><p>
   <span class="productname">PostgreSQL</span> est un système de gestion de bases de
   données relationnelles objet (<acronym class="acronym">ORDBMS</acronym>) fondé sur
   <a class="ulink" href="https://dsf.berkeley.edu/postgres.html" target="_top">
    <span class="productname">POSTGRES, Version 4.2</span></a>. Ce dernier a été
   développé à l'université de Californie au département des sciences
   informatiques de Berkeley. POSTGRES est à l'origine de nombreux concepts qui
   ne seront rendus disponibles au sein de systèmes de gestion de bases de
   données commerciaux que bien plus tard.
  </p><p>
   <span class="productname">PostgreSQL</span> est un descendant libre du code
   original de Berkeley. Il supporte une grande partie du standard SQL tout
   en offrant de nombreuses fonctionnalités modernes :

   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: disc; "><li class="listitem"><a class="link" href="sql.html" title="Partie II. Langage SQL">requêtes complexes</a> ;</li><li class="listitem"><a class="link" href="ddl-constraints.html#DDL-CONSTRAINTS-FK" title="5.5.5. Clés étrangères">clés étrangères</a> ;</li><li class="listitem"><a class="link" href="triggers.html" title="Chapitre 37. Triggers (triggers)">triggers</a> ;</li><li class="listitem"><a class="link" href="sql-createview.html#SQL-CREATEVIEW-UPDATABLE-VIEWS" title="Vues modifiables">vues
      modifiables</a> ;</li><li class="listitem"><a class="link" href="transaction-iso.html" title="13.2. Isolation des transactions">intégrité
      transactionnelle</a> ;</li><li class="listitem"><a class="link" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">contrôle des versions concurrentes
      (MVCC, acronyme de « MultiVersion Concurrency Control »)</a>.</li></ul></div><p>

   De plus, <span class="productname">PostgreSQL</span> peut être étendu par
   l'utilisateur de multiples façons, en ajoutant, par exemple :

   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: disc; "><li class="listitem"><a class="link" href="datatype.html" title="Chapitre 8. Types de données">des types de données</a> ;</li><li class="listitem"><a class="link" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">des fonctions</a> ;</li><li class="listitem"><a class="link" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">des opérateurs</a> ;</li><li class="listitem"><a class="link" href="functions-aggregate.html" title="9.21. Fonctions d'agrégat">des fonctions d'agrégat</a> ;</li><li class="listitem"><a class="link" href="indexes.html" title="Chapitre 11. Index">des méthodes d'indexage</a> ;</li><li class="listitem"><a class="link" href="server-programming.html" title="Partie V. Programmation serveur">des langages de procédure</a>.</li></ul></div><p>
  </p><p>
   Et grâce à sa licence libérale, <span class="productname">PostgreSQL</span> peut
   être utilisé, modifié et distribué librement, quel que soit le but visé,
   qu'il soit privé, commercial ou académique.
  </p></div>
