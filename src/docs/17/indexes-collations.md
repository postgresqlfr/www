---
title: "11.11. Index et collationnements"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Index et collationnements</span><div class="supported-versions">Supported Versions: <a href="../18/indexes-collations.html">18</a> / <strong>17</strong> / <a href="../16/indexes-collations.html">16</a> / <a href="../15/indexes-collations.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="indexes-opclass.html" title="11.10. Classes et familles d'opérateurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="indexes.html" title="Chapitre 11. Index">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="indexes-examine.html" title="11.12. Examiner l'utilisation des index">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">11.10. Classes et familles d'opérateurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 11.12. Examiner l'utilisation des index</td></tr></table></div></div>

## 11\.11\. Index et collationnements { id="INDEXES-COLLATIONS" }

<div class="pgContent"><p>
  Un index peut supporter seulement un collationnement par colonne d'index.
  Si plusieurs collationnements ont un intérêt, plusieurs index pourraient
  être nécessaires.
 </p><p>
  Regardez ces requêtes :
  </p><pre class="programlisting">
CREATE TABLE test1c (
    id integer,
    content varchar COLLATE "x"
);

CREATE INDEX test1c_content_index ON test1c (content);
  </pre><p>
  L'index utilise automatiquement le collationnement de la colonne
  sous-jacente. Donc une requête de la forme
  </p><pre class="programlisting">
SELECT * FROM test1c WHERE content &gt; <em class="replaceable"><code>constant</code></em>;
  </pre><p>
  peut utiliser l'index, car la comparaison utilisera par défaut le
  collationnement de la colonne. Néanmoins, cet index ne peut pas accélérer
  les requêtes qui impliquent d'autres collationnements. Donc, pour des
  requêtes de cette forme
  </p><pre class="programlisting">
SELECT * FROM test1c WHERE content &gt; <em class="replaceable"><code>constant</code></em> COLLATE "y";
  </pre><p>
  un index supplémentaire, supportant le collationnement <code class="literal">"y"</code>
  peut être ajouté ainsi :
  </p><pre class="programlisting">
CREATE INDEX test1c_content_y_index ON test1c (content COLLATE "y");
  </pre><p>
 </p></div>
