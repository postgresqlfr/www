<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>44.2. Fonctions et arguments PL/Tcl</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="pltcl-overview.html" title="44.1. Aperçu" /><link rel="next" href="pltcl-data.html" title="44.3. Valeurs des données avec PL/Tcl" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Fonctions et arguments PL/Tcl</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl-overview.html" title="44.1. Aperçu">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pltcl-data.html" title="44.3. Valeurs des données avec PL/Tcl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">44.1. Aperçu </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 44.3. Valeurs des données avec PL/Tcl</td></tr></table></div><div class="sect1" id="PLTCL-FUNCTIONS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">44.2. Fonctions et arguments PL/Tcl <a href="#PLTCL-FUNCTIONS" class="id_link">#</a></h2></div></div></div><p>
   Pour créer une fonction dans le langage <span class="application">PL/Tcl</span>, utilisez
   la syntaxe standard de <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a> :

   </p><pre class="programlisting">CREATE FUNCTION <em class="replaceable"><code>nom_fonction</code></em> (<em class="replaceable"><code>types_arguments</code></em>) RETURNS
<em class="replaceable"><code>type_en_retour</code></em> AS $$
    # corps de la fonction PL/Tcl
$$ LANGUAGE pltcl;
   </pre><p>

   <span class="application">PL/TclU</span> est identique sauf que le langage doit être
   <code class="literal">pltclu</code>.
  </p><p>
   Le corps de la fonction est simplement un bout de script Tcl.  Quand la
   fonction est appelée, les valeurs d'argument sont passées au script Tcl
   comme des variables nommées <code class="literal">1</code>...
   <code class="literal"><em class="replaceable"><code>n</code></em></code>.  Le résultat est retournée
   depuis le code Tcl de la manière habituelle, avec un ordre
   <code class="literal">return</code>. Pour une procédure, la valeur de retour du code
   Tcl est ignorée.
  </p><p>
   Par exemple, une fonction renvoyant le plus grand de deux valeurs entières
   pourrait être définie ainsi :

   </p><pre class="programlisting">CREATE FUNCTION tcl_max(integer, integer) RETURNS integer AS $$
    if {$1 &gt; $2} {return $1}
    return $2
$$ LANGUAGE pltcl STRICT;
   </pre><p>

   Notez la clause <code class="literal">STRICT</code> qui nous permet d'éviter de penser aux
   valeurs NULL en entrées : si une valeur NULL est passée, la
   fonction ne sera pas appelée du tout mais renverra automatiquement un
   résultat nul.
  </p><p>
   Dans une fonction non stricte, si la valeur réelle d'un argument est
   NULL, la variable <code class="literal">$<em class="replaceable"><code>n</code></em></code>
   correspondante sera initialisée avec une chaîne vide. Pour détecter si un
   argument particulier est NULL, utilisez la fonction <code class="literal">argisnull</code>.
   Par exemple, supposez que nous voulons <code class="function">tcl_max</code> avec un
   argument NULL et un non NULL pour renvoyer l'argument non NULL plutôt que
   NULL :

   </p><pre class="programlisting">CREATE FUNCTION tcl_max(integer, integer) RETURNS integer AS $$
    if {[argisnull 1]} {
        if {[argisnull 2]} { return_null }
        return $2
    }
    if {[argisnull 2]} { return $1 }
    if {$1 &gt; $2} {return $1}
    return $2
$$ LANGUAGE pltcl;
   </pre><p>
  </p><p>
   Comme indiqué ci-dessus, pour renvoyer une valeur NULL à partir d'une
   fonction PL/Tcl, exécutez <code class="literal">return_null</code>. Ceci
   peut être fait que la fonction soit stricte ou non.
  </p><p>
   Les arguments de type composé sont passés à la fonction comme des
   tableaux Tcl. Les noms des éléments du tableau sont les noms d'attribut du
   type composite. Si un attribut dans la ligne passée a la valeur NULL, il
   n'apparaîtra pas dans le tableau. Voici un exemple :

   </p><pre class="programlisting">CREATE TABLE employe (
    nom text,
    salaire integer,
    age integer
);

CREATE FUNCTION surpaye(employe) RETURNS boolean AS $$
    if {200000.0 &lt; $1(salaire)} {
        return "t"
    }
    if {$1(age) &lt; 30 &amp;&amp; 100000.0 &lt; $1(salaire)} {
        return "t"
    }
    return "f"
$$ LANGUAGE pltcl;
   </pre><p>
  </p><p>
   Les fonctions PL/Tcl peuvent également retourner des résultats de type
   composite.  Pour cela, le code Tcl doit retourner une liste de paires nom
   de colonnes / valeurs correspondant au type de résultat attendu.  Tout nom
   de colonne omis de la liste sera retourné comme NULL, et une erreur est
   levée s'il y a un nom de colonne inattendu.  Voici un exemple :

   </p><pre class="programlisting">
CREATE FUNCTION square_cube(in int, out squared int, out cubed int) AS $$
    return [list squared [expr {$1 * $1}] cubed [expr {$1 * $1 * $1}]]
$$ LANGUAGE pltcl;
   </pre><p>
  </p><p>
   Les arguments en sortie des procédures sont renvoyées de la même façon.
   Par exemple :

   </p><pre class="programlisting">
CREATE PROCEDURE tcl_triple(INOUT a integer, INOUT b integer) AS $$
    return [list a [expr {$1 * 3}] b [expr {$2 * 3}]]
$$ LANGUAGE pltcl;

CALL tcl_triple(5, 10);
   </pre><p>
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    La liste résultat peut être faite à partir d'une représentation de
    tableau du tuple désiré avec la commande Tcl <code class="literal">array
     get</code>.  Par exemple:

    </p><pre class="programlisting">
CREATE FUNCTION raise_pay(employee, delta int) RETURNS employee AS $$
    set 1(salary) [expr {$1(salary) + $2}]
    return [array get 1]
$$ LANGUAGE pltcl;
    </pre><p>
   </p></div><p>
   Les fonctions PL/Tcl peuvent retourner des ensembles.  Pour cela, le code
   Tcl devrait appeler <code class="function">return_next</code> une fois par ligne à
   être retournée, passant soit la valeur appropriée quand un type scalaire
   est retourné, soit une liste de paires de nom de colonne / valeur quand un
   type composite est retourné.  Voici un exemple retournant un type scalaire
   :

   </p><pre class="programlisting">
CREATE FUNCTION sequence(int, int) RETURNS SETOF int AS $$
    for {set i $1} {$i &lt; $2} {incr i} {
        return_next $i
    }
$$ LANGUAGE pltcl;
   </pre><p>

   et voici un exemple retournant un type composite :

   </p><pre class="programlisting">
CREATE FUNCTION table_of_squares(int, int) RETURNS TABLE (x int, x2 int) AS $$
    for {set i $1} {$i &lt; $2} {incr i} {
        return_next [list x $i x2 [expr {$i * $i}]]
    }
$$ LANGUAGE pltcl;
   </pre><p>
  </p></div></div></body></html>