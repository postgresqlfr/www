<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>8.6. Type booléen</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="datatype-datetime.html" title="8.5. Types date/heure" /><link rel="next" href="datatype-enum.html" title="8.7. Types énumération" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Type booléen</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datatype-datetime.html" title="8.5. Types date/heure">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datatype.html" title="Chapitre 8. Types de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datatype-enum.html" title="8.7. Types énumération">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">8.5. Types date/heure </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 8.7. Types énumération</td></tr></table></div><div class="sect1" id="DATATYPE-BOOLEAN"><div class="titlepage"><div><div><h2 class="title" style="clear: both">8.6. Type booléen <a href="#DATATYPE-BOOLEAN" class="id_link">#</a></h2></div></div></div><a id="id-1.5.7.14.2" class="indexterm"></a><a id="id-1.5.7.14.3" class="indexterm"></a><a id="id-1.5.7.14.4" class="indexterm"></a><p>
    <span class="productname">PostgreSQL</span> fournit le type <code class="type">boolean</code>
    du standard <acronym class="acronym">SQL</acronym> ; voir <a class="xref" href="datatype-boolean.html#DATATYPE-BOOLEAN-TABLE" title="Tableau 8.19. Type de données booléen">Tableau 8.19</a>.
    Ce type dispose de plusieurs états :<span class="quote">« <span class="quote">true</span> »</span> (vrai),
    <span class="quote">« <span class="quote">false</span> »</span> (faux) et un troisième état, <span class="quote">« <span class="quote">unknown</span> »</span>
    (inconnu), qui est représenté par la valeur <acronym class="acronym">SQL</acronym> NULL.
   </p><div class="table" id="DATATYPE-BOOLEAN-TABLE"><p class="title"><strong>Tableau 8.19. Type de données booléen</strong></p><div class="table-contents"><table class="table" summary="Type de données booléen" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Nom</th><th>Taille du stockage</th><th>Description</th></tr></thead><tbody><tr><td><code class="type">boolean</code></td><td>1 octet</td><td>état vrai ou faux</td></tr></tbody></table></div></div><br class="table-break" /><p>
    Les constantes booléennes peuvent être représentées dans les requêtes SQL
    avec les mots clés SQL <code class="literal">TRUE</code>, <code class="literal">FALSE</code>
    et <code class="literal">NULL</code>.
   </p><p>
    La fonction en entrée pour le type <code class="type">boolean</code> accepte ces
    représentations, sous forme de chaîne de caractères, pour l'état
    <span class="quote">« <span class="quote">true</span> »</span> :
    </p><table border="0" summary="Simple list" class="simplelist"><tr><td><code class="literal">true</code></td></tr><tr><td><code class="literal">yes</code></td></tr><tr><td><code class="literal">on</code></td></tr><tr><td><code class="literal">1</code></td></tr></table><p>
    et ces représentations pour l'état <span class="quote">« <span class="quote">false</span> »</span> :
    </p><table border="0" summary="Simple list" class="simplelist"><tr><td><code class="literal">false</code></td></tr><tr><td><code class="literal">no</code></td></tr><tr><td><code class="literal">off</code></td></tr><tr><td><code class="literal">0</code></td></tr></table><p>
    Les préfixes uniques de ces chaînes sont aussi acceptés, par exemple
    <code class="literal">t</code> ou <code class="literal">n</code>. Les espaces avant ou après,
    ainsi que la casse, sont ignorés.
   </p><p>
    La fonction en sortie pour le <code class="type">boolean</code> renvoie toujours soit
    <code class="literal">t</code> soit <code class="literal">f</code>, comme indiqué dans <a class="xref" href="datatype-boolean.html#DATATYPE-BOOLEAN-EXAMPLE" title="Exemple 8.2. Utilisation du type boolean.">Exemple 8.2</a>.
   </p><div class="example" id="DATATYPE-BOOLEAN-EXAMPLE"><p class="title"><strong>Exemple 8.2. Utilisation du type <code class="type">boolean</code>.</strong></p><div class="example-contents"><pre class="programlisting">CREATE TABLE test1 (a boolean, b text);
INSERT INTO test1 VALUES (TRUE, 'sic est');
INSERT INTO test1 VALUES (FALSE, 'non est');
SELECT * FROM test1;
 a |    b
---+---------
 t | sic est
 f | non est

SELECT * FROM test1 WHERE a;
 a |    b
---+---------
 t | sic est</pre></div></div><br class="example-break" /><p>
    Les mots clés <code class="literal">TRUE</code> et <code class="literal">FALSE</code> sont la
    méthode préférée (compatible <acronym class="acronym">SQL</acronym>) pour l'écriture des
    constantes booléennes dans les requêtes SQL. Cependant, vous pouvez aussi
    utiliser les représentations sous forme de chaîne de caractères en suivant
    la syntaxe générique décrite dans <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-CONSTANTS-GENERIC" title="4.1.2.7. Constantes d'autres types">Section 4.1.2.7</a>, par exemple
    <code class="literal">'yes'::boolean</code>.
   </p><p>
    Notez que l'analyseur comprend automatiquement que <code class="literal">TRUE</code>
    et <code class="literal">FALSE</code> sont du type <code class="type">boolean</code>, mais ce
    n'est pas le cas pour <code class="literal">NULL</code> car il peut avoir tout type.
    Donc, dans certains contextes, vous devrez convertir explicitement
    <code class="literal">NULL</code> vers le type <code class="type">boolean</code>, par exemple
    <code class="literal">NULL::boolean</code>. À l'inverse, la conversion peut être
    omise d'une valeur booléenne représentée sous la forme d'une chaîne de
    caractères dans les contextes où l'analyseur peut déduire que la constante
    doit être de type <code class="type">boolean</code>.
   </p></div></div></body></html>