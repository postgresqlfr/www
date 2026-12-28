---
title: "12.4. Fonctionnalités supplémentaires"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="textsearch.html">Recherche plein texte</a></span> » <span class="breadcrumb-node">Fonctionnalités supplémentaires</span><div class="supported-versions">Supported Versions: <a href="../18/textsearch-features.html">18</a> / <strong>17</strong> / <a href="../16/textsearch-features.html">16</a> / <a href="../15/textsearch-features.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="textsearch-controls.html" title="12.3. Contrôler la recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 12.3. Contrôler la recherche plein texte</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/textsearch-features.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch-parsers.html" title="12.5. Analyseurs">12.5. Analyseurs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 12\.4\. Fonctionnalités supplémentaires { id="TEXTSEARCH-FEATURES" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="textsearch-features.html#TEXTSEARCH-MANIPULATE-TSVECTOR">12.4.1. Manipuler des documents</a></span></dt><dt><span class="sect2"><a href="textsearch-features.html#TEXTSEARCH-MANIPULATE-TSQUERY">12.4.2. Manipuler des requêtes</a></span></dt><dt><span class="sect2"><a href="textsearch-features.html#TEXTSEARCH-UPDATE-TRIGGERS">12.4.3. Triggers pour les mises à jour automatiques</a></span></dt><dt><span class="sect2"><a href="textsearch-features.html#TEXTSEARCH-STATISTICS">12.4.4. Récupérer des statistiques sur les documents</a></span></dt></dl></div><p>
   Cette section décrit des fonctions et opérateurs supplémentaires qui sont
   utiles en relation avec la recherche plein texte.
  </p></div>

### 12\.4\.1\. Manipuler des documents { id="TEXTSEARCH-MANIPULATE-TSVECTOR" }

<div class="pgContent"><p>
    La <a class="xref" href="textsearch-controls.html#TEXTSEARCH-PARSING-DOCUMENTS" title="12.3.1. Analyser des documents">Section 12.3.1</a> a montré comment des
    documents
    en texte brut peuvent être convertis en valeurs <code class="type">tsvector</code>.
    <span class="productname">PostgreSQL</span> fournit aussi des fonctions et des
    opérateurs pouvant être utilisés pour manipuler des documents qui sont déjà
    au format <code class="type">tsvector</code>.
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">
      <a id="id-1.5.11.7.3.3.1.1.1" class="indexterm"></a>

      <code class="literal"><code class="type">tsvector</code> || <code class="type">tsvector</code></code>
     </span></dt><dd><p>
       L'opérateur de concaténation <code class="type">tsvector</code> renvoie un vecteur
       qui combine les lexèmes et des informations de position pour les deux
       vecteurs donnés en argument. Les positions et les labels de poids sont
       conservés lors de la concaténation. Les positions apparaissant dans le
       vecteur droit sont décalées par la position la plus large mentionnée dans
       le vecteur gauche, pour que le résultat soit pratiquement équivalent au
       résultat du traitement de <code class="function">to_tsvector</code> sur la
       concaténation des deux documents originaux. (L'équivalence n'est pas
       exacte, car tout terme courant supprimé de la fin de l'argument gauche
       n'affectera pas le résultat alors qu'ils auraient affecté les positions
       des lexèmes dans l'argument droit si la concaténation de texte avait été
       utilisée.)
      </p><p>
       Un avantage de l'utilisation de la concaténation au format vecteur,
       plutôt que la concaténation de texte avant d'appliquer
       <code class="function">to_tsvector</code>, est que vous pouvez utiliser
       différentes configurations pour analyser les différentes sections du
       document. De plus, comme la fonction <code class="function">setweight</code> marque
       tous les lexèmes du secteur donné de la même façon, il est nécessaire
       d'analyser le texte et de lancer <code class="function">setweight</code> avant la
       concaténation si vous voulez des labels de poids différents sur les
       différentes parties du document.
      </p></dd><dt><span class="term">
      <a id="id-1.5.11.7.3.3.2.1.1" class="indexterm"></a>

      <code class="literal">setweight(<em class="replaceable"><code>vector</code></em> <code class="type">tsvector</code>, <em class="replaceable"><code>weight</code></em> <code class="type">"char"</code>) returns <code class="type">tsvector</code></code>
     </span></dt><dd><p>
       Cette fonction renvoie une copie du vecteur en entrée pour chaque
       position de poids <em class="replaceable"><code>weight</code></em>, soit
       <code class="literal">A</code>, soit <code class="literal">B</code>, soit <code class="literal">C</code>
       soit <code class="literal">D</code>.  (<code class="literal">D</code> est la valeur par
       défaut pour les nouveaux vecteurs et, du coup, n'est pas affichée en
       sortie.) Ces labels sont conservés quand les vecteurs sont concaténés,
       permettant aux mots des différentes parties d'un document de se voir
       attribuer un poids différent par les fonctions de score.
      </p><p>
       Notez que les labels de poids s'appliquent seulement aux
       <span class="emphasis"><em>positions</em></span>, pas aux <span class="emphasis"><em>lexèmes</em></span>. Si
       le vecteur en entrée se voit supprimer les positions, alors
       <code class="function">setweight</code> ne pourra rien faire.
      </p></dd><dt><span class="term">
      <a id="id-1.5.11.7.3.3.3.1.1" class="indexterm"></a>

      <code class="literal">length(<em class="replaceable"><code>vector</code></em> <code class="type">tsvector</code>) returns <code class="type">integer</code></code>
     </span></dt><dd><p>
       Renvoie le nombre de lexèmes enregistrés dans le vecteur.
      </p></dd><dt><span class="term">
      <a id="id-1.5.11.7.3.3.4.1.1" class="indexterm"></a>

      <code class="literal">strip(<em class="replaceable"><code>vector</code></em> <code class="type">tsvector</code>) returns <code class="type">tsvector</code></code>
     </span></dt><dd><p>
       Renvoie un vecteur qui liste les mêmes lexèmes que le vecteur donné,
       mais à qui il manquera les informations de position et de poids. Alors
       que le vecteur renvoyé est bien moins utile qu'un vecteur normal pour
       calculer le score, il est habituellement bien plus petit. Le classement
       par pertinence ne fonctionne pas aussi bien sur les vecteurs stripés
       que sur les non-stripés. Par ailleurs, l'opérateur <code class="type">tsquery</code>
       <code class="literal">&lt;-&gt;</code> (FOLLOWED BY) ne trouvera jamais de
       correspondance pour des entrées stripées, puisqu'il ne peut pas
       déterminer la distance entre deux occurrences de lexèmes dans ce cas.
      </p></dd></dl></div><p>
    Une liste complète des fonctions relatives aux <code class="type">tsvector</code> est disponible
    à <a class="xref" href="functions-textsearch.html#TEXTSEARCH-FUNCTIONS-TABLE" title="Tableau 9.43. Fonctions de recherche plein texte">Tableau 9.43</a>.
   </p></div>

