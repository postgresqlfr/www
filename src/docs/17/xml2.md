---
title: "F.48. xml2 -- fonctionnalités de requêtage XPath et XSLT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">xml2  --  fonctionnalités de requêtage XPath et XSLT</span><div class="supported-versions">Supported Versions: <a href="../18/xml2.html">18</a> / <strong>17</strong> / <a href="../16/xml2.html">16</a> / <a href="../15/xml2.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="uuid-ossp.html" title="F.47. uuid-ossp  --  un générateur d&#x27;UUID"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.47. uuid-ossp  --  un générateur d&#x27;UUID</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/xml2.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="contrib-prog.html" title="Annexe G. Programmes supplémentaires fournis">Annexe G. Programmes supplémentaires fournis <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.48\. xml2 \-\- fonctionnalités de requêtage XPath et XSLT { id="XML2" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="xml2.html#XML2-DEPRECATION">F.48.1. Notice d'obsolescence</a></span></dt><dt><span class="sect2"><a href="xml2.html#XML2-FUNCTIONS">F.48.2. Description des fonctions</a></span></dt><dt><span class="sect2"><a href="xml2.html#XML2-XPATH-TABLE">F.48.3. <code class="literal">xpath_table</code></a></span></dt><dt><span class="sect2"><a href="xml2.html#XML2-XSLT">F.48.4. Fonctions XSLT</a></span></dt><dt><span class="sect2"><a href="xml2.html#XML2-AUTHOR">F.48.5. Auteur</a></span></dt></dl></div><a id="id-1.11.7.59.2" class="indexterm"></a><p>
  Le module <code class="filename">xml2</code> fournit des fonctionnalités pour les
  requêtes XPath et pour XSLT.
 </p></div>

### F\.48\.1\. Notice d'obsolescence { id="XML2-DEPRECATION" }

