---
title: "dblink"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink</span><div class="supported-versions">Supported Versions: <a href="../18/contrib-dblink-function.html">18</a> / <strong>17</strong> / <a href="../16/contrib-dblink-function.html">16</a> / <a href="../15/contrib-dblink-function.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-disconnect.html" title="dblink_disconnect">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.11. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-exec.html" title="dblink_exec">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_disconnect </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_exec</td></tr></table></div><a id="CONTRIB-DBLINK-FUNCTION"></a><div class="titlepage"></div><a id="id-1.11.7.22.10.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink</span>

<div class="pgContent"><p>dblink — exécute une requête sur une base de données
    distante</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink(text connname, text sql [, bool fail_on_error]) returns setof record
    dblink(text connstr, text sql [, bool fail_on_error]) returns setof record
    dblink(text sql [, bool fail_on_error]) returns setof record
   </pre></div>

## Description { id="id-1.11.7.22.10.5" }

<div class="pgContent"><p>
    <code class="function">dblink</code> exécute une requête (habituellement un
    <code class="command">SELECT</code>, mais toute instruction
    SQL qui renvoie des lignes est valable) sur une base de données distante.
   </p><p>
    Si deux arguments <code class="type">text</code> sont présents, le premier est d'abord
    considéré comme nom de connexion persistante ; si cette connexion
    est trouvée, la commande est exécutée sur cette connexion. Dans le cas
    contraire, le premier argument est considéré être une chaîne de connexion
    comme dans le cas de <code class="function">dblink_connect</code>, et la connexion
    indiquée n'est conservée que pour la durée d'exécution de cette commande.
   </p></div>

## Arguments { id="id-1.11.7.22.10.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Le nom de la connexion à utiliser ; ce paramètre doit être omis
       pour utiliser une connexion sans nom.
      </p></dd><dt><span class="term"><em class="parameter"><code>connstr</code></em></span></dt><dd><p>
       Une chaîne de connexion similaire à celle décrite précédemment pour
       <code class="function">dblink_connect</code>.
      </p></dd><dt><span class="term"><em class="parameter"><code>sql</code></em></span></dt><dd><p>
       L'instruction SQL à exécuter sur l'hôte distant, par exemple
       <code class="literal">select * from foo</code>.
      </p></dd><dt><span class="term"><em class="parameter"><code>fail_on_error</code></em></span></dt><dd><p>
       Si true (valeur par défaut en cas d'omission), une erreur distante
       est reportée localement comme une erreur. Dans le cas contraire, un
       message d'erreur distant est traité localement comme un message de type
       NOTICE, et la fonction ne retourne aucune ligne.
      </p></dd></dl></div></div>

## Valeur de retour { id="id-1.11.7.22.10.7" }

<div class="pgContent"><p>
    La fonction renvoie les lignes produites par la requête. Comme
    <code class="function">dblink</code> peut être utilisée avec toute requête, elle
    est déclarée comme renvoyant le type <code class="type">record</code>, plutôt que de
    préciser un ensemble particulier de colonnes. Cela signifie que
    l'ensemble des colonnes attendues doit être précisé dans la
    requête appelante  --  sinon <span class="productname">PostgreSQL</span>
    ne sait pas quoi attendre. Voici un exemple :

    </p><pre class="programlisting">
SELECT *
    FROM dblink('dbname=mydb options=-csearch_path=',
                'select proname, prosrc from pg_proc')
      AS t1(proname name, prosrc text)
    WHERE proname LIKE 'bytea%';
    </pre><p>

    La partie <span class="quote">« <span class="quote">alias</span> »</span> de la clause <code class="literal">FROM</code> doit
    spécifier les noms et types des colonnes retournés par la fonction.
    (La précision des noms des colonnes dans un alias est une syntaxe
    du standard SQL mais la précision des types des colonnes est une extension
    <span class="productname">PostgreSQL</span>.) Cela permet au système de
    savoir comment étendre <code class="literal">*</code>, et à quoi correspond
    <code class="structname">proname</code> dans la clause
    <code class="literal">WHERE</code>
    avant de tenter l'exécution de la fonction. À l'exécution, une erreur
    est renvoyée si le nombre de colonnes du résultat effectif de la requête
    sur la base de données distante diffère de celui indiqué
    dans la clause <code class="literal">FROM</code>. Les noms de colonnes n'ont pas
    besoin de correspondre et <code class="function">dblink</code> n'impose pas
    une correspondance exacte des types. L'opération réussit
    si les chaînes de données renvoyées sont valides pour le type déclaré
    dans la clause <code class="literal">FROM</code>.
   </p></div>

## Notes { id="id-1.11.7.22.10.8" }

<div class="pgContent"><p>
    Il est souvent plus pratique de créer une vue pour utiliser
    <code class="function">dblink</code> avec des requêtes prédéterminées.
    Cela permet de laisser la vue gérer le type de la colonne plutôt que
    d'avoir à le saisir pour chaque requête. Par exemple :

    </p><pre class="programlisting">
CREATE VIEW myremote_pg_proc AS
  SELECT *
    FROM dblink('dbname=postgres options=-csearch_path=',
                'select proname, prosrc from pg_proc')
    AS t1(proname name, prosrc text);

SELECT * FROM myremote_pg_proc WHERE proname LIKE 'bytea%';
    </pre><p>
   </p></div>

## Exemple { id="id-1.11.7.22.10.9" }

<div class="pgContent"><pre class="screen">
SELECT * FROM dblink('dbname=postgres options=-csearch_path=',
                     'select proname, prosrc from pg_proc')
  AS t1(proname name, prosrc text) WHERE proname LIKE 'bytea%';
  proname   |   prosrc
------------+------------
 byteacat   | byteacat
 byteaeq    | byteaeq
 bytealt    | bytealt
 byteale    | byteale
 byteagt    | byteagt
 byteage    | byteage
 byteane    | byteane
 byteacmp   | byteacmp
 bytealike  | bytealike
 byteanlike | byteanlike
 byteain    | byteain
 byteaout   | byteaout
(12 rows)

SELECT dblink_connect('dbname=postgres');
 dblink_connect
----------------
 OK
(1 row)

SELECT * FROM dblink('select proname, prosrc from pg_proc')
  AS t1(proname name, prosrc text) WHERE proname LIKE 'bytea%';
  proname   |   prosrc
------------+------------
 byteacat   | byteacat
 byteaeq    | byteaeq
 bytealt    | bytealt
 byteale    | byteale
 byteagt    | byteagt
 byteage    | byteage
 byteane    | byteane
 byteacmp   | byteacmp
 bytealike  | bytealike
 byteanlike | byteanlike
 byteain    | byteain
 byteaout   | byteaout
(12 rows)

SELECT dblink_connect('myconn', 'dbname=regression options=-csearch_path=');
 dblink_connect
----------------
 OK
(1 row)

SELECT * FROM dblink('myconn', 'select proname, prosrc from pg_proc')
  AS t1(proname name, prosrc text) WHERE proname LIKE 'bytea%';
  proname   |   prosrc
------------+------------
 bytearecv  | bytearecv
 byteasend  | byteasend
 byteale    | byteale
 byteagt    | byteagt
 byteage    | byteage
 byteane    | byteane
 byteacmp   | byteacmp
 bytealike  | bytealike
 byteanlike | byteanlike
 byteacat   | byteacat
 byteaeq    | byteaeq
 bytealt    | bytealt
 byteain    | byteain
 byteaout   | byteaout
(14 rows)
   </pre></div>