### 12\.4\.2\. Manipuler des requêtes { id="TEXTSEARCH-MANIPULATE-TSQUERY" }

<div class="pgContent"><p>
    La <a class="xref" href="textsearch-controls.html#TEXTSEARCH-PARSING-QUERIES" title="12.3.2. Analyser des requêtes">Section 12.3.2</a> a montré comment des
    requêtes
    texte peuvent être converties en valeurs de type <code class="type">tsquery</code>.
    <span class="productname">PostgreSQL</span> fournit aussi des fonctions et des
    opérateurs pouvant être utilisés pour manipuler des requêtes qui sont déjà
    de la forme <code class="type">tsquery</code>.
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">
      <code class="literal"><code class="type">tsquery</code> &amp;&amp; <code class="type">tsquery</code></code>
     </span></dt><dd><p>
       Renvoie une combinaison AND des deux requêtes données.
      </p></dd><dt><span class="term">
      <code class="literal"><code class="type">tsquery</code> || <code class="type">tsquery</code></code>
     </span></dt><dd><p>
       Renvoie une combinaison OR des deux requêtes données.
      </p></dd><dt><span class="term">
      <code class="literal">!! <code class="type">tsquery</code></code>
     </span></dt><dd><p>
       Renvoie la négation (NOT) de la requête donnée.
      </p></dd><dt><span class="term">
      <code class="literal"><code class="type">tsquery</code> &lt;-&gt; <code class="type">tsquery</code></code>
     </span></dt><dd><p>
       Renvoie une requête qui recherche une correspondance avec la première
       requête donnée suivie immédiatement par une correspondance avec la
       seconde requête donnée, en utilisant l'opérateur <code class="type">tsquery</code>
       <code class="literal">&lt;-&gt;</code> (FOLLOWED BY). Par exemple :

       </p><pre class="screen">
SELECT to_tsquery('fat') &lt;-&gt; to_tsquery('cat | rat');
             ?column?