<div class="pgContent"><p>
   À partir de <span class="productname">PostgreSQL</span> 8.3, les fonctionnalités
   XML basées sur le standard SQL/XML sont dans le cœur du serveur. Cela couvre
   la vérification de la syntaxe XML et les requêtes XPath, ce que fait aussi
   ce module (en dehors d'autres choses) mais l'API n'est pas du tout
   compatible. Il est prévu que ce module soit supprimé dans une future version
   de PostgreSQL
   pour faire place à une nouvelle API standard, donc vous êtes encouragés à
   convertir vos applications. Si vous trouvez que des fonctionnalités de ce
   module ne sont pas disponibles dans un format adéquat avec la nouvelle API,
   merci d'expliquer votre problème sur la liste <code class="email">&lt;<a class="email" href="mailto:pgsql-hackers@lists.postgresql.org">pgsql-hackers@lists.postgresql.org</a>&gt;</code>
   pour que ce problème soit corrigé.
  </p></div>

### F\.48\.2\. Description des fonctions { id="XML2-FUNCTIONS" }

<div class="pgContent"><p>
   <a class="xref" href="xml2.html#XML2-FUNCTIONS-TABLE" title="Tableau F.35. Fonctions xml2">Tableau F.35</a> montre les fonctions fournies par ce
   module. Ces fonctions fournissent une analyse XML et les requêtes XPath.
  </p><div class="table" id="XML2-FUNCTIONS-TABLE"><p class="title"><strong>Tableau F.35. Fonctions <code class="filename">xml2</code></strong></p><div class="table-contents"><table class="table" summary="Fonctions xml2" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Fonction
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">xml_valid</code> ( <em class="parameter"><code>document</code></em> <code class="type">text</code> )
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Analyse le document donné et renvoie la valeur true si le document est
        du XML bien formé. (Note : ceci est un alias pour la fonction
        PostgreSQL native <code class="function">xml_is_well_formed()</code>. Le nom
        <code class="function">xml_valid()</code> est techniquement incorrect car la
        validité et le fait d'être bien formé sont deux notions différentes en
        XML.)
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">xpath_string</code> ( <em class="parameter"><code>document</code></em> <code class="type">text</code>, <em class="parameter"><code>query</code></em> <code class="type">text</code> )
        → <code class="returnvalue">text</code>
       </p>
       <p>
        Évalue le chemin XPath sur le document fourni, et convertit le résultat
        en type <code class="type">text</code>.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">xpath_number</code> ( <em class="parameter"><code>document</code></em> <code class="type">text</code>, <em class="parameter"><code>query</code></em> <code class="type">text</code> )
        → <code class="returnvalue">real</code>
       </p>
       <p>
        Évalue le chemin XPath sur le document fourni, et convertit le résultat
        en type <code class="type">real</code>.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">xpath_bool</code> ( <em class="parameter"><code>document</code></em> <code class="type">text</code>, <em class="parameter"><code>query</code></em> <code class="type">text</code> )
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Évalue le chemin XPath sur le document fourni, et convertit le résultat
        en type <code class="type">boolean</code>.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">xpath_nodeset</code> ( <em class="parameter"><code>document</code></em> <code class="type">text</code>, <em class="parameter"><code>query</code></em> <code class="type">text</code>, <em class="parameter"><code>toptag</code></em> <code class="type">text</code>, <em class="parameter"><code>itemtag</code></em> <code class="type">text</code> )
        → <code class="returnvalue">text</code>
       </p>
       <p>
        Évalue la requête sur le document et emballe le résultat dans des
        balises XML. Si le résultat est à plusieurs valeurs, la sortie
        ressemblera à ceci :
        </p><pre class="synopsis">
&lt;toptag&gt;
&lt;itemtag&gt;Value 1 which could be an XML fragment&lt;/itemtag&gt;
&lt;itemtag&gt;Value 2....&lt;/itemtag&gt;
&lt;/toptag&gt;
        </pre><p>
        Si <em class="parameter"><code>toptag</code></em> ou <em class="parameter"><code>itemtag</code></em> est
        une chaîne vide, la balise en question est omise.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">xpath_nodeset</code> ( <em class="parameter"><code>document</code></em> <code class="type">text</code>, <em class="parameter"><code>query</code></em> <code class="type">text</code>, <em class="parameter"><code>itemtag</code></em> <code class="type">text</code> )
        → <code class="returnvalue">text</code>
       </p>
       <p>
        Identique à <code class="function">xpath_nodeset(document, query, toptag, itemtag)</code>
        mais le résultat omet <em class="parameter"><code>toptag</code></em>.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">xpath_nodeset</code> ( <em class="parameter"><code>document</code></em> <code class="type">text</code>, <em class="parameter"><code>query</code></em> <code class="type">text</code> )
        → <code class="returnvalue">text</code>
       </p>
       <p>
        Identique à <code class="function">xpath_nodeset(document, query, toptag, itemtag)</code>
        mais le résultat omet les balises.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">xpath_list</code> ( <em class="parameter"><code>document</code></em> <code class="type">text</code>, <em class="parameter"><code>query</code></em> <code class="type">text</code>, <em class="parameter"><code>separator</code></em> <code class="type">text</code> )
        → <code class="returnvalue">text</code>
       </p>
       <p>
        Évalue la requête dans le document et renvoie plusieurs valeurs
        séparées par le séparateur indiqué, par exemple <code class="literal">Value 1,Value
         2,Value 3</code> si <em class="parameter"><code>separator</code></em> est une
        virgule (<code class="literal">,</code>).
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">xpath_list</code> ( <em class="parameter"><code>document</code></em> <code class="type">text</code>, <em class="parameter"><code>query</code></em> <code class="type">text</code> )
        → <code class="returnvalue">text</code>
       </p>
       <p>
        Ceci est un emballage pour la fonction ci-dessus qui utilise la
        virgule (<code class="literal">,</code>) comme séparateur.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>

### F\.48\.3\. <code class="literal">xpath\_table</code> { id="XML2-XPATH-TABLE" }

<div class="pgContent"><a id="id-1.11.7.59.6.2" class="indexterm"></a><pre class="synopsis">
   xpath_table(text key, text document, text relation, text xpaths, text criteria) returns setof record
  </pre><p>
   <code class="function">xpath_table</code> est une fonction <acronym class="acronym">SRF</acronym>
   qui évalue un ensemble
   de requêtes XPath sur chaque ensemble de documents et renvoie les résultats
   comme une table. Le champ de clé primaire de la table des documents est
   renvoyé comme première colonne des résultats pour que les résultats
   puissent être utilisés dans des jointures. Les paramètres sont décrits dans
   <a class="xref" href="xml2.html#XML2-XPATH-TABLE-PARAMETERS" title="Tableau F.36. Paramètres de xpath_table">Tableau F.36</a>.
  </p><div class="table" id="XML2-XPATH-TABLE-PARAMETERS"><p class="title"><strong>Tableau F.36. Paramètres de <code class="function">xpath_table</code></strong></p><div class="table-contents"><table class="table" summary="Paramètres de xpath_table" border="1"><colgroup><col class="col1" /><col class="col2" /></colgroup><thead><tr><th>Paramètre</th><th>Description</th></tr></thead><tbody><tr><td><em class="parameter"><code>key</code></em></td><td>
       <p>
        Le nom du champ de la clé primaire (<span class="quote">« <span class="quote">key</span> »</span>). C'est
        simplement le champ à utiliser comme première colonne de la table en
        sortie, autrement dit celle qui identifie l'enregistrement (voir la
        note ci-dessous sur les valeurs multiples).
       </p>
      </td></tr><tr><td><em class="parameter"><code>document</code></em></td><td>
       <p>
        Le nom du champ contenant le document XML.
       </p>
      </td></tr><tr><td><em class="parameter"><code>relation</code></em></td><td>
       <p>
        Le nom de la table ou de la vue contenant les documents.
       </p>
      </td></tr><tr><td><em class="parameter"><code>xpaths</code></em></td><td>
       <p>
        Une ou plusieurs expressions XPath séparées par des <code class="literal">|</code>
       </p>
      </td></tr><tr><td><em class="parameter"><code>criteria</code></em></td><td>
       <p>
        Le contenu de la clause WHERE. Elle doit être spécifiée, donc
        utilisez <code class="literal">true</code> ou <code class="literal">1=1</code> si vous
        voulez traiter toutes les lignes de la relation.
       </p>
      </td></tr></tbody></table></div></div><br class="table-break" /><p>
   Ces paramètres (en dehors des chaînes XPath) sont simplement substitués dans
   une instruction SELECT, donc vous avez de la flexibilité. L'instruction
   est celle qui suit :
  </p><p>
   <code class="literal">
    SELECT &lt;key&gt;, &lt;document&gt; FROM &lt;relation&gt; WHERE &lt;criteria&gt;
   </code>
  </p><p>
   Donc les paramètres peuvent être <span class="emphasis"><em>tout</em></span> ce qui est
   valide dans ces
   emplacements particuliers. Le résultat de ce SELECT a besoin de renvoyer
   exactement deux colonnes (ce qu'il fera sauf si vous essayez d'indiquer
   plusieurs champs pour la clé ou le document). Cette approche simpliste
   implique que vous validiez avant tout valeur fournie par un utilisateur
   pour éviter les attaques par injection de code SQL.
  </p><p>
   La fonction doit être utilisée dans une expression <code class="literal">FROM</code>
   avec une clause <code class="literal">AS</code> pour indiquer les colonnes en sortie.
   Par exemple :
  </p></div>

