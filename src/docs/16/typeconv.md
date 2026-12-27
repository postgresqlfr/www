---
title: "Chapitre 10. Conversion de types"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-node">Conversion de types</span><div class="supported-versions">Supported Versions: <a href="../18/typeconv.html">18</a> / <a href="../17/typeconv.html">17</a> / <strong>16</strong> / <a href="../15/typeconv.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-statistics.html" title="9.30. Fonctions d'informations statistiques">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql.html" title="Partie II. Langage SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="typeconv-overview.html" title="10.1. Aperçu">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.30. Fonctions d'informations statistiques </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 10.1. Aperçu</td></tr></table></div></div>

## Chapitre 10\. Conversion de types { id="TYPECONV" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="typeconv-overview.html">10.1. Aperçu</a></span></dt><dt><span class="sect1"><a href="typeconv-oper.html">10.2. Opérateurs</a></span></dt><dt><span class="sect1"><a href="typeconv-func.html">10.3. Fonctions</a></span></dt><dt><span class="sect1"><a href="typeconv-query.html">10.4. Stockage de valeurs</a></span></dt><dt><span class="sect1"><a href="typeconv-union-case.html">10.5. Constructions <code class="literal">UNION</code>, <code class="literal">CASE</code> et
constructions relatives</a></span></dt><dt><span class="sect1"><a href="typeconv-select.html">10.6. Colonnes de sortie du <code class="literal">SELECT</code></a></span></dt></dl></div><a id="id-1.5.9.2" class="indexterm"></a><p>
  Le mélange de différents types de données dans la même expression peut être
  requis, intentionnellement ou pas, par les instructions
  <acronym class="acronym">SQL</acronym>. <span class="productname">PostgreSQL</span> possède des
  fonctionnalités étendues pour évaluer les expressions de type mixte.
 </p><p>
  Dans la plupart des cas, un utilisateur n'aura pas besoin de comprendre les
  détails du mécanisme de conversion des types. Cependant, les conversions
  implicites faites par <span class="productname">PostgreSQL</span> peuvent affecter
  le résultat d'une requête. Quand cela est nécessaire, ces résultats peuvent
  être atteints directement en utilisant la conversion
  <span class="emphasis"><em>explicite</em></span> de types.
 </p><p>
  Ce chapitre introduit les mécanismes et les conventions sur les conversions
  de types dans <span class="productname">PostgreSQL</span>. Référez-vous aux
  sections appropriées du <a class="xref" href="datatype.html" title="Chapitre 8. Types de données">Chapitre 8</a> et du <a class="xref" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Chapitre 9</a> pour plus d'informations sur les types de données
  spécifiques, les fonctions et les opérateurs autorisés.
 </p></div>
