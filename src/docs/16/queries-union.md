<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>7.4. Combiner des requêtes (UNION, INTERSECT, EXCEPT)</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="queries-select-lists.html" title="7.3. Listes de sélection" /><link rel="next" href="queries-order.html" title="7.5. Tri des lignes (ORDER BY)" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="queries.html">Requêtes</a></span> » <span class="breadcrumb-node">Combiner des requêtes (<code class="literal">UNION</code>,
   <code class="literal">INTERSECT</code>, <code class="literal">EXCEPT</code>)</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="queries-select-lists.html" title="7.3. Listes de sélection">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="queries.html" title="Chapitre 7. Requêtes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="queries-order.html" title="7.5. Tri des lignes (ORDER BY)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">7.3. Listes de sélection </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 7.5. Tri des lignes (<code class="literal">ORDER BY</code>)</td></tr></table></div><div class="sect1" id="QUERIES-UNION"><div class="titlepage"><div><div><h2 class="title" style="clear: both">7.4. Combiner des requêtes (<code class="literal">UNION</code>,
   <code class="literal">INTERSECT</code>, <code class="literal">EXCEPT</code>) <a href="#QUERIES-UNION" class="id_link">#</a></h2></div></div></div><a id="id-1.5.6.8.2" class="indexterm"></a><a id="id-1.5.6.8.3" class="indexterm"></a><a id="id-1.5.6.8.4" class="indexterm"></a><a id="id-1.5.6.8.5" class="indexterm"></a><a id="id-1.5.6.8.6" class="indexterm"></a><a id="id-1.5.6.8.7" class="indexterm"></a><a id="id-1.5.6.8.8" class="indexterm"></a><p>
   Les résultats de deux requêtes peuvent être combinés en utilisant les
   opérations d'ensemble : union, intersection et différence. La syntaxe
   est
</p><pre class="synopsis"><em class="replaceable"><code>requete1</code></em> UNION [<span class="optional">ALL</span>] <em class="replaceable"><code>requete2</code></em>
<em class="replaceable"><code>requete1</code></em> INTERSECT [<span class="optional">ALL</span>] <em class="replaceable"><code>requete2</code></em>
<em class="replaceable"><code>requete1</code></em> EXCEPT [<span class="optional">ALL</span>] <em class="replaceable"><code>requete2</code></em></pre><p>
   où <em class="replaceable"><code>requete1</code></em> et
   <em class="replaceable"><code>requete2</code></em> sont les requêtes pouvant utiliser
   toutes les fonctionnalités discutées ici.
  </p><p>
   <code class="literal">UNION</code> ajoute effectivement le résultat de
   <em class="replaceable"><code>requete2</code></em> au résultat de
   <em class="replaceable"><code>requete1</code></em> (bien qu'il n'y ait pas de garantie
   qu'il s'agisse de l'ordre dans lequel les lignes sont réellement renvoyées). De
   plus, il élimine les lignes dupliquées du résultat, de la même façon que
   <code class="literal">DISTINCT</code>, sauf si <code class="literal">UNION ALL</code> est utilisée.
  </p><p>
   <code class="literal">INTERSECT</code> renvoie toutes les lignes qui sont à la fois dans le
   résultat de <em class="replaceable"><code>requete1</code></em> et dans le résultat de
   <em class="replaceable"><code>requete2</code></em>. Les lignes dupliquées sont éliminées
   sauf si <code class="literal">INTERSECT ALL</code> est utilisé.
  </p><p>
   <code class="literal">EXCEPT</code> renvoie toutes les lignes qui sont dans le résultat de
   <em class="replaceable"><code>requete1</code></em> mais pas dans le résultat de
   <em class="replaceable"><code>requete2</code></em> (ceci est quelquefois appelé la
   <em class="firstterm">différence</em> entre deux requêtes). De nouveau, les lignes
   dupliquées sont éliminées sauf si <code class="literal">EXCEPT ALL</code> est utilisé.
  </p><p>
   Pour calculer l'union, l'intersection ou la différence de deux requêtes, les
   deux requêtes doivent être <span class="quote">« <span class="quote">compatibles pour une union</span> »</span>, ce qui
   signifie qu'elles doivent renvoyer le même nombre de colonnes et que les
   colonnes correspondantes doivent avoir des types de données compatibles,
   comme décrit dans la <a class="xref" href="typeconv-union-case.html" title="10.5. Constructions UNION, CASE et constructions relatives">Section 10.5</a>.
  </p><p>
   Les opérations sur les ensembles peuvent être combinées, par exemple :
</p><pre class="synopsis">
<em class="replaceable"><code>requete1</code></em> UNION <em class="replaceable"><code>requete2</code></em> EXCEPT <em class="replaceable"><code>requete3</code></em>
</pre><p>
   qui est équivalent à :
</p><pre class="synopsis">
(<em class="replaceable"><code>requete1</code></em> UNION <em class="replaceable"><code>requete2</code></em>) EXCEPT <em class="replaceable"><code>requete3</code></em>
</pre><p>
   Comme indiqué ici, vous pouvez utiliser les parenthèses pour contrôler
   l'ordre d'évaluation. Sans les parenthèses, <code class="literal">UNION</code> et
   <code class="literal">EXCEPT</code> font une association de gauche à droite, mais
   <code class="literal">INTERSECT</code> a une priorité plus forte que ces deux
   opérateurs. De ce fait :
</p><pre class="synopsis">
<em class="replaceable"><code>requete1</code></em> UNION <em class="replaceable"><code>requete2</code></em> INTERSECT <em class="replaceable"><code>requete3</code></em>
</pre><p>
   signifie
</p><pre class="synopsis">
<em class="replaceable"><code>requete1</code></em> UNION (<em class="replaceable"><code>requete2</code></em> INTERSECT <em class="replaceable"><code>requete3</code></em>)
</pre><p>
   Vous pouvez aussi entourer une <em class="replaceable"><code>requête</code></em>
   individuelle avec des parenthèses. C'est important si la
   <em class="replaceable"><code>requête</code></em> a besoin d'utiliser une des clauses
   discutées dans les sections suivantes, telles que
   <code class="literal">LIMIT</code>. Sans les parenthèses, vous obtiendrez soit une
   erreur de syntaxe soit une interprétation de cette clausse comme
   s'appliquant à la sortie de l'opération ensembliste plutôt que sur une de
   ses entrées. Par exemple :
</p><pre class="synopsis">
SELECT a FROM b UNION SELECT x FROM y LIMIT 10
</pre><p>
   est acceptée, mais signifie :
</p><pre class="synopsis">
(SELECT a FROM b UNION SELECT x FROM y) LIMIT 10
</pre><p>
   et non pas :
</p><pre class="synopsis">
SELECT a FROM b UNION (SELECT x FROM y LIMIT 10)
</pre><p>
  </p></div></div></body></html>