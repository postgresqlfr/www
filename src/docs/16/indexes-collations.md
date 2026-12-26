<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>11.11. Index et collationnements</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="indexes-opclass.html" title="11.10. Classes et familles d'opérateurs" /><link rel="next" href="indexes-examine.html" title="11.12. Examiner l'utilisation des index" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Index et collationnements</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="indexes-opclass.html" title="11.10. Classes et familles d'opérateurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="indexes.html" title="Chapitre 11. Index">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="indexes-examine.html" title="11.12. Examiner l'utilisation des index">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">11.10. Classes et familles d'opérateurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 11.12. Examiner l'utilisation des index</td></tr></table></div><div class="sect1" id="INDEXES-COLLATIONS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">11.11. Index et collationnements <a href="#INDEXES-COLLATIONS" class="id_link">#</a></h2></div></div></div><p>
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
 </p></div></div></body></html>