---
title: "10.6. Colonnes de sortie du SELECT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="typeconv.html">Conversion de types</a></span> » <span class="breadcrumb-node">Colonnes de sortie du <code class="literal">SELECT</code></span><div class="supported-versions">Supported Versions: <a href="../18/typeconv-select.html">18</a> / <strong>17</strong> / <a href="../16/typeconv-select.html">16</a> / <a href="../15/typeconv-select.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="typeconv-union-case.html" title="10.5. Constructions UNION, CASE et&#10;constructions relatives">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="typeconv.html" title="Chapitre 10. Conversion de types">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="indexes.html" title="Chapitre 11. Index">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">10.5. Constructions <code class="literal">UNION</code>, <code class="literal">CASE</code> et
constructions relatives </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 11. Index</td></tr></table></div></div>

## 10\.6\. Colonnes de sortie du <code class="literal">SELECT</code> { id="TYPECONV-SELECT" }

<div class="pgContent"><a id="id-1.5.9.11.2" class="indexterm"></a><p>
Les règles des sections précédentes auront pour résultat
d'assigner les types de données autres que <code class="type">unknown</code> à toutes
les expressions dans la requête SQL, à l'exception des littéraux de type
non spécifié apparaissant en tant que colonne de sortie dans une commande
<code class="command">SELECT</code>. Par exemple, dans :

</p><pre class="screen">
SELECT 'Hello World';
</pre><p>

rien ne permet d'identifier quel devrait être le type du litteral chaîne
de caractères. Dans ce cas, <span class="productname">PostgreSQL</span> résoudra
le type du littéral en type <code class="type">text</code>.
</p><p>
Lorsque le <code class="command">SELECT</code> fait partie d'une construction
<code class="literal">UNION</code> (ou <code class="literal">INTERSECT</code>
<code class="literal">EXCEPT</code>) ou lorsqu'il apparaît dans un
<code class="command">INSERT ... SELECT</code>, cette règle n'est pas appliquée,
car les règles des sections précédentes ont priorité. Le type d'un littéral
au type non spécifié peut être choisi d'après l'autre partie
d'un <code class="literal">UNION</code> dans le premier cas, ou d'après la colonne
de destination dans le second cas.
</p><p>
Dans ce but, les listes <code class="literal">RETURNING</code> sont traitées de la
même manière que les retours de <code class="command">SELECT</code>.
</p><div class="note"><h3 class="title">Note</h3><p>
 Avant la version 10 de <span class="productname">PostgreSQL</span>, cette règle
 n'existait pas, et les littéraux aux types non spécifiés dans la sortie d'un
 <code class="command">SELECT</code> étaient de type <code class="type">unknown</code>. Suite à plusieurs
 conséquences néfastes, ce comportement a été modifié.
</p></div></div>
