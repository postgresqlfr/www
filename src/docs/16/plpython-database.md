<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>46.6. Accès à la base de données</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plpython-trigger.html" title="46.5. Fonctions de triggers" /><link rel="next" href="plpython-subtransaction.html" title="46.7. Sous-transactions explicites" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpython.html">PL/Python  --  Langage de procédures Python</a></span> » <span class="breadcrumb-node">Accès à la base de données</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpython-trigger.html" title="46.5. Fonctions de triggers">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpython.html" title="Chapitre 46. PL/Python  --  Langage de procédures Python">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpython-subtransaction.html" title="46.7. Sous-transactions explicites">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">46.5. Fonctions de triggers </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 46.7. Sous-transactions explicites</td></tr></table></div><div class="sect1" id="PLPYTHON-DATABASE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">46.6. Accès à la base de données <a href="#PLPYTHON-DATABASE" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plpython-database.html#PLPYTHON-DATABASE-ACCESS-FUNCS">46.6.1. Fonctions d'accès à la base de données</a></span></dt><dt><span class="sect2"><a href="plpython-database.html#PLPYTHON-TRAPPING">46.6.2. Récupérer les erreurs</a></span></dt></dl></div><p>
   Le module du langage PL/Python importe automatiquement un module Python
   appelé <code class="literal">plpy</code>. Les fonctions et constantes de ce module
   vous sont accessibles dans le code Python via
   <code class="literal">plpy.<em class="replaceable"><code>foo</code></em></code>.
  </p><div class="sect2" id="PLPYTHON-DATABASE-ACCESS-FUNCS"><div class="titlepage"><div><div><h3 class="title">46.6.1. Fonctions d'accès à la base de données <a href="#PLPYTHON-DATABASE-ACCESS-FUNCS" class="id_link">#</a></h3></div></div></div><p>
    Le module <code class="literal">plpy</code> fournit plusieurs fonctions pour exécuter
    des commandes sur la base de données :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">plpy.<code class="function">execute</code>(<em class="replaceable"><code>query</code></em> [, <em class="replaceable"><code>limit</code></em>])</code></span></dt><dd><p>
       L'appel à <code class="function">plpy.execute</code> avec une chaîne pour la requête
       et une limite de ligne optionnelle permet d'exécuter la requête et de
       retourner le résultat dans un objet résultant.
      </p><p>
       Si <em class="replaceable"><code>limit</code></em> est indiqué et supérieur à zéro,
       alors <code class="function">plpy.execute</code> récupère au plus
       <em class="replaceable"><code>limit</code></em> lignes, tout comme si la requête
       incluait une clause <code class="literal">LIMIT</code>. Omettre
       <em class="replaceable"><code>limit</code></em> ou le configurer à zéro fait qu'il n'y a
       pas de limite de lignes.
      </p><p>
       L'objet résultant émule une liste ou un objet dictionnaire. L'objet
       résultant peut être accédé par le numéro de ligne et le nom de colonne.
       Par exemple :
       </p><pre class="programlisting">
 rv = plpy.execute("SELECT * FROM my_table", 5)
       </pre><p>
       retourne jusqu'à 5 lignes de <code class="literal">my_table</code>.
       Si <code class="literal">my_table</code> possède une colonne <code class="literal">my_column</code>,
       elle pourra être accédée ainsi :
       </p><pre class="programlisting">
 foo = rv[i]["my_column"]
       </pre><p>
       Le nombre de lignes retournées peut être obtenu en utilisant la
       fonction intégrée <code class="function">len</code>.
      </p><p>
       L'objet résultant contient ces méthodes additionnelles :
       </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal"><code class="function">nrows</code>()</code></span></dt><dd><p>
           Retourne le nombre de lignes traitées par cette commande. Notez que
           cela n'est pas nécessairement identique au nombre de lignes retournées.
           Par exemple, une commande <code class="command">UPDATE</code> fixera cette valeur
           mais ne retournera aucune ligne (sauf si <code class="literal">RETURNING</code>
           est utilisé).
          </p></dd><dt><span class="term"><code class="literal"><code class="function">status</code>()</code></span></dt><dd><p>
           La valeur retournée par <code class="function">SPI_execute()</code>.
          </p></dd><dt><span class="term"><code class="literal"><code class="function">colnames</code>()</code><br /></span><span class="term"><code class="literal"><code class="function">coltypes</code>()</code><br /></span><span class="term"><code class="literal"><code class="function">coltypmods</code>()</code></span></dt><dd><p>
           Retourne respectivement une liste de noms de colonne, une liste de type OID
           de colonne et une liste de type de modifieurs spécifiques à un type
           pour les colonnes.
          </p><p>
           Ces méthodes lèvent une exception quand elles sont appelées sur un
           objet résultant d'une commande n'ayant pas produit d'ensemble de
           résultat, par ex,
           <code class="command">UPDATE</code> sans <code class="literal">RETURNING</code>, ou
           <code class="command">DROP TABLE</code>. Il est cependant normal d'utiliser
           ces méthodes sur un ensemble de résultat ne contenant aucune ligne.
          </p></dd><dt><span class="term"><code class="literal"><code class="function">__str__</code>()</code></span></dt><dd><p>
           La méthode standard <code class="literal">__str__</code> est définie pour qu'il
           soit possible de débugger les résultats de l'exécution d'une requête
           en utilisant <code class="literal">plpy.debug(rv)</code>.
          </p></dd></dl></div><p>
      </p><p>
       L'objet résultant peut être modifié.
      </p><p>
       Notez que l'appel à <code class="literal">plpy.execute</code> provoquera la lecture
       de tout l'ensemble de résultat en mémoire. N'utilisez cette fonction que
       lorsque vous êtes surs que l'ensemble de résultat sera relativement petit.
       Si vous ne voulez pas risquer une utilisation excessive de mémoire pour
       récupérer de gros ensembles, préférez <code class="literal">plpy.cursor</code> à
       <code class="literal">plpy.execute</code>.
      </p></dd><dt><span class="term"><code class="literal">plpy.<code class="function">prepare</code>(<em class="replaceable"><code>query</code></em> [, <em class="replaceable"><code>argtypes</code></em>])</code><br /></span><span class="term"><code class="literal">plpy.<code class="function">execute</code>(<em class="replaceable"><code>plan</code></em> [, <em class="replaceable"><code>arguments</code></em> [, <em class="replaceable"><code>limit</code></em>]])</code></span></dt><dd><p>
       <a id="id-1.8.11.14.3.3.2.3.1.1" class="indexterm"></a>
       <code class="function">plpy.prepare</code> prépare le plan d'exécution pour une requête.
       Il faut l'appeler avec une chaîne contenant la requête et une liste de types
       de paramètres, si vous avez des références à des paramètres dans cette requête.
       Par exemple :
       </p><pre class="programlisting">
