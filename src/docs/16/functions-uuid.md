---
title: "9.14. Fonctions UUID"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions UUID</span><div class="supported-versions">Supported Versions: <a href="../18/functions-uuid.html">18</a> / <a href="../17/functions-uuid.html">17</a> / <strong>16</strong> / <a href="../15/functions-uuid.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-textsearch.html" title="9.13. Fonctions et opérateurs de recherche plein texte">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions-xml.html" title="9.15. Fonctions XML">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.13. Fonctions et opérateurs de recherche plein texte </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 9.15. Fonctions XML</td></tr></table></div></div>

## 9\.14\. Fonctions UUID { id="FUNCTIONS-UUID" }

<div class="pgContent"><a id="id-1.5.8.20.2" class="indexterm"></a><a id="id-1.5.8.20.3" class="indexterm"></a><p>
  <span class="productname">PostgreSQL</span> inclut une fonction pour générer un
  UUID :
  </p><pre class="synopsis">
<code class="function">gen_random_uuid</code> () → <code class="returnvalue">uuid</code>
  </pre><p>
  Cette fonction renvoie un UUID version 4 (aléatoire). Ceci est le type
  le plus communément utilisé d'UUID et est approprié pour la plupart
  des applications.
 </p><p>
  Le module <a class="xref" href="uuid-ossp.html" title="F.49. uuid-ossp -- un générateur d'UUID">uuid-ossp</a> fournit des fonctions supplémentaires
  implémentant d'autres algorithmes standards de génération d'UUID.
 </p><p>
  <span class="productname">PostgreSQL</span> fournit aussi les opérateurs de
  comparaison habituels affichés dans <a class="xref" href="functions-comparison.html#FUNCTIONS-COMPARISON-OP-TABLE" title="Tableau 9.1. Opérateurs de comparaison">Tableau 9.1</a> pour les UUID.
 </p></div>