-----------------------------------
 'fat' &lt;-&gt; 'cat' | 'fat' &lt;-&gt; 'rat'
       </pre><p>
      </p></dd><dt><span class="term">
      <a id="id-1.5.11.7.4.3.5.1.1" class="indexterm"></a>

      <code class="literal">tsquery_phrase(<em class="replaceable"><code>query1</code></em> <code class="type">tsquery</code>, <em class="replaceable"><code>query2</code></em> <code class="type">tsquery</code> [, <em class="replaceable"><code>distance</code></em> <code class="type">integer</code> ]) returns <code class="type">tsquery</code></code>
     </span></dt><dd><p>
       Renvoie une requête qui recherche une correspondance avec la première
       requête donnée suivie par une correspondance avec la seconde requête
       donnée, à une distance d'au plus <em class="replaceable"><code>distance</code></em>
       lexèmes, en utilisant l'opérateur <code class="type">tsquery</code>
       <code class="literal">&lt;<em class="replaceable"><code>N</code></em>&gt;</code>. Par
       exemple :

       </p><pre class="screen">
SELECT tsquery_phrase(to_tsquery('fat'), to_tsquery('cat'), 10);
  tsquery_phrase
------------------
 'fat' &lt;10&gt; 'cat'
       </pre><p>
      </p></dd><dt><span class="term">
      <a id="id-1.5.11.7.4.3.6.1.1" class="indexterm"></a>

      <code class="literal">numnode(<em class="replaceable"><code>query</code></em> <code class="type">tsquery</code>) returns <code class="type">integer</code></code>
     </span></dt><dd><p>
       Renvoie le nombre de nœuds (lexèmes et opérateurs) dans un
       <code class="type">tsquery</code>. Cette fonction est utile pour déterminer si la
       requête (<em class="replaceable"><code>query</code></em>) a un sens
       (auquel cas elle renvoie &gt; 0) ou si elle ne contient que des termes
       courants (auquel cas elle renvoie 0).
       Exemples :

       </p><pre class="screen">
SELECT numnode(plainto_tsquery('the any'));
NOTICE:  query contains only stopword(s) or doesn't contain lexeme(s), ignored
 numnode
---------
       0

SELECT numnode('foo &amp; bar'::tsquery);
 numnode
---------
       3
       </pre><p>
      </p></dd><dt><span class="term">
      <a id="id-1.5.11.7.4.3.7.1.1" class="indexterm"></a>

      <code class="literal">querytree(<em class="replaceable"><code>query</code></em> <code class="type">tsquery</code>) returns <code class="type">text</code></code>
     </span></dt><dd><p>
       Renvoie la portion d'un <code class="type">tsquery</code> qui peut être utilisée pour
       rechercher dans un index. Cette fonction est utile pour détecter les
       requêtes qui ne peuvent pas utiliser un index, par exemple celles qui
       contiennent des termes courants ou seulement des négations de termes. Par
       exemple :

       </p><pre class="screen">
SELECT querytree(to_tsquery('defined'));
 querytree
-----------
 'defin'

SELECT querytree(to_tsquery('!defined'));
 querytree
-----------
 T
       </pre><p>
      </p></dd></dl></div></div>

#### 12\.4\.2\.1\. Ré\-écriture des requêtes { id="TEXTSEARCH-QUERY-REWRITING" }

<div class="pgContent"><a id="id-1.5.11.7.4.4.2" class="indexterm"></a><p>
     La famille de fonctions <code class="function">ts_rewrite</code> cherche dans un
     <code class="type">tsquery</code> donné les occurrences d'une sous-requête cible et
     remplace chaque occurrence avec une autre sous-requête de substitution.
     En fait, cette opération est une version spécifique à
     <code class="type">tsquery</code> d'un remplacement de sous-chaîne. Une combinaison
     cible
     et substitut peut être vue comme une <em class="firstterm">règle de ré-écriture de la
      requête</em>. Un ensemble de règles de ré-écriture peut être une
     aide puissante à la recherche. Par exemple, vous pouvez étendre la
     recherche en utilisant des synonymes (<code class="literal">new york</code>,
     <code class="literal">big apple</code>, <code class="literal">nyc</code>,
     <code class="literal">gotham</code>) ou restreindre la recherche pour diriger
     l'utilisateur vers des thèmes en vogue. Cette fonctionnalité n'est pas
     sans rapport avec les thésaurus (<a class="xref" href="textsearch-dictionaries.html#TEXTSEARCH-THESAURUS" title="12.6.4. Dictionnaire thésaurus">Section 12.6.4</a>).
     Néanmoins, vous pouvez modifier un ensemble de règles de ré-écriture
     directement, sans réindexer, alors que la mise à jour d'un thésaurus
     nécessite une réindexation pour être pris en compte.
    </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">
       <code class="literal">ts_rewrite (<em class="replaceable"><code>query</code></em> <code class="type">tsquery</code>, <em class="replaceable"><code>target</code></em> <code class="type">tsquery</code>, <em class="replaceable"><code>substitute</code></em> <code class="type">tsquery</code>) returns <code class="type">tsquery</code></code>
      </span></dt><dd><p>
        Cette forme de <code class="function">ts_rewrite</code> applique simplement une
        seule règle de ré-écriture : <em class="replaceable"><code>target</code></em> est remplacé par
        <em class="replaceable"><code>substitute</code></em>
        partout où il apparaît dans <em class="replaceable"><code>query</code></em>. Par exemple :

        </p><pre class="screen">
