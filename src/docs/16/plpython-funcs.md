<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>46.1. Fonctions PL/Python</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plpython.html" title="Chapitre 46. PL/Python -- Langage de procédures Python" /><link rel="next" href="plpython-data.html" title="46.2. Valeur des données avec PL/Python" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpython.html">PL/Python  --  Langage de procédures Python</a></span> » <span class="breadcrumb-node">Fonctions PL/Python</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpython.html" title="Chapitre 46. PL/Python  --  Langage de procédures Python">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpython.html" title="Chapitre 46. PL/Python  --  Langage de procédures Python">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpython-data.html" title="46.2. Valeur des données avec PL/Python">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 46. PL/Python  --  Langage de procédures Python </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 46.2. Valeur des données avec PL/Python</td></tr></table></div><div class="sect1" id="PLPYTHON-FUNCS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">46.1. Fonctions PL/Python <a href="#PLPYTHON-FUNCS" class="id_link">#</a></h2></div></div></div><p>
   Les fonctions PL/Python sont déclarées via la syntaxe standard <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a> :
   </p><pre class="programlisting">CREATE FUNCTION <em class="replaceable"><code>nom_fonction</code></em> (<em class="replaceable"><code>liste-arguments</code></em>)
  RETURNS <em class="replaceable"><code>return-type</code></em>
AS $$
  # corps de la fonction PL/Python
$$ LANGUAGE plpython3u;
   </pre><p>
  </p><p>
   Le corps d'une fonction est tout simplement un script Python. Quand la
   fonction est appelée, ses arguments sont passés au script Python comme des
   éléments de la liste <code class="varname">args</code> ; les arguments nommés
   sont en plus passés comme des variables ordinaires. L'utilisation des
   arguments nommés est beaucoup plus lisible.  Le résultat est renvoyé
   par le code Python de la façon habituelle, avec <code class="literal">return</code> ou
   <code class="literal">yield</code> (dans le cas d'une instruction avec un ensemble
   de résultats). Si vous ne fournissez pas une valeur de retour, Python
   renvoie la valeur par défaut <code class="symbol">None</code>.
   <span class="application">PL/Python</span> traduit la valeur <code class="symbol">None</code>
   de Python comme une valeur NULL SQL. Dans une procédure, le résultat d'un
   code Python doit être <code class="symbol">None</code> (typiquement réalisé en
   terminant la procédure sans instruction <code class="literal">return</code> ou en
   utilisant une instruction <code class="literal">return</code> sans argument) ;
   sinon une erreur sera levée.
  </p><p>
   Par exemple, une fonction renvoyant le plus grand de deux entiers peut
   être définie ainsi :

   </p><pre class="programlisting">
CREATE FUNCTION pymax (a integer, b integer)
  RETURNS integer
AS $$
  if a &gt; b:
    return a
  return b
$$ LANGUAGE plpython3u;
   </pre><p>

   Le code Python donné comme corps de la définition de fonction est transformé
   en fonction Python. Par exemple, le code ci-dessus devient :

   </p><pre class="programlisting">def __plpython_procedure_pymax_23456():
  if a &gt; b:
    return a
  return b</pre><p>

   en supposant que 23456 est l'OID affecté à la fonction par
   <span class="productname">PostgreSQL</span>.
  </p><p>
   Les arguments sont définis comme des variables globales. Conséquence subtile
   des règles sur la portée de variables dans Python, il n'est pas possible de
   réaffecter une variable à l'intérieur d'une fonction en conservant son nom,
   sauf si elle est préalablement déclarée comme globale à l'intérieur du bloc.
   Ainsi, l'exemple suivant ne fonctionnera pas :
</p><pre class="programlisting">
CREATE FUNCTION pystrip(x text)
  RETURNS text
AS $$
  x = x.strip()  # error
  return x
$$ LANGUAGE plpython3u;
   </pre><p>
   car affecter la variable <code class="varname">x</code> la transforme en variable
   locale pour ce bloc et que, par conséquent, la variable <code class="varname">x</code>
   de l'expression de droite fait référence à une variable locale
   <code class="varname">x</code> non encore définie, et non pas au paramètre de la
   fonction PL/Python. L'utilisation du mot-clé <code class="literal">global</code> permet
   de résoudre le problème :
   </p><pre class="programlisting">
CREATE FUNCTION pystrip(x text)
  RETURNS text
AS $$
  global x
  x = x.strip()  # ok now
  return x
$$ LANGUAGE plpython3u;
   </pre><p>
   Cependant, il vaut mieux ne pas trop s'appuyer sur ce détail d'implémentation
   de PL/Python. Il est préférable de traiter les paramètres de fonction
   comme étant en lecture seule.
  </p></div></div></body></html>