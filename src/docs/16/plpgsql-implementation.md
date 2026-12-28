---
title: "43.11. Les dessous de PL/pgSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpgsql.html"><span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Les dessous de <span class="application">PL/pgSQL</span></span><div class="supported-versions">Supported Versions: <a href="../18/plpgsql-implementation.html">18</a> / <a href="../17/plpgsql-implementation.html">17</a> / <strong>16</strong> / <a href="../15/plpgsql-implementation.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="plpgsql-trigger.html" title="43.10. Fonctions trigger"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 43.10. Fonctions trigger</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 43. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/plpgsql-implementation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql-development-tips.html" title="43.12. Astuces pour développer en PL/pgSQL">43.12. Astuces pour développer en PL/pgSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 43\.11\. Les dessous de <span class="application">PL/pgSQL</span> { id="PLPGSQL-IMPLEMENTATION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plpgsql-implementation.html#PLPGSQL-VAR-SUBST">43.11.1. Substitution de variables</a></span></dt><dt><span class="sect2"><a href="plpgsql-implementation.html#PLPGSQL-PLAN-CACHING">43.11.2. Mise en cache du plan</a></span></dt></dl></div><p>
  Cette section discute des détails d'implémentation les plus importants
  à connaître pour les utilisateurs de <span class="application">PL/pgSQL</span>.
 </p></div>

### 43\.11\.1\. Substitution de variables { id="PLPGSQL-VAR-SUBST" }

<div class="pgContent"><p>
   Les instructions et expressions SQL au sein d'une fonction
   <span class="application">PL/pgSQL</span> peuvent faire appel aux variables et
   paramètres d'une fonction. En coulisses,
   <span class="application">PL/pgSQL</span> remplace les paramètres de requêtes
   par des références. Les paramètres de la requête ne seront remplacés
   qu'aux endroits où un paramètre ou une référence de colonne sont autorisés
   par la syntaxe. Dans un cas extrême, considérez cet exemple de mauvaise
   programmation : </p></div>

```sql
 INSERT INTO foo (foo) VALUES (foo
   (foo)); 
```

<div class="pgContent"><p> La première occurrence de <code class="literal">foo</code>
   doit être un nom de table, d'après la syntaxe et ne sera donc pas
   remplacée, même si la fonction a une variable nommée
   <code class="literal">foo</code>. La deuxième occurrence doit être le nom d'une
   colonne de cette table et ne sera donc pas remplacée non plus. De la même
   façon, la troisième occurrence doit être un nom de fonction, donc il ne
   sera pas non plus substitué. Seule la dernière occurrence peut être une
   référence à une variable de la fonction
   <span class="application">PL/pgSQL</span>.
  </p><p>
   Une autre façon de comprendre cela est que la substitution de variable peut
   seulement insérer des valeurs de type données dans une commande SQL ;
   celane peut pas modifier dynamiquement les objets de la base référencés
   par la commande. (Si ous voulez le faire, vous devez construire
   dynamiquement une chaîne de caractère contenant les commandes, comme
   expliqué dans <a class="xref" href="plpgsql-statements.html#PLPGSQL-STATEMENTS-EXECUTING-DYN" title="43.5.4. Exécuter des commandes dynamiques">Section 43.5.4</a>.)
  </p><p>
   Les noms de variables n'étant pas différents des noms de colonnes,
   d'après la syntaxe, il peut y avoir ambigüité dans les instructions qui font
   référence aux deux : un nom donné fait-il référence à un nom de colonne
   ou à une variable ?
   Modifions l'exemple précédent.
   </p></div>

```sql
        INSERT INTO dest (col) SELECT foo + bar FROM src;
   
```

<div class="pgContent"><p>
   Ici, <code class="literal">dest</code> et <code class="literal">src</code> doivent être des noms de table et
   <code class="literal">col</code> doit être une colonne de <code class="literal">dest</code> mais <code class="literal">foo</code>
   et <code class="literal">bar</code> peuvent être aussi bien des variables de la fonction
   que des colonnes de <code class="literal">src</code>.
  </p><p>
   Par défaut, <span class="application">PL/pgSQL</span> signalera une erreur si un nom
   dans une requête SQL peut faire référence à la fois à une variable et à une colonne.
   Vous pouvez corriger ce problème en renommant la variable ou colonne,
   en qualifiant la référence ambigüe ou en précisant à
   <span class="application">PL/pgSQL</span> quelle est l'interprétation à privilégier.
  </p><p>
   Le choix le plus simple est de renommer la variable ou colonne.
   Une règle de codage récurrente est d'utiliser une
   convention de nommage différente pour les variables de
   <span class="application">PL/pgSQL</span> que pour les noms de colonne. Par exemple,
   si vous utilisez toujours des variables de fonctions en
   <code class="literal">v_<em class="replaceable"><code>quelquechose</code></em></code> tout en vous
   assurant qu'aucun nom de colonne ne commence par <code class="literal">v_</code>,
   aucun conflit ne sera possible.
  </p><p>
   Autrement, vous pouvez qualifier les références ambigües pour les rendre plus claires.
   Dans l'exemple ci-dessus, <code class="literal">src.foo</code> serait une référence sans ambigüité
   à une colonne de table. Pour créer une référence sans ambigüité à une variable,
   déclarez-la dans un bloc nommé et utilisez le nom du bloc
   (voir <a class="xref" href="plpgsql-structure.html" title="43.2. Structure de PL/pgSQL">Section 43.2</a>). Par exemple,
   </p><pre class="programlisting">
    &lt;&lt;bloc&gt;&gt;
    DECLARE
        foo int;
    BEGIN
        foo := ...;
        INSERT INTO dest (col) SELECT bloc.foo + bar FROM src;
   </pre><p>
   Ici, <code class="literal">bloc.foo</code> désigne la variable même s'il existe une colonne
   <code class="literal">foo</code> dans la base <code class="literal">src</code>. Les paramètres de fonction, ainsi que
   les variables spéciales tel que <code class="literal">FOUND</code>, peuvent être qualifiés par le
   nom de la fonction, parce qu'ils sont implicitement déclarés dans un bloc extérieur
   portant le nom de la fonction.
  </p><p>
   Quelque fois, il n'est pas envisageable de lever toutes les ambigüités dans une
   grande quantité de code <span class="application">PL/pgSQL</span>. Dans ces cas-ci, vous pouvez
   spécifier à <span class="application">PL/pgSQL</span> qu'il doit traiter les références ambigües
   comme étant une variable (ce qui est compatible avec le comportement de
   <span class="application">PL/pgSQL</span> avant <span class="productname">PostgreSQL</span> 9.0) ou comme étant
   la colonne d'une table (ce qui est compatible avec d'autres systèmes tels que
   <span class="productname">Oracle</span>).
  </p><a id="id-1.8.8.13.3.9" class="indexterm"></a><p>
   Pour modifier ce comportement dans toute l'instance, mettez le paramètre de
   configuration <code class="literal">plpgsql.variable_conflict</code> à l'un de
   <code class="literal">error</code>, <code class="literal">use_variable</code> ou
   <code class="literal">use_column</code> (où <code class="literal">error</code> est la valeur par défaut).
   Ce paramètre agit sur les compilations posterieures
   d'instructions dans les fonctions <span class="application">PL/pgSQL</span> mais pas les instructions
   déjà compilées dans la session en cours. Cette modification pouvant
   affecter de manière inattendue le comportement des fonctions <span class="application">PL/pgSQL</span>,
   elle ne peut être faite que par un administrateur.
  </p><p>
   Vous pouvez modifier ce comportement fonction par fonction, en
   insérant l'une de ces commandes spéciales au début de la fonction :
   </p><pre class="programlisting">
