<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.9. btree_gist -- classes d'opérateurs GiST pour un comportement de type B-tree</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="btree-gin.html" title="F.8. btree_gin -- classes d'opérateurs GIN avec un comportement de type B-tree" /><link rel="next" href="citext.html" title="F.10. citext -- un type chaîne de caractères insensible à la casse" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">btree_gist  --  classes d'opérateurs GiST pour un comportement de type
  B-tree</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="btree-gin.html" title="F.8. btree_gin  --  classes d'opérateurs GIN avec un comportement de type&#10;  B-tree">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="citext.html" title="F.10. citext  --  un type chaîne de caractères insensible à la casse">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.8. btree_gin  --  classes d'opérateurs GIN avec un comportement de type
  B-tree </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.10. citext  --  un type chaîne de caractères insensible à la casse</td></tr></table></div><div class="sect1" id="BTREE-GIST"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.9. btree_gist  --  classes d'opérateurs GiST pour un comportement de type
  B-tree <a href="#BTREE-GIST" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="btree-gist.html#BTREE-GIST-EXAMPLE-USAGE">F.9.1. Exemple d'utilisation</a></span></dt><dt><span class="sect2"><a href="btree-gist.html#BTREE-GIST-AUTHORS">F.9.2. Auteurs</a></span></dt></dl></div><a id="id-1.11.7.20.2" class="indexterm"></a><p>
  <code class="filename">btree_gist</code> fournit des classes d'opérateurs
  GiST qui codent un comportement équivalent à celui du B-tree pour les
  types de données
  <code class="type">int2</code>, <code class="type">int4</code>, <code class="type">int8</code>, <code class="type">float4</code>,
  <code class="type">float8</code>, <code class="type">numeric</code>, <code class="type">timestamp with time
   zone</code>,
  <code class="type">timestamp without time zone</code>, <code class="type">time with time zone</code>,
  <code class="type">time without time zone</code>, <code class="type">date</code>, <code class="type">interval</code>,
  <code class="type">oid</code>, <code class="type">money</code>, <code class="type">char</code>,
  <code class="type">varchar</code>, <code class="type">text</code>, <code class="type">bytea</code>, <code class="type">bit</code>,
  <code class="type">varbit</code>, <code class="type">macaddr</code>, <code class="type">macaddr8</code>, <code class="type">inet</code>,
  <code class="type">cidr</code>, <code class="type">uuid</code>, <code class="type">bool</code> et tous les types <code class="type">enum</code>.
 </p><p>
  En règle générale, ces classes d'opérateurs ne sont pas plus performantes
  que les méthodes standard d'indexage équivalentes du B-tree. Et il
  leur manque une fonctionnalité majeure : la possibilité d'assurer
  l'unicité. Néanmoins, elles fournissent d'autres fonctionnalités qui ne sont
  pas disponibles avec un index B-tree, comme décrit ci-dessous. De plus, ces
  classes d'opérateurs sont utiles quand un index GiST multi-colonnes est
  nécessaire, quand certaines colonnes sont d'un type de données seulement
  indexable avec GiST. Enfin, ces classes d'opérateurs sont utiles pour tester
  GiST et comme base de développement pour d'autres classes d'opérateurs GiST.
 </p><p>
  En plus des opérateurs de recherche B-tree typiques, <code class="filename">btree_gist</code>
  fournit aussi un support pour <code class="literal">&lt;&gt;</code> (<span class="quote">« <span class="quote">non
   égale</span> »</span>). C'est utile en combinaison avec une
  <a class="link" href="sql-createtable.html#SQL-CREATETABLE-EXCLUDE">contrainte d'exclusion</a>, comme
  décrit ci-dessous.
 </p><p>
  De plus, pour les types de données disposant d'une métrique naturelle pour la
  distance, <code class="filename">btree_gist</code> définit un opérateur de distance,
  <code class="literal">&lt;-&gt;</code>, et fournit un support par index GiST pour les
  recherches du type voisin-le-plus-proche en utilisant cet opérateur. Les
  opérateurs de distance sont fournis pour
  <code class="type">int2</code>, <code class="type">int4</code>, <code class="type">int8</code>, <code class="type">float4</code>,
  <code class="type">float8</code>, <code class="type">timestamp with time zone</code>,
  <code class="type">timestamp without time zone</code>,
  <code class="type">time without time zone</code>, <code class="type">date</code>, <code class="type">interval</code>,
  <code class="type">oid</code> et <code class="type">money</code>.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p><div class="sect2" id="BTREE-GIST-EXAMPLE-USAGE"><div class="titlepage"><div><div><h3 class="title">F.9.1. Exemple d'utilisation <a href="#BTREE-GIST-EXAMPLE-USAGE" class="id_link">#</a></h3></div></div></div><p>
   Exemple simple d'utilisation de <code class="literal">btree_gist</code> au lieu
   d'un index <code class="literal">btree</code> :
  </p><pre class="programlisting">
CREATE TABLE test (a int4);
-- création de l'index
CREATE INDEX testidx ON test USING GIST (a);
-- requête
SELECT * FROM test WHERE a &lt; 10;
-- recherche du plus proche voisin: trouver les dix entrées les plus
-- proches de "42"
SELECT *, a &amp;lt;-&amp;gt; 42 AS dist FROM test ORDER BY a &amp;lt;-&amp;gt; 42 LIMIT 10;
</pre><p>
   Utiliser une <a class="link" href="sql-createtable.html#SQL-CREATETABLE-EXCLUDE">contrainte
   d'exclusion</a> pour imposer qu'une cage dans un zoo
   ne contienne qu'un seul type d'animal :
  </p><pre class="programlisting">
=&amp;gt; CREATE TABLE zoo (
  cage   INTEGER,
  animal TEXT,
  EXCLUDE USING GIST (cage WITH =, animal WITH &amp;lt;&amp;gt;)
);

=&amp;gt; INSERT INTO zoo VALUES(123, 'zebra');
INSERT 0 1
=&amp;gt; INSERT INTO zoo VALUES(123, 'zebra');
INSERT 0 1
=&amp;gt; INSERT INTO zoo VALUES(123, 'lion');
ERROR:  conflicting key value violates exclusion constraint "zoo_cage_animal_excl"
DETAIL:  Key (cage, animal)=(123, lion) conflicts with existing key (cage, animal)=(123, zebra).
=&amp;gt; INSERT INTO zoo VALUES(124, 'lion');
INSERT 0 1
</pre></div><div class="sect2" id="BTREE-GIST-AUTHORS"><div class="titlepage"><div><div><h3 class="title">F.9.2. Auteurs <a href="#BTREE-GIST-AUTHORS" class="id_link">#</a></h3></div></div></div><p>
   Teodor Sigaev (<code class="email">&lt;<a class="email" href="mailto:teodor@stack.net">teodor@stack.net</a>&gt;</code>), Oleg Bartunov
   (<code class="email">&lt;<a class="email" href="mailto:oleg@sai.msu.su">oleg@sai.msu.su</a>&gt;</code>), Janko Richter
   (<code class="email">&lt;<a class="email" href="mailto:jankorichter@yahoo.de">jankorichter@yahoo.de</a>&gt;</code>) et Paul Jungwirth
   (<code class="email">&lt;<a class="email" href="mailto:pj@illuminatedcomputing.com">pj@illuminatedcomputing.com</a>&gt;</code>). Voir le <a class="ulink" href="http://www.sai.msu.su/~megera/postgres/gist" target="_top">site sur GiST</a>
   pour plus d'informations.
  </p></div></div></div></body></html>