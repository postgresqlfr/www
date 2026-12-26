<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>10.5. Constructions UNION, CASE et constructions relatives</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="typeconv-query.html" title="10.4. Stockage de valeurs" /><link rel="next" href="typeconv-select.html" title="10.6. Colonnes de sortie du SELECT" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="typeconv.html">Conversion de types</a></span> » <span class="breadcrumb-node">Constructions <code class="literal">UNION</code>, <code class="literal">CASE</code> et
constructions relatives</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="typeconv-query.html" title="10.4. Stockage de valeurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="typeconv.html" title="Chapitre 10. Conversion de types">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="typeconv-select.html" title="10.6. Colonnes de sortie du SELECT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">10.4. Stockage de valeurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 10.6. Colonnes de sortie du <code class="literal">SELECT</code></td></tr></table></div><div class="sect1" id="TYPECONV-UNION-CASE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">10.5. Constructions <code class="literal">UNION</code>, <code class="literal">CASE</code> et
constructions relatives <a href="#TYPECONV-UNION-CASE" class="id_link">#</a></h2></div></div></div><a id="id-1.5.9.10.2" class="indexterm"></a><a id="id-1.5.9.10.3" class="indexterm"></a><a id="id-1.5.9.10.4" class="indexterm"></a><a id="id-1.5.9.10.5" class="indexterm"></a><a id="id-1.5.9.10.6" class="indexterm"></a><a id="id-1.5.9.10.7" class="indexterm"></a><p>
Les constructions SQL avec des <code class="literal">UNION</code> doivent
potentiellement faire correspondre des types différents pour avoir un
ensemble unique dans le résultat.  L'algorithme de résolution est
appliqué séparément à chaque colonne de sortie d'une requête d'union.
Les constructions <code class="literal">INTERSECT</code> et <code class="literal">EXCEPT</code> résolvent
des types différents de la même manière qu'<code class="literal">UNION</code>. Quelques
autres constructions <code class="literal">CASE</code>, <code class="literal">ARRAY</code>,
<code class="function">VALUES</code>, et les fonctions <code class="function">GREATEST</code> et
<code class="function">LEAST</code> utilisent le même
algorithme pour faire correspondre les expressions qui les composent et
sélectionner un type de résultat.
</p><div class="procedure" id="id-1.5.9.10.9"><p class="title"><strong>Résolution des types pour <code class="literal">UNION</code>,
<code class="literal">CASE</code> et les constructions relatives</strong></p><ol class="procedure" type="1"><li class="step"><p>
Si toutes les entrées sont du même type et qu'il ne s'agit pas du type
<code class="type">unknown</code>, résoudre comme étant de ce type.
</p></li><li class="step"><p>
Si un type en entrée est un domaine, le traiter comme le type de base du domaine
pour toutes les étapes suivantes.
  <a href="#ftn.id-1.5.9.10.9.3.1.1" class="footnote"><sup class="footnote" id="id-1.5.9.10.9.3.1.1">[12]</sup></a>
</p></li><li class="step"><p>
Si toutes les entrées sont du type <code class="type">unknown</code>, résoudre comme
étant du type <code class="type">text</code> (le type préféré de la catégorie
chaîne).  Dans le cas contraire, les entrées
<code class="type">unknown</code> seront ignorées pour les règles restantes.
</p></li><li class="step"><p>
Si toutes les entrées non inconnues ne sont pas toutes de la même
catégorie, échouer.
</p></li><li class="step"><p>
Sélectionne le premier type en entrée connu comme le type candidat, puis
considère chaque autre type en entrée connu, de gauche à droite.
  <a href="#ftn.id-1.5.9.10.9.6.1.1" class="footnote"><sup class="footnote" id="id-1.5.9.10.9.6.1.1">[13]</sup></a>
Si le type candidat peut être converti implicitement dans l'autre type, mais
pas vice versa, sélectionne l'autre type comme nouveau type candidat. Puis
continue en considérant les entrées restantes. Si, à tout moment de ce
traitement, un type préféré est sélectionné, s'arrête de considérer les
entrées supplémentaires.
</p></li><li class="step"><p>
Convertir toutes les entrées vers le type candidat final. Échoue s'il n'y a
pas de conversion implicite à partir de l'entrée donnée vers le type candidat.
</p></li></ol></div><p>
Quelques exemples suivent.
</p><div class="example" id="id-1.5.9.10.11"><p class="title"><strong>Exemple 10.10. Résolution de types avec des types sous-spécifiés dans une union</strong></p><div class="example-contents"><p>
</p><pre class="screen">SELECT text 'a' AS "text" UNION SELECT 'b';

 text
