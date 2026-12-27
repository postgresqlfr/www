---
title: "Chapitre 15. Requêtes parallélisées"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-node">Requêtes parallélisées</span><div class="supported-versions">Supported Versions: <a href="../18/parallel-query.html">18</a> / <a href="../17/parallel-query.html">17</a> / <strong>16</strong> / <a href="../15/parallel-query.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="non-durability.html" title="14.5. Configuration avec une perte acceptée">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql.html" title="Partie II. Langage SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="how-parallel-query-works.html" title="15.1. Comment fonctionne la parallélisation des requêtes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">14.5. Configuration avec une perte acceptée </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 15.1. Comment fonctionne la parallélisation des requêtes</td></tr></table></div></div>

## Chapitre 15\. Requêtes parallélisées { id="PARALLEL-QUERY" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="how-parallel-query-works.html">15.1. Comment fonctionne la parallélisation des requêtes</a></span></dt><dt><span class="sect1"><a href="when-can-parallel-query-be-used.html">15.2. Quand la parallélisation des requêtes peut-elle être utilisée ?</a></span></dt><dt><span class="sect1"><a href="parallel-plans.html">15.3. Plans parallélisés</a></span></dt><dd><dl><dt><span class="sect2"><a href="parallel-plans.html#PARALLEL-SCANS">15.3.1. Parcours parallélisés</a></span></dt><dt><span class="sect2"><a href="parallel-plans.html#PARALLEL-JOINS">15.3.2. Jointures parallélisées</a></span></dt><dt><span class="sect2"><a href="parallel-plans.html#PARALLEL-AGGREGATION">15.3.3. Agrégations parallélisées</a></span></dt><dt><span class="sect2"><a href="parallel-plans.html#PARALLEL-APPEND">15.3.4. Parallel Append</a></span></dt><dt><span class="sect2"><a href="parallel-plans.html#PARALLEL-PLAN-TIPS">15.3.5. Conseils pour les plans parallélisés</a></span></dt></dl></dd><dt><span class="sect1"><a href="parallel-safety.html">15.4. Sécurité de la parallélisation</a></span></dt><dd><dl><dt><span class="sect2"><a href="parallel-safety.html#PARALLEL-LABELING">15.4.1. Marquage de parallélisation pour les fonctions et agrégats</a></span></dt></dl></dd></dl></div><a id="id-1.5.14.2" class="indexterm"></a><p>
  <span class="productname">PostgreSQL</span> peut préparer des plans de requêtes
  utilisant plusieurs CPU pour répondre plus rapidement à certaines requêtes.
  Cette fonctionnalité est connue sous le nom de requêtes parallélisées. Un
  grand nombre de requêtes ne peuvent pas bénéficier de cette fonctionnalité,
  soit à cause de la limitation de l'implémentation actuelle, soit parce qu'il
  n'existe pas de plan imaginable qui soit plus rapide qu'un plan
  sériel. Néanmoins, pour les requêtes pouvant en bénéficier, l'accélération
  due à une requête parallélisée est souvent très significative. Beaucoup de
  ces requêtes peuvent s'exécuter au moins deux fois plus rapidement grâce à
  la parallélisation, et certaines requêtes quatre fois
  voire plus. Les requêtes touchant à une grande quantité de données, mais
  ne retournant que quelques lignes à l'utilisateur sont généralement celles
  qui bénéficient le plus de cette fonctionnalité. Ce chapitre explique
  quelques détails sur le fonctionnement des requêtes parallélisées et dans
  quelles situations elles peuvent être utilisées pour que les
  utilisateurs intéressés sachent quoi en attendre.
 </p></div>