SELECT ts_rewrite('a &amp; b'::tsquery, 'a'::tsquery, 'c'::tsquery);
 ts_rewrite
------------
 'b' &amp; 'c'
        </pre><p>
       </p></dd><dt><span class="term">
       <code class="literal">ts_rewrite (<em class="replaceable"><code>query</code></em> <code class="type">tsquery</code>, <em class="replaceable"><code>select</code></em> <code class="type">text</code>) returns <code class="type">tsquery</code></code>
      </span></dt><dd><p>
        Cette forme de <code class="function">ts_rewrite</code> accepte une
        <em class="replaceable"><code>query</code></em> de début et une commande SQL
        <em class="replaceable"><code>select</code></em>, qui est fournie comme une chaîne de
        caractères. <em class="replaceable"><code>select</code></em> doit renvoyer deux colonnes
        de type <code class="type">tsquery</code>. Pour chaque ligne de résultats du
        <em class="replaceable"><code>select</code></em>, les occurrences de la valeur de la
        première colonne (la cible) sont remplacées par la valeur de la
        deuxième colonne (le substitut) dans la valeur actuelle de
        <em class="replaceable"><code>query</code></em>. Par exemple :

        </p><pre class="screen">
CREATE TABLE aliases (t tsquery PRIMARY KEY, s tsquery);
INSERT INTO aliases VALUES('a', 'c');

SELECT ts_rewrite('a &amp; b'::tsquery, 'SELECT t,s FROM aliases');
 ts_rewrite
------------
 'b' &amp; 'c'
        </pre><p>
       </p><p>
        Notez que, quand plusieurs règles de ré-écriture sont appliquées de cette
        façon, l'ordre d'application peut être important ; donc, en
        pratique, vous voudrez que la requête source utilise <code class="literal">ORDER
         BY</code> avec un ordre précis.
       </p></dd></dl></div><p>
     Considérons un exemple réel pour l'astronomie. Nous étendons la requête
     <code class="literal">supernovae</code> en utilisant les règles de ré-écriture par
     la table :

     </p><pre class="screen">
CREATE TABLE aliases (t tsquery primary key, s tsquery);
INSERT INTO aliases VALUES(to_tsquery('supernovae'), to_tsquery('supernovae|sn'));

SELECT ts_rewrite(to_tsquery('supernovae &amp; crab'), 'SELECT * FROM aliases');
           ts_rewrite
---------------------------------
 'crab' &amp; ( 'supernova' | 'sn' )
     </pre><p>

     Nous pouvons modifier les règles de ré-écriture simplement en mettant à
     jour la table :

     </p><pre class="screen">
UPDATE aliases SET s = to_tsquery('supernovae|sn &amp; !nebulae') WHERE t = to_tsquery('supernovae');

SELECT ts_rewrite(to_tsquery('supernovae &amp; crab'), 'SELECT * FROM aliases');
                 ts_rewrite
---------------------------------------------
 'crab' &amp; ( 'supernova' | 'sn' &amp; !'nebula' )
     </pre><p>
    </p><p>
     La ré-écriture peut être lente quand il y a beaucoup de règles de
     ré-écriture, car elle vérifie l'intérêt de chaque règle. Pour filtrer les
     règles qui ne sont pas candidates de façon évidente, nous pouvons utiliser
     les opérateurs de contenant pour le type <code class="type">tsquery</code>. Dans
     l'exemple ci-dessous, nous sélectionnons seulement les règles qui
     peuvent correspondre avec la requête originale :

     </p><pre class="screen">
