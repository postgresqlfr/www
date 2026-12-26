<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>11.10. Classes et familles d'opérateurs</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="indexes-index-only-scans.html" title="11.9. Parcours d'index seul et index couvrants" /><link rel="next" href="indexes-collations.html" title="11.11. Index et collationnements" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Classes et familles d'opérateurs</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="indexes-index-only-scans.html" title="11.9. Parcours d'index seul et index couvrants">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="indexes.html" title="Chapitre 11. Index">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="indexes-collations.html" title="11.11. Index et collationnements">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">11.9. Parcours d'index seul et index couvrants </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 11.11. Index et collationnements</td></tr></table></div><div class="sect1" id="INDEXES-OPCLASS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">11.10. Classes et familles d'opérateurs <a href="#INDEXES-OPCLASS" class="id_link">#</a></h2></div></div></div><a id="id-1.5.10.13.2" class="indexterm"></a><a id="id-1.5.10.13.3" class="indexterm"></a><p>
  Une définition d'index peut indiquer une <em class="firstterm">classe
   d'opérateurs</em> pour chaque colonne de l'index.
  </p><pre class="synopsis">CREATE INDEX <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>table</code></em> (<em class="replaceable"><code>colonne</code></em> <em class="replaceable"><code>classe_operateur</code></em> [ ( <em class="replaceable"><code>options classe opérateur</code></em> ) ] [<span class="optional"><em class="replaceable"><code>options de tri</code></em></span>] [<span class="optional">, ...</span>]);</pre><p>

   La classe d'opérateurs identifie les opérateurs que l'index doit utiliser
   sur cette colonne. Par exemple, un index B-tree sur une colonne de type
   <code class="type">int4</code> utilise la classe <code class="literal">int4_ops</code>.
   Cette classe d'opérateurs comprend des fonctions de comparaison pour les
   valeurs de type <code class="type">int4</code>.
   En pratique, la classe d'opérateurs par défaut pour le type de données de la
   colonne est généralement suffisante. Les classes d'opérateurs sont utiles pour
   certains types de données, pour lesquels il peut y avoir plus d'un
   comportement utile de l'index.
   Par exemple, une donnée de type nombre complexe peut être classée
   par sa valeur absolue, ou par sa partie entière.
   Cela peut s'obtenir en définissant deux classes d'opérateurs pour ce
   type de données et en sélectionnant la bonne classe à la création de l'index.
   La classe d'opérateurs détermine l'ordre de tri basique (qui peut ensuite
   être modifié en ajoutant des options de tri comme
   <code class="literal">COLLATE</code>, <code class="literal">ASC</code>/<code class="literal">DESC</code> et/ou
   <code class="literal">NULLS FIRST</code>/<code class="literal">NULLS LAST</code>).
  </p><p>
   Il y a quelques classes d'opérateurs en plus des classes par défaut :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Les classes d'opérateurs <code class="literal">text_pattern_ops</code>,
      <code class="literal">varchar_pattern_ops</code> et
      <code class="literal">bpchar_pattern_ops</code> supportent les index B-tree sur
      les types <code class="type">text</code>, <code class="type">varchar</code> et <code class="type">char</code>,
      respectivement. À la différence des classes d'opérateurs par défaut,
      les valeurs sont comparées strictement caractère par caractère plutôt
      que suivant les règles de tri spécifiques à la localisation.
      Cela rend ces index utilisables pour des requêtes qui effectuent des
      recherches sur des motifs (<code class="literal">LIKE</code> ou des expressions
      régulières POSIX) quand la base de données n'utilise pas la locale standard
      <span class="quote">« <span class="quote">C</span> »</span>.
      Par exemple, on peut indexer une colonne <code class="type">varchar</code>
      comme ceci :
</p><pre class="programlisting">CREATE INDEX test_index ON test_table (col varchar_pattern_ops);</pre><p>
      Il faut créer un index avec la classe d'opérateurs par
      défaut pour que les requêtes qui utilisent une comparaison <code class="literal">&lt;</code>,
      <code class="literal">&lt;=</code>, <code class="literal">&gt;</code> ou <code class="literal">&gt;=</code>
      ordinaire utilisent un index. De telles requêtes ne peuvent pas utiliser
      les classes d'opérateurs
      <code class="literal"><em class="replaceable"><code>xxx</code></em>_pattern_ops</code>.
      Néanmoins, des comparaisons d'égalité ordinaires peuvent utiliser ces
      classes d'opérateurs. Il est possible de créer plusieurs index sur la
      même colonne avec différentes classes d'opérateurs.
      Si la locale C est utilisée, les classes
      d'opérateurs <code class="literal"><em class="replaceable"><code>xxx</code></em>_pattern_ops</code>
      ne sont pas nécessaires, car un index avec une classe d'opérateurs
      par défaut est utilisable pour
      les requêtes de correspondance de modèles dans la locale C.
     </p></li></ul></div><p>
  </p><p>
    Les requêtes suivantes montrent les classes d'opérateurs prédéfinies :

</p><pre class="programlisting">SELECT am.amname AS index_method,
       opc.opcname AS opclass_name,
       opc.opcintype::regtype AS indexed_type,
       opc.opcdefault AS is_default
    FROM pg_am am, pg_opclass opc
    WHERE opc.opcmethod = am.oid
    ORDER BY index_method, opclass_name;</pre><p>

  </p><p>
   Une classe d'opérateurs n'est qu'un sous-ensemble d'une structure plus
   large appelée <em class="firstterm">famille d'opérateurs</em>. Dans les cas où
   plusieurs types de données ont des comportements similaires, il est
   fréquemment utile de définir des opérateurs identiques pour plusieurs types de
   données et d'autoriser leur utilisation avec des index. Pour cela, les
   classes d'opérateurs de chacun de ces types doivent être groupés dans la
   même famille d'opérateurs. Les opérateurs intertypes sont membres de la
   famille, mais ne sont pas associés avec une seule classe de la famille.
  </p><p>
    Cette version étendue de la requête précédente montre la famille d'opérateurs
    à laquelle appartient chaque classe d'opérateurs :
</p><pre class="programlisting">
SELECT am.amname AS index_method,
       opc.opcname AS opclass_name,
       opf.opfname AS opfamily_name,
       opc.opcintype::regtype AS indexed_type,
       opc.opcdefault AS is_default
    FROM pg_am am, pg_opclass opc, pg_opfamily opf
    WHERE opc.opcmethod = am.oid AND
          opc.opcfamily = opf.oid
    ORDER BY index_method, opclass_name;
  </pre><p>
 </p><p>
  Cette requête affiche toutes les familles d'opérateurs définies et tous les
  opérateurs inclus dans chaque famille :
  </p><pre class="programlisting">
SELECT am.amname AS index_method,
       opf.opfname AS opfamily_name,
       amop.amopopr::regoperator AS opfamily_operator
    FROM pg_am am, pg_opfamily opf, pg_amop amop
    WHERE opf.opfmethod = am.oid AND
          amop.amopfamily = opf.oid
    ORDER BY index_method, opfamily_name, opfamily_operator;
  </pre><p>
 </p><div class="tip"><h3 class="title">Astuce</h3><p>
   <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a> dispose des méta-commandes
   <code class="command">\dAc</code>, <code class="command">\dAf</code> et
   <code class="command">\dAo</code>, qui fournissent des versions un peu plus
   sophistiquées de ces requêtes.
  </p></div></div></div></body></html>