#variable_conflict error
#variable_conflict use_variable
#variable_conflict use_column
   </pre><p>
   Ces commandes n'agissent que sur les fonctions qui les contient et surchargent
   la valeur de <code class="literal">plpgsql.variable_conflict</code>. Un exemple est
   </p></div>

```sql
CREATE FUNCTION stamp_user(id int, comment text) RETURNS void AS $$
    #variable_conflict use_variable
    DECLARE
        curtime timestamp := now();
    BEGIN
        UPDATE users SET last_modified = curtime, comment = comment
          WHERE users.id = id;
    END;
$$ LANGUAGE plpgsql;
   
```

<div class="pgContent"><p>
   Dans la commande <code class="literal">UPDATE</code>, <code class="literal">curtime</code>, <code class="literal">comment</code>,
   et <code class="literal">id</code> font référence aux variables et paramètres de la fonction,
   que la table <code class="literal">users</code> ait ou non des colonnes portant ces noms. Notez
   qu'il a fallu qualifier la référence à <code class="literal">users.id</code> dans la
   clause <code class="literal">WHERE</code> pour qu'elle fasse référence à la colonne.
   Mais nous ne qualifions pas la référence à <code class="literal">comment</code>
   comme cible dans la liste <code class="literal">UPDATE</code> car, d'après la syntaxe,
   elle doit être une colonne de <code class="literal">users</code>. Nous pourrions écrire la même
   fonction sans dépendre de la valeur de <code class="literal">variable_conflict</code>
   de cette manière :
   </p></div>

```sql
CREATE FUNCTION stamp_user(id int, comment text) RETURNS void AS $$
    <<fn>>
    DECLARE
        curtime timestamp := now();
    BEGIN
        UPDATE users SET last_modified = fn.curtime, comment = stamp_user.comment
          WHERE users.id = stamp_user.id;
    END;
$$ LANGUAGE plpgsql;
   
```

