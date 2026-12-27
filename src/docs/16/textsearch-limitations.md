---
title: "12.11. Limites"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="textsearch.html">Recherche plein texte</a></span> » <span class="breadcrumb-node">Limites</span><div class="supported-versions">Supported Versions: <a href="../18/textsearch-limitations.html">18</a> / <a href="../17/textsearch-limitations.html">17</a> / <strong>16</strong> / <a href="../15/textsearch-limitations.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="textsearch-psql.html" title="12.10. Support de psql">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">12.10. Support de <span class="application">psql</span> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 13. Contrôle d'accès simultané</td></tr></table></div></div>

## 12\.11\. Limites { id="TEXTSEARCH-LIMITATIONS" }

<div class="pgContent"><p>
   Les limites actuelles de la recherche plein texte de
   <span class="productname">PostgreSQL</span> sont :
   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>La longueur de chaque lexème doit être inférieure à 2 ko</p></li><li class="listitem" style="list-style-type: disc"><p>La longueur d'un <code class="type">tsvector</code> (lexèmes + positions) doit
      être inférieure à 1 Mo</p></li><li class="listitem" style="list-style-type: disc"><p>Le nombre de lexèmes doit être inférieur à
      2<sup>64</sup></p></li><li class="listitem" style="list-style-type: disc"><p>Les valeurs de position dans un <code class="type">tsvector</code> doivent
      être supérieures à 0 et inférieures ou égales à 16383</p></li><li class="listitem" style="list-style-type: disc"><p>La distance de correspondance dans un opérateur
      <code class="type">tsquery</code>
      <code class="literal">&lt;<em class="replaceable"><code>N</code></em>&gt;</code> (FOLLOWED BY) ne
      peut pas dépasser 16384</p></li><li class="listitem" style="list-style-type: disc"><p>Pas plus de 256 positions par lexème</p></li><li class="listitem" style="list-style-type: disc"><p>Le nombre de nœuds (lexèmes + opérateurs) dans un <code class="type">tsquery</code>
      doit être inférieur à 32768</p></li></ul></div><p>
  </p><p>
   Pour comparaison, la documentation de <span class="productname">PostgreSQL</span>
   8.1 contient 10441 mots uniques, un total de 335420 mots, et le mot le plus
   fréquent, <span class="quote">« <span class="quote">postgresql</span> »</span>, est mentionné 6127 fois dans 655
   documents.
  </p><p>
   Un autre exemple  --  les archives de la liste de discussions de
   <span class="productname">PostgreSQL</span> contenaient 910989 mots uniques avec
   57491343 lexèmes dans 461020 messages.
  </p></div>
