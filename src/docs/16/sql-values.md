<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>VALUES</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-vacuum.html" title="VACUUM" /><link rel="next" href="reference-client.html" title="Applications client de PostgreSQL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">VALUES</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-vacuum.html" title="VACUUM">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="reference-client.html" title="Applications client de PostgreSQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">VACUUM </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Applications client de PostgreSQL</td></tr></table></div><div class="refentry" id="SQL-VALUES"><div class="titlepage"></div><a id="id-1.9.3.185.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">VALUES</span></h2><p>VALUES — calcule un ensemble de lignes</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
VALUES ( <em class="replaceable"><code>expression</code></em> [, ...] ) [, ...]
    [ ORDER BY <em class="replaceable"><code>expression_de_tri</code></em> [ ASC | DESC | USING <em class="replaceable"><code>operateur</code></em> ] [, ...] ]
    [ LIMIT { <em class="replaceable"><code>nombre</code></em> | ALL } ]
    [ OFFSET <em class="replaceable"><code>debut</code></em> ] [ ROW | ROWS ] ]
    [ FETCH { FIRST | NEXT } [ <em class="replaceable"><code>nombre</code></em> ] { ROW | ROWS } ONLY ]
  </pre></div><div class="refsect1" id="id-1.9.3.185.5"><h2>Description</h2><p>
   <code class="command">VALUES</code> calcule une valeur de ligne ou un ensemble de
   valeurs de lignes spécifiées par des expressions. C'est généralement
   utilisé pour générer une <span class="quote">« <span class="quote">table statique</span> »</span> à l'intérieur d'une
   commande plus large mais elle peut aussi être utilisée séparément.
  </p><p>
   Quand plus d'une ligne est indiquée, toutes les lignes doivent avoir le même
   nombre d'éléments. Les types de données des colonnes de la table résultante
   sont déterminés en combinant les types explicites et les types inférés des
   expressions apparaissant dans cette colonne, en utilisant les mêmes règles
   que pour l'<code class="literal">UNION</code> (voir <a class="xref" href="typeconv-union-case.html" title="10.5. Constructions UNION, CASE et constructions relatives">Section 10.5</a>).
  </p><p>
   À l'intérieur de grosses commandes, <code class="command">VALUES</code> est autorisé
   au niveau de la syntaxe partout où la commande <code class="command">SELECT</code>
   l'est. Comme la grammaire traite cette commande comme un
   <code class="command">SELECT</code>, il est possible d'utiliser les clauses
   <code class="literal">ORDER BY</code>, <code class="literal">LIMIT</code> (ou de façon
   équivalente <code class="literal">FETCH FIRST</code>) et
   <code class="literal">OFFSET</code> avec une commande <code class="command">VALUES</code>.
  </p></div><div class="refsect1" id="id-1.9.3.185.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>expression</code></em></span></dt><dd><p>
      Une constante ou une expression à calculer et à insérer à l'emplacement
      indiqué dans la table résultante (ensemble de lignes). Dans une liste
      <code class="command">VALUES</code> apparaissant en haut d'une commande
      <code class="command">INSERT</code>, une
      <em class="replaceable"><code>expression</code></em> peut être remplacée
      par <code class="literal">DEFAULT</code> pour demander l'insertion de la valeur par
      défaut de la colonne de destination. <code class="literal">DEFAULT</code> ne peut
      pas être utilisé quand <code class="command">VALUES</code> apparaît dans d'autres
      contextes.
     </p></dd><dt><span class="term"><em class="replaceable"><code>expression_de_tri</code></em></span></dt><dd><p>
      Une expression ou un entier indiquant comment trier les lignes de
      résultat. Cette expression peut faire référence aux colonnes de
      <code class="command">VALUES</code> en tant que <code class="literal">column1</code>,
      <code class="literal">column2</code>, etc. Pour plus de détails, voir
      <a class="xref" href="sql-select.html#SQL-ORDERBY" title="Clause ORDER BY">Clause ORDER BY</a> dans la documentation <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>operateur</code></em></span></dt><dd><p>
      Un opérateur de tri. Pour plus de détails, voir
      <a class="xref" href="sql-select.html#SQL-ORDERBY" title="Clause ORDER BY">Clause ORDER BY</a> dans la documentation <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nombre</code></em></span></dt><dd><p>
      Le nombre maximum de lignes à renvoyer. Pour plus de détails, voir
      <a class="xref" href="sql-select.html#SQL-LIMIT" title="Clause LIMIT">Clause LIMIT</a> dans la documentation <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>debut</code></em></span></dt><dd><p>
      Le nombre de lignes à échapper avant de commencer à renvoyer des lignes.
      Pour plus de détails,
      <a class="xref" href="sql-select.html#SQL-LIMIT" title="Clause LIMIT">Clause LIMIT</a> dans la documentation <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.185.7"><h2>Notes</h2><p>
   Évitez les listes <code class="command">VALUES</code> comprenant un très grand nombre
   de lignes car vous pourriez rencontrer des problèmes comme un manque de
   mémoire et/ou des performances pauvres. Un <code class="command">VALUES</code>
   apparaissant dans un <code class="command">INSERT</code> est un cas spécial (parce que
   le type des colonnes est trouvé à partir de la table cible du
   <code class="command">INSERT</code> et n'a donc pas besoin d'être deviné en parcourant
   la liste <code class="command">VALUES</code>), du coup il peut gérer des listes plus
   importantes que dans d'autres contextes.
  </p></div><div class="refsect1" id="id-1.9.3.185.8"><h2>Exemples</h2><p>
   Une simple commande <code class="command">VALUES</code> :

   </p><pre class="programlisting">
