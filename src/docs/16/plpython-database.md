---
title: "46.6. Accès à la base de données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpython.html">PL/Python  --  Langage de procédures Python</a></span> » <span class="breadcrumb-node">Accès à la base de données</span><div class="supported-versions">Supported Versions: <a href="../18/plpython-database.html">18</a> / <a href="../17/plpython-database.html">17</a> / <strong>16</strong> / <a href="../15/plpython-database.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="plpython-trigger.html" title="46.5. Fonctions de triggers"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 46.5. Fonctions de triggers</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpython.html" title="Chapitre 46. PL/Python  --  Langage de procédures Python"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/plpython-database.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpython-subtransaction.html" title="46.7. Sous-transactions explicites">46.7. Sous-transactions explicites <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 46\.6\. Accès à la base de données { id="PLPYTHON-DATABASE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plpython-database.html#PLPYTHON-DATABASE-ACCESS-FUNCS">46.6.1. Fonctions d'accès à la base de données</a></span></dt><dt><span class="sect2"><a href="plpython-database.html#PLPYTHON-TRAPPING">46.6.2. Récupérer les erreurs</a></span></dt></dl></div><p>
   Le module du langage PL/Python importe automatiquement un module Python
   appelé <code class="literal">plpy</code>. Les fonctions et constantes de ce module
   vous sont accessibles dans le code Python via
   <code class="literal">plpy.<em class="replaceable"><code>foo</code></em></code>.
  </p></div>

### 46\.6\.1\. Fonctions d'accès à la base de données { id="PLPYTHON-DATABASE-ACCESS-FUNCS" }

<div class="pgContent"><p>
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
       </p></div></dd></dl></div></div>

### 46\.6\.2\. Récupérer les erreurs { id="PLPYTHON-TRAPPING" }

<div class="pgContent"><p>
    Les fonctions accédant à la base de données peuvent rencontrer des
    erreurs, qui forceront leur annulation et lèveront une exception.
    <code class="function">plpy.execute</code> et
    <code class="function">plpy.prepare</code> peuvent lancer une instance d'une
    sous-classe de <code class="literal">plpy.SPIError</code>, qui terminera par
    défaut la fonction. Cette erreur peut être gérée comme toutes les
    autres exceptions Python, en utilisant la construction
    <code class="literal">try/except</code>. Par exemple :
    </p></div>

```sql
CREATE FUNCTION essaie_ajout_joe() RETURNS text AS $$
    try:
        plpy.execute("INSERT INTO utilisateurs(nom) VALUES ('joe')")
    except plpy.SPIError:
        return "quelque chose de mal est arrivé"
    else:
        return "Joe ajouté"
$$ LANGUAGE plpython3u;
    
```

<div class="pgContent"><p>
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
    </p></div>

```sql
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
    
```

<div class="pgContent"><p>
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
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="plpython-trigger.html" title="46.5. Fonctions de triggers"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 46.5. Fonctions de triggers</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpython.html" title="Chapitre 46. PL/Python  --  Langage de procédures Python"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/plpython-database.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpython-subtransaction.html" title="46.7. Sous-transactions explicites">46.7. Sous-transactions explicites <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/plpython-database.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plpython.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
