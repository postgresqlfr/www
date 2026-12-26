<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.8. btree_gin -- classes d'opérateurs GIN avec un comportement de type B-tree</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="bloom.html" title="F.7. bloom -- méthode d'accès aux index pour des filtres bloom" /><link rel="next" href="btree-gist.html" title="F.9. btree_gist -- classes d'opérateurs GiST pour un comportement de type B-tree" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">btree_gin  --  classes d'opérateurs GIN avec un comportement de type
  B-tree</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="bloom.html" title="F.7. bloom  --  méthode d'accès aux index pour des filtres bloom">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="btree-gist.html" title="F.9. btree_gist  --  classes d'opérateurs GiST pour un comportement de type&#10;  B-tree">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.7. bloom  --  méthode d'accès aux index pour des filtres bloom </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.9. btree_gist  --  classes d'opérateurs GiST pour un comportement de type
  B-tree</td></tr></table></div><div class="sect1" id="BTREE-GIN"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.8. btree_gin  --  classes d'opérateurs GIN avec un comportement de type
  B-tree <a href="#BTREE-GIN" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="btree-gin.html#BTREE-GIN-EXAMPLE-USAGE">F.8.1. Exemple d'utilisation</a></span></dt><dt><span class="sect2"><a href="btree-gin.html#BTREE-GIN-AUTHORS">F.8.2. Auteurs</a></span></dt></dl></div><a id="id-1.11.7.19.2" class="indexterm"></a><p>
  <code class="filename">btree_gin</code> fournit des classes d'opérateurs
  GIN qui codent un comportement équivalent à un B-tree pour les types
  <code class="type">int2</code>, <code class="type">int4</code>, <code class="type">int8</code>, <code class="type">float4</code>,
  <code class="type">float8</code>, <code class="type">timestamp with time zone</code>,
  <code class="type">timestamp without time zone</code>, <code class="type">time with time zone</code>,
  <code class="type">time without time zone</code>, <code class="type">date</code>, <code class="type">interval</code>,
  <code class="type">oid</code>, <code class="type">money</code>, <code class="type">"char"</code>,
  <code class="type">varchar</code>, <code class="type">text</code>, <code class="type">bytea</code>, <code class="type">bit</code>,
  <code class="type">varbit</code>, <code class="type">macaddr</code>, <code class="type">macaddr8</code>,
  <code class="type">inet</code>, <code class="type">cidr</code>, <code class="type">uuid</code>, <code class="type">name</code>,
  <code class="type">bool</code>, <code class="type">bpchar</code> et tous les types <code class="type">enum</code>.
 </p><p>
  En général, ces classes d'opérateurs ne sont pas plus rapides que
  les méthodes standard d'indexation B-tree équivalentes, et il leur manque
  une fonctionnalité majeure du code B-tree standard : la capacité à forcer
  l'unicité. Toutefois, elles sont utiles pour tester GIN et comme base pour
  développer d'autres classes d'opérateurs GIN. Par ailleurs, pour des requêtes
  qui testent à la fois une colonne indexable via GIN et une colonne indexable
  par B-tree, il peut être plus efficace de créer un index GIN multi-colonnes
  qui utilise l'une de ces classes d'opérateurs que de créer deux index séparés
  qui devront être combinés par une opération de bitmap ET.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p><div class="sect2" id="BTREE-GIN-EXAMPLE-USAGE"><div class="titlepage"><div><div><h3 class="title">F.8.1. Exemple d'utilisation <a href="#BTREE-GIN-EXAMPLE-USAGE" class="id_link">#</a></h3></div></div></div><pre class="programlisting">
CREATE TABLE test (a int4);
-- crée l'index
CREATE INDEX testidx ON test USING GIN (a);
-- requête
SELECT * FROM test WHERE a &lt; 10;
  </pre></div><div class="sect2" id="BTREE-GIN-AUTHORS"><div class="titlepage"><div><div><h3 class="title">F.8.2. Auteurs <a href="#BTREE-GIN-AUTHORS" class="id_link">#</a></h3></div></div></div><p>
   Teodor Sigaev (<code class="email">&lt;<a class="email" href="mailto:teodor@stack.net">teodor@stack.net</a>&gt;</code>) et Oleg Bartunov
   (<code class="email">&lt;<a class="email" href="mailto:oleg@sai.msu.su">oleg@sai.msu.su</a>&gt;</code>). Voir <a class="ulink" href="http://www.sai.msu.su/~megera/oddmuse/index.cgi/Gin" target="_top">http://www.sai.msu.su/~megera/oddmuse/index.cgi/Gin</a> pour plus
   d'informations.
  </p></div></div></div></body></html>