SELECT ts_rewrite('a &amp; b'::tsquery,
                  'SELECT t,s FROM aliases WHERE ''a &amp; b''::tsquery @&gt; t');
 ts_rewrite
------------
 'b' &amp; 'c'
     </pre><p>
    </p></div>

### 12\.4\.3\. Triggers pour les mises à jour automatiques { id="TEXTSEARCH-UPDATE-TRIGGERS" }

<div class="pgContent"><a id="id-1.5.11.7.5.2" class="indexterm"></a><div class="note"><h3 class="title">Note</h3><p>
     La méthode décrite dans cette section a été rendue obsolète par
     l'utilisation des colonnes générées stockées, comme décrit dans
     <a class="xref" href="textsearch-tables.html#TEXTSEARCH-TABLES-INDEX" title="12.2.2. Créer des index">Section 12.2.2</a>.
    </p></div><p>
    Lors de l'utilisation d'une colonne séparée pour stocker la représentation
    <code class="type">tsvector</code> de vos documents, il est nécessaire de créer un
    trigger pour mettre à jour la colonne <code class="type">tsvector</code> quand le
    contenu des colonnes document change. Deux fonctions trigger intégrées
    sont disponibles pour cela, mais vous pouvez aussi écrire la vôtre.
   </p><pre class="synopsis">
tsvector_update_trigger(<em class="replaceable"><code>nom_colonne_tsvector</code></em>,​ <em class="replaceable"><code>nom_config</code></em>, <em class="replaceable"><code>nom_colonne_texte</code></em> [<span class="optional">, ... </span>])
tsvector_update_trigger_column(<em class="replaceable"><code>nom_colonne_tsvector</code></em>,​ <em class="replaceable"><code>nom_colonne_config</code></em>, <em class="replaceable"><code>nom_colonne_texte</code></em> [<span class="optional">, ... </span>])
   </pre><p>
    Ces fonctions trigger calculent automatiquement une colonne
    <code class="type">tsvector</code> à partir d'une ou plusieurs colonnes texte sous le
    contrôle des paramètres spécifiés dans la commande
    <code class="command">CREATE TRIGGER</code>. Voici un exemple de leur
    utilisation :

    </p><pre class="screen">
CREATE TABLE messages (
    title       text,
    body        text,
    tsv         tsvector
);

CREATE TRIGGER tsvectorupdate BEFORE INSERT OR UPDATE
ON messages FOR EACH ROW EXECUTE FUNCTION
tsvector_update_trigger(tsv, 'pg_catalog.english', title, body);

INSERT INTO messages VALUES('title here', 'the body text is here');

SELECT * FROM messages;
   title    |         body          |            tsv
------------+-----------------------+----------------------------
 title here | the body text is here | 'bodi':4 'text':5 'titl':1

SELECT title, body FROM messages WHERE tsv @@ to_tsquery('title &amp; body');
   title    |         body
------------+-----------------------
 title here | the body text is here
    </pre><p>

    Après avoir créé ce trigger, toute modification dans
    <code class="structfield">title</code> ou <code class="structfield">body</code> sera
    automatiquement reflétée dans <code class="structfield">tsv</code>, sans que
    l'application ait à s'en soucier.
   </p><p>
    Le premier argument du trigger doit être le nom de la colonne
    <code class="type">tsvector</code> à mettre à jour. Le deuxième argument spécifie la
    configuration de recherche plein texte à utiliser pour réaliser la
    conversion. Pour <code class="function">tsvector_update_trigger</code>, le nom de
    la configuration est donné en deuxième argument du trigger. Il doit être
    qualifié du nom du schéma comme indiqué ci-dessus pour que le comportement
    du trigger ne change pas avec les modifications de
    <code class="varname">search_path</code>. Pour
    <code class="function">tsvector_update_trigger_column</code>, le deuxième argument du
    trigger est le nom d'une autre colonne de table qui doit être du type
    <code class="type">regconfig</code>. Ceci permet une sélection par ligne de la
    configuration à faire. Les arguments restants sont les noms des colonnes
    texte (de type <code class="type">text</code>, <code class="type">varchar</code> ou
    <code class="type">char</code>). Elles sont incluses dans le document suivant l'ordre
    donné. Les valeurs NULL sont ignorées (mais les autres colonnes sont
    toujours indexées).
   </p><p>
    Une limitation des triggers internes est qu'ils traitent les colonnes de
    façon identique. Pour traiter les colonnes différemment  --  par
    exemple pour donner un poids plus important au titre qu'au corps  -- 
    il est nécessaire d'écrire un trigger personnalisé. Voici un exemple
    utilisant <span class="application">PL/pgSQL</span> comme langage du trigger :

    </p></div>

