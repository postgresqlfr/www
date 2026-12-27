---
title: "9.14. Fonctions UUID"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions UUID</span><div class="supported-versions">Supported Versions: <a href="../18/functions-uuid.html">18</a> / <strong>17</strong> / <a href="../16/functions-uuid.html">16</a> / <a href="../15/functions-uuid.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="functions-textsearch.html" title="9.13. Fonctions et opérateurs de recherche plein texte">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions-xml.html" title="9.15. Fonctions XML">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">9.13. Fonctions et opérateurs de recherche plein texte </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 9.15. Fonctions XML</td></tr></table></div></div>

## 9\.14\. Fonctions UUID { id="FUNCTIONS-UUID" }

<div class="pgContent"><a id="id-1.5.8.20.2" class="indexterm"></a><a id="id-1.5.8.20.3" class="indexterm"></a><a id="id-1.5.8.20.4" class="indexterm"></a><a id="id-1.5.8.20.5" class="indexterm"></a><p>
  <span class="productname">PostgreSQL</span> inclut une fonction pour générer un
  UUID :
  </p><pre class="synopsis">
<code class="function">gen_random_uuid</code> () → <code class="returnvalue">uuid</code>
  </pre><p>
  Cette fonction renvoie un UUID version 4 (aléatoire). Ceci est le type
  le plus communément utilisé d'UUID et est approprié pour la plupart
  des applications.
 </p><p>
  Le module <a class="xref" href="uuid-ossp.html" title="F.47. uuid-ossp -- un générateur d'UUID">uuid-ossp</a> fournit des fonctions supplémentaires
  implémentant d'autres algorithmes standards de génération d'UUID.
 </p><p>
  Il existe également des fonctions pour extraire des données à partir des UUID :
</p><pre class="synopsis">
<code class="function">uuid_extract_timestamp</code> (uuid) → <code class="returnvalue">timestamp with time zone</code>
</pre><p>
  Cette fonction extrait un <code class="type">timestamp with time zone</code> à partir des UUID
  de version 1. Pour les autres versions, cette fonction renvoie null. Notez que
  l'horodatage extrait n'est pas nécessairement exactement égal à l'heure à laquelle l'UUID
  a été généré ; cela dépend de l'implémentation qui a généré l'UUID.
 </p><p>
</p><pre class="synopsis">
<code class="function">uuid_extract_version</code> (uuid) → <code class="returnvalue">smallint</code>
</pre><p>
 Cette fonction extrait la version d'un UUID de la variante décrite par la
 <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc4122" target="_top">RFC 4122</a>. Pour
 les autres variantes, cette fonction renvoie NULL. Par exemple, pour un UUID
 généré par <code class="function">gen_random_uuid</code>, cette fonction renverra 4.
 </p><p>
  <span class="productname">PostgreSQL</span> fournit aussi les opérateurs de
  comparaison habituels affichés dans <a class="xref" href="functions-comparison.html#FUNCTIONS-COMPARISON-OP-TABLE" title="Tableau 9.1. Opérateurs de comparaison">Tableau 9.1</a> pour les UUID.
 </p></div>