plan = plpy.prepare("SELECT last_name FROM my_users WHERE first_name = $1", ["text"])
       </pre><p>
       <code class="literal">text</code> est le type de variable qui sera passé à
       <code class="literal">$1</code>.  Le second paramètre est optionel si vous
       ne voulez pas fournir de paramètre à la requête.
      </p><p>
       Après avoir préparé une requête, il faut utiliser une variante
       de la fonction <code class="function">plpy.execute</code> pour l'exécuter :
       </p><pre class="programlisting">
rv = plpy.execute(plan, ["name"], 5)
       </pre><p>
       Il faut fournir le plan comme premier argument (à la place de la chaîne),
       et une liste de valeurs à substituer dans la requête comme second argument.
       Le deuxième argument est optionnel si la requête n'attend pas de paramètre.
       Le troisième argument est la limite de ligne optionnelle comme auparavant.
      </p><p>
       De manière alternative, vous pouvez appeler la méthode
       <code class="function">execute</code> sur l'objet plan :
       </p><pre class="programlisting">
rv = plan.execute(["name"], 5)
       </pre><p>
      </p><p>
       Les paramètres de requête ainsi que les champs des lignes de résultat
       sont converties entre les types de données de PostgreSQL et de Python
       comme décrit dans  <a class="xref" href="plpython-data.html" title="46.2. Valeur des données avec PL/Python">Section 46.2</a>.
      </p><p>
       Quand un plan est préparé en utilisant le module PL/Python, il est
       automatiquement sauvegardé. Voir la documentation de SPI (<a class="xref" href="spi.html" title="Chapitre 47. Interface de programmation serveur">Chapitre 47</a>)
       pour une description de ce que cela signifie. Afin d'utiliser efficacement
       ces appels de fonction, il faut utiliser un des dictionnaires de stockage
       persistant <code class="literal">SD</code> ou <code class="literal">GD</code> (voir
       <a class="xref" href="plpython-sharing.html" title="46.3. Partage de données">Section 46.3</a>). Par exemple :
       </p><pre class="programlisting">
 CREATE FUNCTION usesavedplan() RETURNS trigger AS $$
    if "plan" in SD:
        plan = SD["plan"]
    else:
        plan = plpy.prepare("SELECT 1")
        SD["plan"] = plan
     # reste de la fonction
 $$ LANGUAGE plpython3u;
       </pre><p>
      </p></dd><dt><span class="term"><code class="literal">plpy.<code class="function">cursor</code>(<em class="replaceable"><code>query</code></em>)</code><br /></span><span class="term"><code class="literal">plpy.<code class="function">cursor</code>(<em class="replaceable"><code>plan</code></em> [, <em class="replaceable"><code>arguments</code></em>])</code></span></dt><dd><p>
       La fonction <code class="literal">plpy.cursor</code> accepte les mêmes arguments
       que <code class="literal">plpy.execute</code> (à l'exception de la limite de lignes)
       et retourne un objet curseur, qui permet de traiter de gros ensembles de
       résultats en plus petits morceaux. Comme avec  <code class="literal">plpy.execute</code>,
       une chaîne de caractère ou un objet plan accompagné d'une liste d'arguments
       peuvent être utilisés, ou la fonction <code class="function">cursor</code> peut
       être appelée comme une méthode de l'objet plan.
      </p><p>
       L'objet curseur fournit une méthode <code class="literal">fetch</code> qui requiert
       en entrée un paramètre entier et retourne un objet résultat. À chaque appel
       de <code class="literal">fetch</code>, l'objet retourné contiendra la prochaine
       série de lignes, mais jamais plus que la valeur passée en paramètre.
       Une fois que toutes les lignes ont été épuisées, <code class="literal">fetch</code>
       se met à retourner des objets résultat vides. Les objets curseurs
       fournissent également une <a class="ulink" href="https://docs.python.org/library/stdtypes.html#iterator-types" target="_top">
        interface d'itérateur</a>, fournissant les lignes une par une jusqu'à épuisement.
       Les données récupérées de cette façon ne sont pas retournées dans des objets
       résultat, mais plutôt dans des dictionnaires, chacun correspondant à une unique
       ligne de résultat.
      </p><p>
       Un exemple montrant deux façons de traiter des données dans une large table est:
       </p><pre class="programlisting">
CREATE FUNCTION count_odd_iterator() RETURNS integer AS $$
odd = 0
for row in plpy.cursor("select num from largetable"):
    if row['num'] % 2:
         odd += 1
return odd
$$ LANGUAGE plpython3u;

CREATE FUNCTION count_odd_fetch(batch_size integer) RETURNS integer AS $$
odd = 0
cursor = plpy.cursor("select num from largetable")
while True:
    rows = cursor.fetch(batch_size)
    if not rows:
        break
    for row in rows:
        if row['num'] % 2:
            odd += 1
return odd
$$ LANGUAGE plpython3u;

CREATE FUNCTION count_odd_prepared() RETURNS integer AS $$
odd = 0
plan = plpy.prepare("select num from largetable where num % $1 &lt;&gt; 0", ["integer"])
rows = list(plpy.cursor(plan, [2]))  # or: = list(plan.cursor([2]))

return len(rows)
$$ LANGUAGE plpython3u;
       </pre><p>
      </p><p>
       Les curseurs sont automatiquement libérés. Mais si vous voulez
       libérer explicitement toutes les ressources retenues par un curseur,
       il faut utiliser la méthode <code class="literal">close</code>.
       Une fois fermé, un curseur ne peut plus être utilisé pour retourner
       des lignes.
      </p><div class="tip"><h3 class="title">Astuce</h3><p>
        Il ne faut pas confondre les objets créés par <code class="literal">plpy.cursor</code>
        avec les curseurs DB-API comme définis par <a class="ulink" href="https://www.python.org/dev/peps/pep-0249/" target="_top">
         la spécification Python Database API</a>. Ils n'ont rien en commun si
        ce n'est le nom.
       </p></div></dd></dl></div></div><div class="sect2" id="PLPYTHON-TRAPPING"><div class="titlepage"><div><div><h3 class="title">46.6.2. Récupérer les erreurs <a href="#PLPYTHON-TRAPPING" class="id_link">#</a></h3></div></div></div><p>
    Les fonctions accédant à la base de données peuvent rencontrer des
    erreurs, qui forceront leur annulation et lèveront une exception.
    <code class="function">plpy.execute</code> et
    <code class="function">plpy.prepare</code> peuvent lancer une instance d'une
    sous-classe de <code class="literal">plpy.SPIError</code>, qui terminera par
    défaut la fonction. Cette erreur peut être gérée comme toutes les
    autres exceptions Python, en utilisant la construction
    <code class="literal">try/except</code>. Par exemple :
    </p><pre class="programlisting">
CREATE FUNCTION essaie_ajout_joe() RETURNS text AS $$
    try:
        plpy.execute("INSERT INTO utilisateurs(nom) VALUES ('joe')")
    except plpy.SPIError:
        return "quelque chose de mal est arrivé"
    else:
        return "Joe ajouté"
$$ LANGUAGE plpython3u;
    </pre><p>
   </p><p>
    La classe réelle de l'exception levée correspond à la condition
    spécifique qui a causé l'erreur. Référez-vous à <a class="xref" href="errcodes-appendix.html#ERRCODES-TABLE" title="Tableau A.1. Codes d'erreur de PostgreSQL">Tableau A.1</a> pour une liste des conditions possibles.
    Le module <code class="literal">plpy.spiexceptions</code> définit une classe
    d'exception pour chaque condition
    <span class="productname">PostgreSQL</span>, dérivant leur noms du nom de
    la condition. Par exemple, <code class="literal">division_by_zero</code>
    devient <code class="literal">DivisionByZero</code>, <code class="literal">unique_violation</code>
    devient <code class="literal">UniqueViolation</code>, <code class="literal">fdw_error</code>
    devient <code class="literal">FdwError</code>, et ainsi de suite. Chacune de
    ces classes d'exception hérite de <code class="literal">SPIError</code>. Cette
    séparation rend plus simple la gestion des erreurs spécifiques. Par
    exemple :
    </p><pre class="programlisting">
CREATE FUNCTION insere_fraction(numerateur int, denominateur int) RETURNS text AS $$
from plpy import spiexceptions
try:
    plan = plpy.prepare("INSERT INTO fractions (frac) VALUES ($1 / $2)", ["int", "int"])
    plpy.execute(plan, [numerateur, denominateur])
except spiexceptions.DivisionByZero:
    return "denominateur doit être différent de zéro"
except spiexceptions.UniqueViolation:
    return "a déjà cette fraction"
except plpy.SPIError as e:
    return "autre erreur, SQLSTATE %s" % e.sqlstate
else:
    return "fraction insérée"
$$ LANGUAGE plpython3u;
    </pre><p>
    Notez que, comme toutes les exceptions du module
    <code class="literal">plpy.spiexceptions</code> héritent de
    <code class="literal">SPIError</code>, une clause <code class="literal">except</code>
    la gérant récupèrera toutes les erreurs d'accès aux bases.
   </p><p>
    Comme alternative à la gestion des différentes conditions d'erreur,
    vous pouvez récupérer l'exception <code class="literal">SPIError</code> et
    déterminer la condition d'erreur spécifique dans le bloc
    <code class="literal">except</code> en recherchant l'attribut
    <code class="literal">sqlstate</code> de l'objet exception. Cet attribut est
    une chaîne contenant le code d'erreur <span class="quote">« <span class="quote">SQLSTATE</span> »</span>. Cette
    approche fournit approximativement la même fonctionnalité.
   </p></div></div></div></body></html>