------
 a
 b
(2 rows)</pre><p>
Ici, la chaîne de type inconnu <code class="literal">'b'</code> sera convertie
vers le type <code class="type">text</code>.
</p></div></div><br class="example-break" /><div class="example" id="id-1.5.9.10.12"><p class="title"><strong>Exemple 10.11. Résolution de types dans une union simple</strong></p><div class="example-contents"><p>
</p><pre class="screen">SELECT 1.2 AS "numeric" UNION SELECT 1;

 numeric
---------
       1
     1.2
(2 rows)</pre><p>
Le littéral <code class="literal">1.2</code> est du type <code class="type">numeric</code> et la valeur
<code class="literal">1</code>, de type <code class="type">integer</code>, peut
être convertie implicitement vers un type <code class="type">numeric</code>, donc ce
type est utilisé.
</p></div></div><br class="example-break" /><div class="example" id="id-1.5.9.10.13"><p class="title"><strong>Exemple 10.12. Résolution de types dans une union transposée</strong></p><div class="example-contents"><p>
</p><pre class="screen">SELECT 1 AS "real" UNION SELECT CAST('2.2' AS REAL);

 real
------
    1
  2.2
(2 rows)</pre><p>
Dans cet exemple, le type <code class="type">real</code> (réel) ne peut pas être
implicitement converti en <code class="type">integer</code> (entier), mais un
<code class="type">integer</code> peut être implicitement converti en <code class="type">real</code> ; le
résultat de l'union est résolu comme étant un <code class="type">real</code>.
</p></div></div><br class="example-break" /><div class="example" id="id-1.5.9.10.14"><p class="title"><strong>Exemple 10.13. Résolution de type dans une union imbriquée</strong></p><div class="example-contents"><p>
</p><pre class="screen">
SELECT NULL UNION SELECT NULL UNION SELECT 1;

ERROR:  UNION types text and integer cannot be matched
 </pre><p>
 Cet échec survient parce que <span class="productname">PostgreSQL</span> traite
 plusieurs <code class="literal">UNION</code> comme une imbrication d'opérations sous
 forme de paires ; c'est-à-dire que cette entrée est identique à
 </p><pre class="screen">
(SELECT NULL UNION SELECT NULL) UNION SELECT 1;
 </pre><p>
 Le <code class="literal">UNION</code> interne est résolu en émettant le type
 <code class="type">text</code>, suivant les règles données ci-dessus. Puis le
 <code class="literal">UNION</code> externe a en entrée les types <code class="type">text</code> et
 <code class="type">integer</code>, amenant l'erreur observée. Le problème peut être corrigé
 en s'assurant que le <code class="literal">UNION</code> le plus à gauche dispose au
 moins d'une entrée du type résultant désiré.
</p><p>
 Les opérations <code class="literal">INTERSECT</code> et <code class="literal">EXCEPT</code>
 procèdent de la même façon. Néanmoins, les autres constructions décrites dans
 cette section considèrent toutes leurs entrées en une seule étape de
 résolution.
</p></div></div><br class="example-break" /><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.id-1.5.9.10.9.3.1.1" class="footnote"><p><a href="#id-1.5.9.10.9.3.1.1" class="para"><sup class="para">[12] </sup></a>
    Un peu comme le traitement des arguments de type domaine pour les opérateurs
    et les fonctions, ce comportement permet à un type domaine d'être préservé par
    un <code class="literal"> UNION </code> ou toute construction similaire, tant que
    l'utilisateur veille à ce que toutes les entrées soient explicitement ou
    implicitement du type exact. Dans le cas contraire, le type de base du
    domaine sera utilisé.
   </p></div><div id="ftn.id-1.5.9.10.9.6.1.1" class="footnote"><p><a href="#id-1.5.9.10.9.6.1.1" class="para"><sup class="para">[13] </sup></a>
    Pour des raisons historiques, <code class="literal">CASE</code> traite sa clause
    <code class="literal">ELSE</code> (s'il y en a) comme la <span class="quote">« <span class="quote">première</span> »</span>
    entrée, et les clauses <code class="literal">THEN</code> sont considérés après ça.
    Dans tous les autres cas, <span class="quote">« <span class="quote">de gauche à droite</span> »</span> signifie
    l'ordre dans lequel les expressions apparaissent dans le texte de la
    requête.
   </p></div></div></div></div></body></html>