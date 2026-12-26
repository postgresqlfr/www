<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>7.3. Listes de sélection</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="queries-table-expressions.html" title="7.2. Expressions de table" /><link rel="next" href="queries-union.html" title="7.4. Combiner des requêtes (UNION, INTERSECT, EXCEPT)" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="queries.html">Requêtes</a></span> » <span class="breadcrumb-node">Listes de sélection</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="queries-table-expressions.html" title="7.2. Expressions de table">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="queries.html" title="Chapitre 7. Requêtes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="queries-union.html" title="7.4. Combiner des requêtes (UNION,&#10;   INTERSECT, EXCEPT)">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">7.2. Expressions de table </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 7.4. Combiner des requêtes (<code class="literal">UNION</code>,
   <code class="literal">INTERSECT</code>, <code class="literal">EXCEPT</code>)</td></tr></table></div><div class="sect1" id="QUERIES-SELECT-LISTS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">7.3. Listes de sélection <a href="#QUERIES-SELECT-LISTS" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="queries-select-lists.html#QUERIES-SELECT-LIST-ITEMS">7.3.1. Éléments de la liste de sélection</a></span></dt><dt><span class="sect2"><a href="queries-select-lists.html#QUERIES-COLUMN-LABELS">7.3.2. Labels de colonnes</a></span></dt><dt><span class="sect2"><a href="queries-select-lists.html#QUERIES-DISTINCT">7.3.3. <code class="literal">DISTINCT</code></a></span></dt></dl></div><a id="id-1.5.6.7.2" class="indexterm"></a><p>
    Comme montré dans la section précédente, l'expression de table pour la
    commande <code class="command">SELECT</code> construit une table virtuelle intermédiaire
    en combinant les tables, vues, en éliminant les lignes, en groupant, etc. Cette
    table est finalement passée à la réalisation de la <em class="firstterm">liste de
     sélection</em>. Cette liste détermine les <span class="emphasis"><em>colonnes</em></span>
    de la table intermédiaire à afficher.
   </p><div class="sect2" id="QUERIES-SELECT-LIST-ITEMS"><div class="titlepage"><div><div><h3 class="title">7.3.1. Éléments de la liste de sélection <a href="#QUERIES-SELECT-LIST-ITEMS" class="id_link">#</a></h3></div></div></div><a id="id-1.5.6.7.4.2" class="indexterm"></a><p>
     La forme la plus simple de liste de sélection est <code class="literal">*</code>.
     C'est un raccourci pour indiquer toutes les colonnes que l'expression de
     table produit. Sinon, une liste de sélection est une liste d'expressions
     de valeurs séparées par des virgules (comme défini dans la <a class="xref" href="sql-expressions.html" title="4.2. Expressions de valeurs">Section 4.2</a>). Par exemple, cela pourrait être une liste des
     noms de colonnes :
     </p><pre class="programlisting">SELECT a, b, c FROM ...</pre><p>
     Les noms de colonnes <code class="literal">a</code>, <code class="literal">b</code> et <code class="literal">c</code> sont
     soit les noms actuels des colonnes des tables référencées dans la clause
     <code class="literal">FROM</code>, soit les alias qui leur ont été donnés (voir l'explication
     dans <a class="xref" href="queries-table-expressions.html#QUERIES-TABLE-ALIASES" title="7.2.1.2. Alias de table et de colonne">Section 7.2.1.2</a>). L'espace de nom disponible
     dans la liste de sélection est le même que dans la clause <code class="literal">WHERE</code>
     sauf si le regroupement est utilisé, auquel cas c'est le même que dans la
     clause <code class="literal">HAVING</code>.
   </p><p>
    Si plus d'une table a une colonne du même nom, le nom de la table doit
aussi être donné, comme dans :
</p><pre class="programlisting">SELECT tbl1.a, tbl2.a, tbl1.b FROM ...</pre><p>
    En travaillant avec plusieurs tables, il est aussi utile de demander toutes
    les colonnes d'une table particulière :
</p><pre class="programlisting">SELECT tbl1.*, tbl2.a FROM ...</pre><p>
    Voir <a class="xref" href="rowtypes.html#ROWTYPES-USAGE" title="8.16.5. Utiliser des types composites dans les requêtes">Section 8.16.5</a> pour plus d'informations sur la
    syntaxe <em class="replaceable"><code>nom_table</code></em><code class="literal">.*</code>.
   </p><p>
    Si une expression de valeur arbitraire est utilisée dans la liste de
    sélection, il ajoute conceptuellement une nouvelle colonne virtuelle dans la
    table renvoyée. L'expression de valeur est évaluée une fois pour chaque
    ligne avec une substitution des valeurs de lignes avec les références de
    colonnes. Mais les expressions de la liste de sélection n'ont pas à
    référencer les colonnes dans l'expression de la table de la clause
    <code class="literal">FROM</code> ; elles pourraient être des expressions arithmétiques
    constantes, par exemple.
   </p></div><div class="sect2" id="QUERIES-COLUMN-LABELS"><div class="titlepage"><div><div><h3 class="title">7.3.2. Labels de colonnes <a href="#QUERIES-COLUMN-LABELS" class="id_link">#</a></h3></div></div></div><a id="id-1.5.6.7.5.2" class="indexterm"></a><p>
    Les entrées de la liste de sélection peuvent se voir affecter des noms
    pour la suite de l'exécution, peut-être pour référence dans une clause
    <code class="literal">ORDER BY</code> ou pour affichage par l'application cliente.
    Par exemple :