```sql
SELECT * FROM
xpath_table('article_id',
            'article_xml',
            'articles',
            '/article/author|/article/pages|/article/title',
            'date_entered > ''2003-01-01'' ')
AS t(article_id integer, author text, page_count integer, title text);
  
```

<div class="pgContent"><p>
   La clause <code class="literal">AS</code> définit les noms et types des colonnes de
   la table en sortie. La première est le champ <span class="quote">« <span class="quote">key</span> »</span> et le reste
   correspond à la requête XPath.
   S'il y a plus de requêtes XPath que de colonnes résultats, les requêtes
   supplémentaires seront ignorées, S'il y a plus de colonnes résultats que
   de requêtes XPath, les colonnes supplémentaires seront NULL.
  </p><p>
   Notez que cet exemple définit la colonne résultat
   <code class="structname">page_count</code> en tant qu'entier (integer). La
   fonction gère en interne les représentations textes, donc quand vous
   dites que vous voulez un entier en sortie, il prendra la représentation
   texte du résultat XPath et utilisera les fonctions en entrée de
   PostgreSQL pour la transformer en entier (ou tout type que la clause
   <code class="type">AS</code> réclame). Vous obtiendrez une erreur s'il ne peut pas le
   faire  --  par exemple si le résultat est vide  --  donc rester sur
   du texte est préférable si vous pensez que vos données peuvent poser
   problème.
  </p><p>
   L'instruction SELECT n'a pas besoin d'être un <code class="literal">SELECT *</code>.
   Elle peut référencer les colonnes par nom ou les joindre à d'autres tables.
   La fonction produit une table virtuelle avec laquelle vous pouvez réaliser
   toutes les opérations que vous souhaitez (c'est-à-dire agrégation, jointure,
   tri, etc.)
   Donc nous pouvons aussi avoir :
  </p></div>

```sql
SELECT t.title, p.fullname, p.email
FROM xpath_table('article_id', 'article_xml', 'articles',
                 '/article/title|/article/author/@id',
                 'xpath_string(article_xml,''/article/@date'') > ''2003-03-20'' ')
       AS t(article_id integer, title text, author_id integer),
     tblPeopleInfo AS p
WHERE t.author_id = p.person_id;
  
```

<div class="pgContent"><p>
   comme exemple plus compliqué. Bien sûr, vous pouvez placer tout ceci dans
   une vue pour une utilisation plus simple.
  </p></div>

#### F\.48\.3\.1\. Résultats à plusieurs valeurs { id="XML2-XPATH-TABLE-MULTIVALUED-RESULTS" }

