<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>11.4. Index et ORDER BY</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="indexes-multicolumn.html" title="11.3. Index multicolonnes" /><link rel="next" href="indexes-bitmap-scans.html" title="11.5. Combiner des index multiples" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Index et <code class="literal">ORDER BY</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="indexes-multicolumn.html" title="11.3. Index multicolonnes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="indexes.html" title="Chapitre 11. Index">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="indexes-bitmap-scans.html" title="11.5. Combiner des index multiples">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">11.3. Index multicolonnes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 11.5. Combiner des index multiples</td></tr></table></div><div class="sect1" id="INDEXES-ORDERING"><div class="titlepage"><div><div><h2 class="title" style="clear: both">11.4. Index et <code class="literal">ORDER BY</code> <a href="#INDEXES-ORDERING" class="id_link">#</a></h2></div></div></div><a id="id-1.5.10.7.2" class="indexterm"></a><p>
   Au-delà du simple fait de trouver les lignes à renvoyer à une requête, un index
   peut les renvoyer dans un ordre spécifique. Cela permet de résoudre une
   clause <code class="literal">ORDER BY</code> sans
   étape de tri séparée. De tous les types d'index actuellement supportés par
   <span class="productname">PostgreSQL</span>, seuls les B-tree peuvent produire une
   sortie triée  --  les autres types d'index renvoient les lignes
   correspondantes dans un ordre imprécis, dépendant de l'implantation.
  </p><p>
   Le planificateur répond à une clause <code class="literal">ORDER BY</code>
   soit en parcourant un index disponible qui correspond à la
   clause, soit en parcourant la table dans l'ordre physique et en réalisant
   un tri explicite. Pour une requête qui nécessite de parcourir une fraction
   importante de la table, le tri explicite est probablement plus rapide que
   le parcours d'un index, car il nécessite moins d'entrées/sorties disque, du
   fait de son accès séquentiel. Les index sont plus utiles lorsqu'il s'agit
   de ne récupérer que
   quelques lignes. <code class="literal">ORDER BY</code>
   combiné à <code class="literal">LIMIT</code> <em class="replaceable"><code>n</code></em> est un cas
   spécial très important :
   un tri explicite doit traiter toutes les données pour identifier les
   <em class="replaceable"><code>n</code></em> premières lignes, mais s'il y a un index
   qui correspond à l'<code class="literal">ORDER BY</code>, alors les
   <em class="replaceable"><code>n</code></em> premières lignes peuvent être récupérées directement
   sans qu'il soit nécessaire de parcourir les autres.
  </p><p>
   Par défaut, les index B-tree stockent leurs entrées dans l'ordre ascendant,
   valeurs NULL en dernier (le TID de la table est traité comme une colonne de
   départage pour les entrées qui, sans quoi, seraient identiques). Cela signifie
   que le parcours avant d'un index sur une colonne <code class="literal">x</code>
   produit une sortie satisfaisant <code class="literal">ORDER BY x</code> (ou en plus
   verbeux <code class="literal">ORDER BY x ASC NULLS LAST</code>). L'index peut aussi
   être parcouru en arrière, produisant ainsi une sortie satisfaisant un
   <code class="literal">ORDER BY x DESC</code> (ou en plus verbeux <code class="literal">ORDER BY x
   DESC NULLS FIRST</code>, car <code class="literal">NULLS FIRST</code> est la valeur
   par défaut pour un <code class="literal">ORDER BY DESC</code>).
  </p><p>
   L'ordre d'un index B-tree peut être défini à la création par l'inclusion des options
   <code class="literal">ASC</code>, <code class="literal">DESC</code>, <code class="literal">NULLS FIRST</code>,
   et/ou <code class="literal">NULLS LAST</code> lors de la création de l'index ; par
   exemple :
</p><pre class="programlisting">
CREATE INDEX test2_info_nulls_low ON test2 (info NULLS FIRST);
CREATE INDEX test3_desc_index ON test3 (id DESC NULLS LAST);
   </pre><p>
   Un index stocké en ordre ascendant avec les valeurs NULL en premier peut
   satisfaire soit <code class="literal">ORDER BY x ASC NULLS FIRST</code>, soit
   <code class="literal">ORDER BY x DESC NULLS LAST</code> selon la direction du
   parcours.
  </p><p>
   On peut s'interroger sur l'intérêt de proposer quatre options, alors que
   deux options associées à la possibilité d'un parcours inverse semblent
   suffire à couvrir toutes les
   variantes d'<code class="literal">ORDER BY</code>. Dans les index monocolonnes,
   les options sont en effet redondantes, mais pour un index à plusieurs colonnes,
   elles sont utiles. Si l'on considère un index à deux colonnes
   <code class="literal">(x, y)</code>, il peut satisfaire une clause <code class="literal">ORDER
    BY x, y</code> sur un parcours avant, ou
   <code class="literal">ORDER BY x DESC, y DESC</code> sur un parcours inverse.
   Mais il se peut que l'application utilise fréquemment
   <code class="literal">ORDER BY x ASC, y DESC</code>. Il n'y a pas moyen d'obtenir cet
   ordre à partir d'un index plus simple, mais c'est possible si l'index est défini
   comme <code class="literal">(x ASC, y DESC)</code> or <code class="literal">(x DESC, y
    ASC)</code>.
  </p><p>
   Les index d'ordre différent de celui par défaut sont visiblement une
   fonctionnalité très spécialisée, mais ils peuvent parfois être à l'origine
   d'accélérations spectaculaires des performances sur certaines requêtes.
   L'intérêt de maintenir un tel index dépend
   de la fréquence des requêtes qui nécessitent un tri particulier.
  </p></div></div></body></html>