```sql
CREATE FUNCTION messages_trigger() RETURNS trigger AS $$
begin
  new.tsv :=
     setweight(to_tsvector('pg_catalog.english', coalesce(new.title,'')), 'A') ||
     setweight(to_tsvector('pg_catalog.english', coalesce(new.body,'')), 'D');
  return new;
end
$$ LANGUAGE plpgsql;

CREATE TRIGGER tsvectorupdate BEFORE INSERT OR UPDATE
ON messages FOR EACH ROW EXECUTE FUNCTION messages_trigger();
    
```

<div class="pgContent"><p>
   </p><p>
    Gardez en tête qu'il est important de spécifier explicitement le nom de la
    configuration lors de la création de valeurs <code class="type">tsvector</code> dans des
    triggers, pour que le contenu de la colonne ne soit pas affecté par des
    modifications de <code class="varname">default_text_search_config</code>. Dans le cas
    contraire, des problèmes surviendront comme des résultats de recherche
    changeant après une sauvegarde/restauration.
   </p></div>

### 12\.4\.4\. Récupérer des statistiques sur les documents { id="TEXTSEARCH-STATISTICS" }

<div class="pgContent"><a id="id-1.5.11.7.6.2" class="indexterm"></a><p>
    La fonction <code class="function">ts_stat</code> est utile pour vérifier votre
    configuration et pour trouver des candidats pour les termes courants.
   </p><pre class="synopsis">
    ts_stat(<em class="replaceable"><code>sqlquery</code></em> <code class="type">text</code>, [<span class="optional"> <em class="replaceable"><code>weights</code></em> <code class="type">text</code>, </span>]
            OUT <em class="replaceable"><code>word</code></em> <code class="type">text</code>, OUT <em class="replaceable"><code>ndoc</code></em> <code class="type">integer</code>,
            OUT <em class="replaceable"><code>nentry</code></em> <code class="type">integer</code>) returns <code class="type">setof record</code>
   </pre><p>
    <em class="replaceable"><code>sqlquery</code></em> est une valeur de type texte contenant
    une requête SQL qui doit renvoyer une seule colonne <code class="type">tsvector</code>.
    <code class="function">ts_stat</code> exécute la requête et renvoie des statistiques
    sur chaque lexème (mot) contenu dans les données <code class="type">tsvector</code>.
    Les colonnes renvoyées sont :

    </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
       <em class="replaceable"><code>word</code></em> <code class="type">text</code>  --  la valeur d'un
       lexème
      </p></li><li class="listitem" style="list-style-type: disc"><p>
       <em class="replaceable"><code>ndoc</code></em> <code class="type">integer</code>  --  le nombre
       de documents (<code class="type">tsvector</code>) où le mot se trouve
      </p></li><li class="listitem" style="list-style-type: disc"><p>
       <em class="replaceable"><code>nentry</code></em> <code class="type">integer</code>  --  le nombre
       total d'occurrences du mot
      </p></li></ul></div><p>

    Si <em class="replaceable"><code>weights</code></em> est précisé, seules les occurrences
    d'un de ces poids sont comptabilisées.
   </p><p>
    Par exemple, pour trouver les dix mots les plus fréquents dans un ensemble
    de document :

    </p></div>

```sql
SELECT * FROM ts_stat('SELECT vector FROM apod')
ORDER BY nentry DESC, ndoc DESC, word
LIMIT 10;
    
```

<div class="pgContent"><p>

    De la même façon, mais en ne comptant que les occurrences de poids
    <code class="literal">A</code> ou <code class="literal">B</code> :

    </p></div>

```sql
SELECT * FROM ts_stat('SELECT vector FROM apod', 'ab')
ORDER BY nentry DESC, ndoc DESC, word
LIMIT 10;
    
```

<div class="pgContent"><p>
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="textsearch-controls.html" title="12.3. Contrôler la recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 12.3. Contrôler la recherche plein texte</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="textsearch.html" title="Chapitre 12. Recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/textsearch-features.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch-parsers.html" title="12.5. Analyseurs">12.5. Analyseurs <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/textsearch-features.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/textsearch.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