VALUES (1, 'un'), (2, 'deux'), (3, 'trois');
   </pre><p>

   Ceci renverra une table statique comprenant deux colonnes et trois lignes.
   En fait, c'est équivalent à :

   </p><pre class="programlisting">
SELECT 1 AS column1, 'un' AS column2
UNION ALL
SELECT 2, 'deux'
UNION ALL
SELECT 3, 'trois';
   </pre><p>

  </p><p>
   Plus généralement, <code class="command">VALUES</code> est utilisé dans une commande
   SQL plus importante. L'utilisation la plus fréquente est dans un
   <code class="command">INSERT</code> :

   </p><pre class="programlisting">
INSERT INTO films (code, titee, did, date_prod, genre)
    VALUES ('T_601', 'Yojimbo', 106, '1961-06-16', 'Drame');
   </pre><p>
  </p><p>
   Dans le contexte de la commande <code class="command">INSERT</code>, les entrées
   d'une liste <code class="command">VALUES</code> peuvent être
   <code class="literal">DEFAULT</code> pour indiquer que la valeur par défaut de la
   colonne ciblée doit être utilisée :

   </p><pre class="programlisting">
INSERT INTO films VALUES
    ('UA502', 'Bananas', 105, DEFAULT, 'Comédie', '82 minutes'),
    ('T_601', 'Yojimbo', 106, DEFAULT, 'Drame', DEFAULT);
   </pre><p>
  </p><p>
   <code class="command">VALUES</code> peut aussi être utilisé là où un
   sous-<code class="command">SELECT</code> peut être écrit, par exemple dans une clause
   <code class="literal">FROM</code> :

   </p><pre class="programlisting">
SELECT f.*
  FROM films f, (VALUES('MGM', 'Horreur'), ('UA', 'Sci-Fi')) AS t (studio, genre)
  WHERE f.studio = t.studio AND f.genre = t.genre;

UPDATE employes SET salaire = salaire * v.augmentation
  FROM (VALUES(1, 200000, 1.2), (2, 400000, 1.4)) AS v (no_dep, cible, augmentation)
  WHERE employees.no_dep = v.no_dep AND employees.ventes &gt;= v.cible;
   </pre><p>

   Notez qu'une clause <code class="literal">AS</code> est requise quand
   <code class="command">VALUES</code> est utilisé dans une clause <code class="literal">FROM</code>,
   par exemple dans un <code class="command">SELECT</code>. Il n'est pas nécessaire de
   spécifier les noms de toutes les colonnes dans une clause <code class="literal">AS</code>
   c'est une bonne pratique (les noms des colonnes par défaut pour
   <code class="command">VALUES</code> sont <code class="literal">column1</code>,
   <code class="literal">column2</code>, etc dans <span class="productname">PostgreSQL</span>
   mais ces noms pourraient être différents dans d'autres SGBD).
  </p><p>
   Quand <code class="command">VALUES</code> est utilisé dans <code class="command">INSERT</code>,
   les valeurs sont toutes automatiquement converties dans le type de données
   de la colonne destination correspondante. Quand elle est utilisée dans
   d'autres contextes, il pourrait être nécessaire de spécifier le bon type
   de données. Si les entrées sont toutes des constantes litérales entre
   guillemets, convertir la première est suffisante pour déterminer le type
   de toutes :

   </p><pre class="programlisting">
SELECT * FROM machines
WHERE adresse_ip IN (VALUES('192.168.0.1'::inet), ('192.168.0.10'), ('192.168.1.43'));
   </pre><p>
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Pour de simples tests <code class="literal">IN</code>, il est préférable de se baser
    sur des <a class="link" href="functions-comparisons.html#FUNCTIONS-COMPARISONS-IN-SCALAR" title="9.24.1. IN">listes de
     valeurs</a> pour <code class="literal">IN</code> que d'écrire une requête
    <code class="command">VALUES</code> comme indiquée ci-dessus. La méthode des listes
    de valeurs simples requiert moins d'écriture et est souvent plus efficace.
   </p></div></div><div class="refsect1" id="id-1.9.3.185.9"><h2>Compatibilité</h2><p>
   <code class="command">VALUES</code> est conforme au standard SQL. Les clauses
   <code class="literal">LIMIT</code> et <code class="literal">OFFSET</code> sont des extensions
   <span class="productname">PostgreSQL</span> ; voir aussi <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
  </p></div><div class="refsect1" id="id-1.9.3.185.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-insert.html" title="INSERT"><span class="refentrytitle">INSERT</span></a>, <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a></span></div></div></div></body></html>