<div class="pgContent"><p>
  </p><p>
   La substitution de variable n'arrive pas dans la chaîne de commande donnée
   à <code class="command">EXECUTE</code> ou une de ces variantes. Si vous avez
   besoin d'insérer une valeur dans une telle commande, faites-le lors de la
   construction d'une valeur de chaîne, illustrée dans la
   <a class="xref" href="plpgsql-statements.html#PLPGSQL-STATEMENTS-EXECUTING-DYN" title="43.5.4. Exécuter des commandes dynamiques">Section 43.5.4</a>, ou utilisez <code class="literal">USING</code>.
  </p><p>
   La substitution de variable fonctionne seulement dans les commandes
   <code class="command">SELECT</code>, <code class="command">INSERT</code>,
   <code class="command">UPDATE</code>, <code class="command">DELETE</code>,
   <code class="command">MERGE</code> et les commandes contenant l'une de ces commandes
   (telles que <code class="command">EXPLAIN</code> et <code class="command">CREATE TABLE
   ... AS SELECT</code>) parce que le moteur SQL principal autorise
   les paramètres de la requête seulement dans ces commandes. Pour utiliser un
   nom variable ou une valeur dans les autres types d'instructions (généralement
   appelées des instructions utilitaires), vous devez construire l'instruction
   en question comme une chaîne et l'exécuter via <code class="command">EXECUTE</code>.
  </p></div>

### 43\.11\.2\. Mise en cache du plan { id="PLPGSQL-PLAN-CACHING" }

