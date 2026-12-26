<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>38.6. Surcharge des fonctions</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="xfunc-sql.html" title="38.5. Fonctions en langage de requêtes (SQL)" /><link rel="next" href="xfunc-volatility.html" title="38.7. Catégories de volatilité des fonctions" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Surcharge des fonctions</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="xfunc-sql.html" title="38.5. Fonctions en langage de requêtes (SQL)">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="extend.html" title="Chapitre 38. Étendre SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="xfunc-volatility.html" title="38.7. Catégories de volatilité des fonctions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">38.5. Fonctions en langage de requêtes (<acronym class="acronym">SQL</acronym>) </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.7. Catégories de volatilité des fonctions</td></tr></table></div><div class="sect1" id="XFUNC-OVERLOAD"><div class="titlepage"><div><div><h2 class="title" style="clear: both">38.6. Surcharge des fonctions <a href="#XFUNC-OVERLOAD" class="id_link">#</a></h2></div></div></div><a id="id-1.8.3.9.2" class="indexterm"></a><p>
     Plusieurs fonctions peuvent être définies avec le même nom SQL à condition
     que les arguments soient différents. En d'autres termes, les noms de
     fonction peuvent être <em class="firstterm">surchargés</em>. Que vous l'utilisiez
     ou non, cette possibilité implique des précautions au niveau de la
     sécurité lors de l'appel de fonctions dans les bases de données où
     certains utilisateurs ne font pas confiance aux autres utilisateurs ;
     voir <a class="xref" href="typeconv-func.html" title="10.3. Fonctions">Section 10.3</a>. Quand une
     requête est exécutée, le serveur déterminera la fonction à appeler à
     partir des types de données des arguments et du nombre d'arguments. La
     surcharge peut aussi être utilisée pour simuler des fonctions avec un
     nombre variable d'arguments jusqu'à un nombre maximum fini.
    </p><p>
     Lors de la création d'une famille de fonctions surchargées, vous devriez
     être attentif à ne pas créer d'ambiguïtés. Par exemple, avec les
     fonctions :
     </p><pre class="programlisting">CREATE FUNCTION test(int, real) RETURNS ...
CREATE FUNCTION test(smallint, double precision) RETURNS ...</pre><p>
      Savoir quelle fonction sera appelée avec une entrée triviale comme
      <code class="literal">test(1, 1.5)</code> n'est pas immédiatement clair. Les
      règles de résolution actuellement implémentées sont décrites dans le
      <a class="xref" href="typeconv.html" title="Chapitre 10. Conversion de types">Chapitre 10</a> mais il est déconseillé de concevoir un
      système qui serait basé subtilement sur ce comportement.
      </p><p>
        Une fonction qui prend un seul argument d'un type composite devrait
        généralement ne pas avoir le même nom que tout attribut (champ) de
        ce type. Rappelez-vous que <code class="literal"><em class="replaceable"><code>attribut</code></em>(<em class="replaceable"><code>table</code></em>)</code> est
        considéré comme équivalent à <code class="literal"><em class="replaceable"><code>table</code></em>.<em class="replaceable"><code>attribut</code></em></code>. Dans
        le cas où il existe une ambiguïté entre une fonction sur un type
        composite et sur un attribut d'un type composite, l'attribut sera
        toujours utilisé. Il est possible de contourner ce choix en
        qualifiant le nom de la fonction avec celui du schéma (c'est-à-dire
        <code class="literal"><em class="replaceable"><code>schema</code></em>.<em class="replaceable"><code>fonction</code></em>(<em class="replaceable"><code>table</code></em>)</code>)
        mais il est préférable d'éviter le problème en ne choisissant aucun nom
        conflictuel.
      </p><p>
       Un autre conflit possible se trouve entre les fonctions variadic et les
       autres. En fait, il est possible de créer à la fois
       <code class="literal">foo(numeric)</code> et <code class="literal">foo(VARIADIC numeric[])</code>.
       Dans ce cas, il n'est pas simple de savoir lequel sera sélectionné lors
       d'un appel avec un seul argument numérique, par exemple
       <code class="literal">foo(10.1)</code>. La règle est que la fonction apparaissant
       plus tôt dans le chemin des schémas est utilisé. De même, si les deux
       fonctions sont dans le même schéma, la non variadic est préféré.
      </p><p>
        Lors de la surcharge de fonctions en langage C, il existe une
        contrainte supplémentaire : le nom C de chaque fonction dans la
        famille des fonctions surchargées doit être différent des noms C de
        toutes les autres fonctions, soit internes soit chargées dynamiquement
        Si cette règle est violée, le comportement n'est pas portable. Vous
        pourriez obtenir une erreur de l'éditeur de lien ou une des fonctions
        sera appelée (habituellement l'interne). L'autre forme de clause
        <code class="literal">AS</code> pour la commande SQL <code class="command">CREATE
        FUNCTION</code> découple le nom de la fonction SQL à partir du
        nom de la fonction dans le code source C. Par exemple :
</p><pre class="programlisting">CREATE FUNCTION test(int) RETURNS int
    AS '<em class="replaceable"><code>filename</code></em>', 'test_1arg'
LANGUAGE C;
CREATE FUNCTION test(int, int) RETURNS int
    AS '<em class="replaceable"><code>filename</code></em>', 'test_2arg'
LANGUAGE C;
     </pre><p>
     Les noms des fonctions C reflètent ici une des nombreuses conventions
     possibles.
    </p></div></div></body></html>