<div class="pgContent"><p>
    La fonction <code class="function">xpath_table</code> suppose que les résultats de
    chaque requête XPath ramènent plusieurs valeurs, donc le nombre de lignes
    renvoyées par la fonction pourrait ne pas être le même que le nombre de
    documents en entrée. La première ligne renvoyée contient le premier
    résultat de chaque requête, la deuxième le second résultat de chaque
    requête. Si une des requêtes a moins de valeurs que les autres, des valeurs
    NULL seront renvoyées.
   </p><p>
    Dans certains cas, un utilisateur saura qu'une requête XPath renverra
    seulement un seul résultat, peut-être un identifiant unique de document)
     --  si elle est utilisée avec une requête XPath renvoyant plusieurs
    résultats, le résultat sur une ligne apparaîtra seulement sur la première
    ligne du résultat. La solution à cela est d'utiliser le champ clé pour
    une jointure avec une requête XPath. Comme exemple :
   </p></div>

```sql
    CREATE TABLE test (
        id int PRIMARY KEY,
        xml text
    );

    INSERT INTO test VALUES (1, '<doc num="C1">
    <line num="L1"><a>1</a><b>2</b><c>3</c></line>
    <line num="L2"><a>11</a><b>22</b><c>33</c></line>
    </doc>');

    INSERT INTO test VALUES (2, '<doc num="C2">
    <line num="L1"><a>111</a><b>222</b><c>333</c></line>
    <line num="L2"><a>111</a><b>222</b><c>333</c></line>
    </doc>');

    SELECT * FROM
      xpath_table('id','xml','test',
                  '/doc/@num|/doc/line/@num|/doc/line/a|/doc/line/b|/doc/line/c',
                  'true')
      AS t(id int, doc_num varchar(10), line_num varchar(10), val1 int4, val2 int4, val3 int4)
    WHERE id = 1 ORDER BY doc_num, line_num

     id | doc_num | line_num | val1 | val2 | val3
    ----+---------+----------+------+------+------
      1 | C1      | L1       |    1 |    2 |    3
      1 |         | L2       |   11 |   22 |   33
   
```

<div class="pgContent"><p>
    Pour obtenir <code class="literal">doc_num</code> sur chaque ligne, la solution est
    d'utiliser deux appels à <code class="function">xpath_table</code> et joindre les résultats :
   </p></div>

```sql
   SELECT t.*,i.doc_num FROM
     xpath_table('id', 'xml', 'test',
                 '/doc/line/@num|/doc/line/a|/doc/line/b|/doc/line/c',
                 'true')
       AS t(id int, line_num varchar(10), val1 int4, val2 int4, val3 int4),
     xpath_table('id', 'xml', 'test', '/doc/@num', 'true')
       AS i(id int, doc_num varchar(10))
   WHERE i.id=t.id AND i.id=1
   ORDER BY doc_num, line_num;

    id | line_num | val1 | val2 | val3 | doc_num
   ----+----------+------+------+------+---------
     1 | L1       |    1 |    2 |    3 | C1
     1 | L2       |   11 |   22 |   33 | C1
   (2 rows)
   
```

### F\.48\.4\. Fonctions XSLT { id="XML2-XSLT" }

<div class="pgContent"><p>
   Les fonctions suivantes sont disponibles si libxslt est installé.
  </p></div>

#### F\.48\.4\.1\. <code class="literal">xslt\_process</code> { id="XML2-XSLT-XSLT-PROCESS" }

<div class="pgContent"><a id="id-1.11.7.59.7.3.2" class="indexterm"></a><pre class="synopsis">
    xslt_process(text document, text stylesheet, text paramlist) returns text
   </pre><p>
    Cette fonction applique la feuille de style XSLT au document et renvoie
    le résultat transformé. Le paramètre <code class="literal">paramlist</code> est une
    liste de paramètres
    à utiliser dans la transformation, spécifiée sous la forme
    'a=1,b=2'. Notez que l'analyse des paramètres est simpliste : les
    valeurs des paramètres ne peuvent pas contenir de virgules !
   </p><p>
    Il existe aussi une version de <code class="function">xslt_process</code> à deux
    paramètres qui ne passe pas de paramètres pour la transformation.
   </p></div>

### F\.48\.5\. Auteur { id="XML2-AUTHOR" }

<div class="pgContent"><p>
   John Gray <code class="email">&lt;<a class="email" href="mailto:jgray@azuli.co.uk">jgray@azuli.co.uk</a>&gt;</code>
  </p><p>
   Le développement de ce module a été sponsorisé par Torchbox Ltd.
   (www.torchbox.com)
   Il utilise la même licence BSD que PostgreSQL.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="uuid-ossp.html" title="F.47. uuid-ossp  --  un générateur d&#x27;UUID"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.47. uuid-ossp  --  un générateur d&#x27;UUID</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/xml2.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="contrib-prog.html" title="Annexe G. Programmes supplémentaires fournis">Annexe G. Programmes supplémentaires fournis <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/xml2.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/xml2.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
