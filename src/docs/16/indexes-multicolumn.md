<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>11.3. Index multicolonnes</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="indexes-types.html" title="11.2. Types d'index" /><link rel="next" href="indexes-ordering.html" title="11.4. Index et ORDER BY" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Index multicolonnes</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="indexes-types.html" title="11.2. Types d'index">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="indexes.html" title="Chapitre 11. Index">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="indexes-ordering.html" title="11.4. Index et ORDER BY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">11.2. Types d'index </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 11.4. Index et <code class="literal">ORDER BY</code></td></tr></table></div><div class="sect1" id="INDEXES-MULTICOLUMN"><div class="titlepage"><div><div><h2 class="title" style="clear: both">11.3. Index multicolonnes <a href="#INDEXES-MULTICOLUMN" class="id_link">#</a></h2></div></div></div><a id="id-1.5.10.6.2" class="indexterm"></a><p>
   Un index peut porter sur plusieurs colonnes d'une table. Soit, par exemple,
   une table de la forme :
   </p><pre class="programlisting">CREATE TABLE test2 (
  majeur int,
  mineur int,
  nom varchar
);</pre><p>
   (cas d'un utilisateur gardant son répertoire
   <code class="filename">/dev</code> dans une base de données...)
   et que des requêtes comme :
</p><pre class="programlisting">SELECT nom FROM test2 WHERE majeur = <em class="replaceable"><code>constante</code></em> AND mineur = <em class="replaceable"><code>constante</code></em>;</pre><p>
   sont fréquemment exécutées. Il peut alors être souhaitable de définir un
   index qui porte sur les deux colonnes
   <code class="structfield">majeur</code> et
   <code class="structfield">mineur</code>. Ainsi :
</p><pre class="programlisting">CREATE INDEX test2_mm_idx ON test2 (majeur, mineur);</pre><p>
  </p><p>
   Actuellement, seuls les types d'index B-tree, GiST, GIN et BRIN supportent
   les index multicolonnes. Qu'il puisse y avoir plusieurs colonnes clés est
   indépendant de si les colonnes <code class="literal">INCLUDE</code> peuvent être
   ajoutées à l'index. Les index peuvent avoir jusqu'à 32 colonnes en
   incluant les colonnes <code class="literal">INCLUDE</code>. Cette limite peut être
   modifiée à la compilation de <span class="productname">PostgreSQL</span>. Voir
   le fichier <code class="filename">pg_config_manual.h</code>.
  </p><p>
   Un index B-tree multicolonne peut être utilisé avec des conditions de
   requêtes impliquant un sous-ensemble quelconque de colonnes de l'index.
   L'index est toutefois plus efficace lorsqu'il y a des contraintes sur les
   premières colonnes (celles de gauche).
   La règle exacte est la suivante : les
   contraintes d'égalité sur les premières colonnes, et toute contrainte
   d'inégalité sur la première colonne qui ne possède pas de contrainte d'égalité
   sont utilisées pour limiter la partie parcourue de l'index. Les contraintes
   sur les colonnes à droite de ces colonnes sont vérifiées dans l'index, et
   limitent ainsi les visites de la table, mais elles ne réduisent pas la partie
   de l'index à parcourir.
  </p><p>
   Par exemple, avec un index sur
   <code class="literal">(a, b, c)</code> et une condition de requête <code class="literal">WHERE a =
   5 AND b &gt;= 42 AND c &lt; 77</code>, l'index est parcouru à partir de
   la première entrée pour laquelle <code class="literal">a</code> = 5 et <code class="literal">b</code> = 42 jusqu'à la
   dernière entrée pour laquelle <code class="literal">a</code> = 5. Les entrées de l'index avec
   <code class="literal">c</code> &gt;= 77 sont sautées, mais elles sont toujours
   parcourues. En principe, cet index peut être utilisé pour les requêtes
   qui ont des contraintes sur <code class="literal">b</code> et/ou <code class="literal">c</code> sans contrainte
   sur <code class="literal">a</code>  --  mais l'index entier doit être parcouru, donc, dans
   la plupart des cas, le planificateur préfère un parcours séquentiel de la
   table à l'utilisation de l'index.
  </p><p>
   Un index GiST multicolonne peut être utilisé avec des conditions de
   requête qui impliquent un sous-ensemble quelconque de colonnes de l'index. Les
   conditions sur des colonnes supplémentaires restreignent les entrées renvoyées
   par l'index, mais la condition sur la première colonne est la plus importante
   pour déterminer la part de l'index parcourue. Un index GiST est
   relativement inefficace si sa première colonne n'a que quelques valeurs
   distinctes, même s'il y a beaucoup de valeurs distinctes dans les colonnes
   supplémentaires.
  </p><p>
   Un index multicolonne GIN peut être utilisé avec des conditions de requête
   qui impliquent tout sous-ensemble des colonnes de l'index. Contrairement à
   B-tree ou GiST, la qualité de la recherche dans l'index est identique quelles que
   soient les colonnes de l'index que la requête utilise.
  </p><p>
   Un index BRIN multicolonne peut être utilisé avec des conditions dans la
   requête qui impliquent tout sous-ensemble de colonnes dans l'index. Comme
   GIN et contrairement à B-tree ou GiST, l'efficacité de la recherche par
   l'index est la même quelles que soient les colonnes utilisées dans les conditions
   de la requête. La seule raison d'avoir plusieurs index BRIN au lieu d'un
   index BRIN multicolonne sur une table est d'avoir un paramétrage de
   stockage <code class="literal">pages_per_range</code> différent.
  </p><p>
   Chaque colonne doit évidemment être utilisée avec des opérateurs appropriés
   au type de l'index ; les clauses qui impliquent d'autres opérateurs ne
   sont pas prises en compte.
  </p><p>
   Il est préférable d'utiliser les index multicolonnes avec parcimonie. Dans la
   plupart des cas, un index sur une seule colonne est suffisant et préserve
   espace et temps. Les index de plus de trois colonnes risquent fort
   d'être inefficaces, sauf si l'utilisation de cette table est extrêmement
   stylisée. Voir aussi la <a class="xref" href="indexes-bitmap-scans.html" title="11.5. Combiner des index multiples">Section 11.5</a> et
   <a class="xref" href="indexes-index-only-scans.html" title="11.9. Parcours d'index seul et index couvrants">Section 11.9</a> pour les
   discussions sur les mérites des différentes configurations d'index.
  </p></div></div></body></html>