<div class="pgContent"><p>
   L'interpréteur <span class="application">PL/pgSQL</span> analyse le source d'une
   fonction et produit un arbre binaire interne d'instructions la première fois
   que la fonction est appelée (à l'intérieur de chaque session). L'arbre des
   instructions se traduit complètement par la structure d'instructions
   <span class="application">PL/pgSQL</span> mais les expressions et les commandes
   <acronym class="acronym">SQL</acronym> individuelles utilisées dans la fonction ne sont
   pas traduites immédiatement.
  </p><p>
   <a id="id-1.8.8.13.4.3.1" class="indexterm"></a>
   Au moment où chaque expression et commande <acronym class="acronym">SQL</acronym> est
   exécutée en premier lieu dans la fonction, l'interpréteur
   <span class="application">PL/pgSQL</span> lit et analyse la commande pour
   créer une instruction préparée en
   utilisant la fonction <code class="function">SPI_prepare</code> du gestionnaire
   <acronym class="acronym">SPI</acronym>.
   Les appels suivants à cette expression ou commande réutilisent le plan
   préparé. Donc, une fonction avec des chemins de code conditionnel peu
   fréquemment exécutés n'auront jamais la surcharge de l'analyse de ces
   commandes qui ne sont jamais exécutées à l'intérieur de la session en
   cours. Un inconvénient
   est que les erreurs dans une expression ou commande spécifique ne peuvent
   pas être détectées avant que la fonction a atteint son exécution. (Les
   erreurs de syntaxe triviales seront détectées à la première passe d'analyse
   mais quelque chose de plus complexe ne sera pas détecté avant son
   exécution.)
  </p><p>
   <span class="application">PL/pgSQL</span> (ou plus exactement le gestionnaire SPI)
   peut tenter de mettre en cache le plan d'exécution associé à toute requête
   préparée. Si un plan en cache n'est pas utilisé, alors un nouveau plan
   d'exécution est généré pour chaque appel de la requête, et les valeurs
   actuelles du paramètre (autrement dit les valeurs de la variable
   <span class="application">PL/pgSQL</span>) peuvent être utilisées pour optimiser
   le plan sélectionné. Si la requête n'a pas de paramètres ou est exécuté
   plusieurs fois, le gestionnaire SPI considérera la création d'un plan
   <em class="firstterm">générique</em> qui n'est pas dépendant des valeurs du
   paramètre et placera ce plan en cache pour le réutiliser. Habituellement,
   ceci survient seulement si le plan d'exécution n'est pas très sensible
   aux valeurs des variables <span class="application">PL/pgSQL</span> référencées.
   Si ce n'est pas le cas, générer un nouveau plan à chaque fois est un gain
   net. Voir <a class="xref" href="sql-prepare.html" title="PREPARE"><span class="refentrytitle">PREPARE</span></a> pour plus d'informations sur le
   comportement des requêtes préparées.
  </p><p>
   Comme <span class="application">PL/pgSQL</span> sauvegarde des instructions
   préparées et quelques fois des plans d'exécution
   de cette façon, les commandes SQL qui apparaissent directement dans une
   fonction <span class="application">PL/pgSQL</span> doivent faire référence aux
   même tables et aux mêmes colonnes à chaque exécution ; c'est-à-dire
   que vous ne pouvez pas utiliser un paramètre comme le nom d'une table ou
   d'une colonne dans une commande SQL. Pour contourner cette restriction,
   vous pouvez construire des commandes dynamiques en utilisant l'instruction
   <code class="command">EXECUTE</code> de <span class="application">PL/pgSQL</span>
    --  au prix d'une nouvelle analyse du plan et de la construction d'un
   nouveau plan d'exécution sur chaque exécution.
  </p><p>
   La nature muable des variables de type record présente un autre problème
   dans cette connexion. Quand les champs d'une variable record sont utilisés
   dans les expressions ou instructions, les types de données des champs
   ne doivent pas modifier d'un appel de la fonction à un autre car chaque
   expression sera analysée en utilisant le type de données qui est présent
   quand l'expression est atteinte en premier. <code class="command">EXECUTE</code> peut
   être utilisé pour contourner ce problème si nécessaire.
  </p><p>
   Si la même fonction est utilisée comme trigger pour plus d'une table,
   <span class="application">PL/pgSQL</span> prépare et met en cache les instructions
   indépendamment pour chacune de ses tables  --  c'est-à-dire qu'il y a
   un cache pour chaque combinaison fonction trigger/table, pas
   uniquement pour chaque fonction. Ceci diminue certains des problèmes avec
   les types de données variables ; par exemple, une fonction trigger
   pourra fonctionner correctement avec une colonne nommée
   <code class="literal">cle</code> même si cette colonne a différents types dans
   différentes tables.
  </p><p>
   De la même façon, les fonctions ayant des types polymorphiques pour les
   arguments ont un cache séparé des instructions pour chaque combinaison des types
   d'argument réels avec lesquels elles ont été appelées, donc les différences
   de type de données ne causent pas d'échecs inattendus.
  </p><p>
   La mise en cache des instructions peut parfois avoir des effets surprenants sur
   l'interprétation des valeurs sensibles à l'heure. Par exemple, il y a une
   différence entre ce que font ces deux fonctions :

   </p></div>

```sql
CREATE FUNCTION logfunc1(logtxt text) RETURNS void AS $$
    BEGIN
        INSERT INTO logtable VALUES (logtxt, 'now');
    END;
$$ LANGUAGE plpgsql;
   
```

<div class="pgContent"><p>

   et :

   </p></div>

```sql
CREATE FUNCTION logfunc2(logtxt text) RETURNS void AS $$
    DECLARE
        curtime timestamp;
    BEGIN
        curtime := 'now';
        INSERT INTO logtable VALUES (logtxt, curtime);
    END;
$$ LANGUAGE plpgsql;
   
```

<div class="pgContent"><p>
  </p><p>
   Dans le cas de <code class="function">logfunc1</code>, l'analyseur principal de
   <span class="productname">PostgreSQL</span> sait lors de l'analyser du
   <code class="command">INSERT</code> que la chaîne <code class="literal">'now'</code>
   devrait être interprétée comme un <code class="type">timestamp</code> car la
   colonne cible de <code class="classname">logtable</code> est de ce type. Du coup,
   <code class="literal">'now'</code> sera converti en une constante
   <code class="type">timestamp</code> quand <code class="command">INSERT</code> est analysé, puis
   utilisé dans tous les appels de <code class="function">logfunc1</code> tout au
   long de la vie de la session. Il est inutile de dire que ce n'est pas ce
   que voulait le développeur. Une meilleure idée reviendrait à utiliser la
   fonction <code class="literal">now()</code> ou <code class="literal">current_timestamp</code>.
  </p><p>
   Dans le cas de <code class="function">logfunc2</code>, l'analyseur principal de
   <span class="productname">PostgreSQL</span> ne connaît pas le type que deviendra
   <code class="literal">'now'</code> et, du coup, il renvoie une valeur de type
   <code class="type">text</code> contenant la chaîne <code class="literal">now</code>. Lors de
   l'affectation à la variable <code class="varname">curtime</code> locale, l'interpréteur
   <span class="application">PL/pgSQL</span> convertie cette chaîne dans le type
   <code class="type">timestamp</code> en appelant les fonctions <code class="function">textout</code>
   et <code class="function">timestamp_in</code> pour la conversion. Du coup, l'heure
   calculée est mise à jour à chaque exécution comme le suppose le développeur.
   Même s'il arrive que ça fonctionne ainsi, ce n'est pas très efficace, donc
   l'utilisation de la fonction <code class="literal">now()</code> sera encore une fois
   une meilleur idée.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="plpgsql-trigger.html" title="43.10. Fonctions trigger"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 43.10. Fonctions trigger</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 43. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/plpgsql-implementation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql-development-tips.html" title="43.12. Astuces pour développer en PL/pgSQL">43.12. Astuces pour développer en PL/pgSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/plpgsql-implementation.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plpgsql.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