</p><pre class="programlisting">SELECT a AS valeur, b + c AS sum FROM ...</pre><p>
   </p><p>
    Si aucun nom de colonne en sortie n'est spécifié en utilisant
    <code class="literal">AS</code>, le système affecte un nom de colonne par défaut.
    Pour les références de colonne simple, c'est le nom de la colonne
    référencée. Pour les appels de fonction, il s'agit du nom de la fonction.
    Pour les expressions complexes, le système générera un nom générique.
   </p><p>
    Le mot clé <code class="literal">AS</code> est habituellement optionnel mais dans
    certains cas où le nom de la colonne désirée correspond à un mot clé
    <span class="productname">PostgreSQL</span>, vous devez écrire
    <code class="literal">AS</code> ou placer le nom de la colonne entre guillemets
    doubles pour éviter toute ambiguïté.
    (<a class="xref" href="sql-keywords-appendix.html" title="Annexe C. Mots-clés SQL">Annexe C</a> affiche les mots clés qui
    nécessitent que <code class="literal">AS</code> soit utilisé comme label de
    colonne.) Par exemple, <code class="literal">FROM</code> est un de ces mots clés,
    donc ceci ne fonctionnera pas :
</p><pre class="programlisting">
SELECT a, b + c AS somme FROM ...
     </pre><p>
     mais ces deux-là fonctionnent :
     </p><pre class="programlisting">
SELECT a AS from, b + c AS sum FROM ...
SELECT a "from", b + c AS sum FROM ...
     </pre><p>
     Pour mieux vous protéger de possibles ajouts futurs de mots-clés, il est recommandé
     de toujours écrire <code class="literal">AS</code> ou de mettre le nom de colonne de
     sortie entre guillemets.
    </p><div class="note"><h3 class="title">Note</h3><p>
      Le nom des colonnes en sortie est différent ici de ce qui est fait dans la
      clause <code class="literal">FROM</code> (voir la <a class="xref" href="queries-table-expressions.html#QUERIES-TABLE-ALIASES" title="7.2.1.2. Alias de table et de colonne">Section 7.2.1.2</a>).
      Il est possible de renommer deux fois la même colonne, mais le nom affecté
      dans la liste de sélection est celui qui sera passé.
     </p></div></div><div class="sect2" id="QUERIES-DISTINCT"><div class="titlepage"><div><div><h3 class="title">7.3.3. <code class="literal">DISTINCT</code> <a href="#QUERIES-DISTINCT" class="id_link">#</a></h3></div></div></div><a id="id-1.5.6.7.6.2" class="indexterm"></a><a id="id-1.5.6.7.6.3" class="indexterm"></a><a id="id-1.5.6.7.6.4" class="indexterm"></a><p>
     Après le traitement de la liste de sélection, la table résultante pourrait
     être optionnellement sujette à l'élimination des lignes dupliquées. Le mot-clé
     <code class="literal">DISTINCT</code> est écrit directement après
     <code class="literal">SELECT</code> pour spécifier ceci :
     </p><pre class="synopsis">SELECT DISTINCT <em class="replaceable"><code>liste_selection</code></em> ...</pre><p>
    (au lieu de <code class="literal">DISTINCT</code>, le mot-clé <code class="literal">ALL</code> peut être
    utilisé pour spécifier le comportement par défaut, la récupération de
    toutes les lignes).
   </p><a id="id-1.5.6.7.6.6" class="indexterm"></a><p>
    Évidemment, les deux lignes sont considérées distinctes si elles diffèrent
    dans au moins une valeur de colonne. Les valeurs NULL sont considérées
    égales dans cette comparaison.
   </p><p>
    Autrement, une expression arbitraire peut déterminer quelles lignes
    doivent être considérées distinctes :
</p><pre class="synopsis">SELECT DISTINCT ON (<em class="replaceable"><code>expression</code></em> [<span class="optional">, <em class="replaceable"><code>expression</code></em> ...</span>]) <em class="replaceable"><code>liste_selection</code></em> ... </pre><p>
    Ici, <em class="replaceable"><code>expression</code></em> est une expression de valeur
    arbitraire, évaluée pour toutes les lignes. Les lignes dont toutes les
    expressions sont égales sont considérées comme dupliquées et seule la
    première ligne de cet ensemble est conservée dans la sortie. Notez que la
    <span class="quote">« <span class="quote">première ligne</span> »</span> d'un ensemble est non prévisible sauf si la
    requête est triée sur assez de colonnes pour garantir un ordre unique des
    colonnes arrivant dans le filtre <code class="literal">DISTINCT</code> (le traitement de
    <code class="literal">DISTINCT ON</code> parvient après le tri de <code class="literal">ORDER BY</code>).
   </p><p>
    La clause <code class="literal">DISTINCT ON</code> ne fait pas partie du standard SQL et est
    quelques fois considérée comme étant un mauvais style à cause de la nature
    potentiellement indéterminée de ses résultats. Avec l'utilisation judicieuse
    de <code class="literal">GROUP BY</code> et de sous-requêtes dans <code class="literal">FROM</code>, la
    construction peut être évitée, mais elle représente souvent l'alternative la
    plus agréable.
   </p></div></div></div></body></html>