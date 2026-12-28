---
title: "9.16. Fonctions et opérateurs JSON"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="functions.html">Fonctions et opérateurs</a></span> » <span class="breadcrumb-node">Fonctions et opérateurs JSON</span><div class="supported-versions">Supported Versions: <a href="../18/functions-json.html">18</a> / <a href="../17/functions-json.html">17</a> / <strong>16</strong> / <a href="../15/functions-json.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="functions-xml.html" title="9.15. Fonctions XML"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.15. Fonctions XML</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/functions-json.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-sequence.html" title="9.17. Fonctions de manipulation de séquence">9.17. Fonctions de manipulation de séquence <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 9\.16\. Fonctions et opérateurs JSON { id="FUNCTIONS-JSON" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="functions-json.html#FUNCTIONS-JSON-PROCESSING">9.16.1. Traiter et créer des données JSON</a></span></dt><dt><span class="sect2"><a href="functions-json.html#FUNCTIONS-SQLJSON-PATH">9.16.2. Le langage de chemin SQL/JSON</a></span></dt></dl></div><a id="id-1.5.8.22.2" class="indexterm"></a><a id="id-1.5.8.22.3" class="indexterm"></a><p>
   Cette section décrit :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      les fonctions et opérateurs pour traiter et créer des données JSON
     </p></li><li class="listitem"><p>
      le langage de chemin SQL/JSON
     </p></li></ul></div><p>
  </p><p>
   Pour fournir un support natif des types de données JSON dans un
   environnement SQL, <span class="productname">PostgreSQL</span> implémente le
   <em class="firstterm">modèle de données SQL/JSON</em>. Ce modèle comprend
   des séquences d'éléments. Chaque élément peut contenir des valeurs SQL
   scalaires, avec une valeur null SQL/JSON supplémentaire, et des structures
   de données composites qui utilisent les tableaux et objets JSON. Le modèle
   est une formalisation du modèle de données compris dans la spécification
   JSON de la
   <a class="ulink" href="https://datatracker.ietf.org/doc/html/rfc7159" target="_top">RFC 7159</a>.
  </p><p>
   SQL/JSON vous permet de gérer des données JSON parmi les données SQL
   habituelles avec un support des transactions, incluant :

  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Le chargement de données JSON dans la base de données et son stockage
     dans des colonnes SQL standards, tout comme des chaînes de caractères
     ou des chaînes binaires.
    </p></li><li class="listitem"><p>
     La génération d'objets JSON et de tableaux à partir de données
     relationnelles.
    </p></li><li class="listitem"><p>
     Le requêtage de données JSON en utilisant les fonctions de requêtage
     SQL/JSON et les expressions du langage de chemin SQL/JSON.
    </p></li></ul></div><p>
  </p><p>
   Pour en savoir plus sur le standard SQL/JSON, voir <a class="xref" href="biblio.html#SQLTR-19075-6" title="SQL Technical Report">[sqltr-19075-6]</a>. Pour des détails sur les types JSON supportés
   dans <span class="productname">PostgreSQL</span>, voir <a class="xref" href="datatype-json.html" title="8.14. Types JSON">Section 8.14</a>.
  </p></div>

### 9\.16\.1\. Traiter et créer des données JSON { id="FUNCTIONS-JSON-PROCESSING" }

<div class="pgContent"><p>
   <a class="xref" href="functions-json.html#FUNCTIONS-JSON-OP-TABLE" title="Tableau 9.45. Opérateurs json et jsonb">Tableau 9.45</a> affiche les opérateurs
   disponibles pour les types de données JSON (voir <a class="xref" href="datatype-json.html" title="8.14. Types JSON">Section 8.14</a>). De plus, les opérateurs de comparaison
   habituels indiqués dans <a class="xref" href="functions-comparison.html#FUNCTIONS-COMPARISON-OP-TABLE" title="Tableau 9.1. Opérateurs de comparaison">Tableau 9.1</a>
   sont disponibles pour le type <code class="type">jsonb</code>, mais pas pour le type
   <code class="type">json</code>. Les opérateurs de comparaison suivent les règles de tri
   des opérateurs B-tree indiqués dans <a class="xref" href="datatype-json.html#JSON-INDEXING" title="8.14.4. Indexation jsonb">Section 8.14.4</a>.
   Voir aussi <a class="xref" href="functions-aggregate.html" title="9.21. Fonctions d'agrégat">Section 9.21</a> pour la fonction
   d'agrégat <code class="function">json_agg</code> qui agrège les valeurs
   d'enregistrements sous la forme d'un JSON, pour la fonction d'agrégat
   <code class="function">json_object_agg</code> qui agrège des paires de valeurs dans
   un objet JSON, et leurs équivalents <code class="type">jsonb</code>, à savoir
   <code class="function">jsonb_agg</code> et <code class="function">jsonb_object_agg</code>.
  </p><div class="table" id="FUNCTIONS-JSON-OP-TABLE"><p class="title"><strong>Tableau 9.45. Opérateurs <code class="type">json</code> et <code class="type">jsonb</code></strong></p><div class="table-contents"><table class="table" summary="Opérateurs json et jsonb" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Opérateur
       </p>
       <p>
        Description
       </p>
       <p>
        Exemple(s)
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">json</code> <code class="literal">-&gt;</code> <code class="type">integer</code>
        → <code class="returnvalue">json</code>
       </p>
       <p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">-&gt;</code> <code class="type">integer</code>
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Extrait le <em class="parameter"><code>n</code></em>-ième élément d'un tableau JSON
        (les éléments du tableau sont indexés à partir de zéro, mais les
        nombres négatifs sont pris en compte à partir de la fin).
       </p>
       <p>
        <code class="literal">'[{"a":"foo"},{"b":"bar"},{"c":"baz"}]'::json -&gt; 2</code>
        → <code class="returnvalue">{"c":"baz"}</code>
       </p>
       <p>
        <code class="literal">'[{"a":"foo"},{"b":"bar"},{"c":"baz"}]'::json -&gt; -3</code>
        → <code class="returnvalue">{"a":"foo"}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">json</code> <code class="literal">-&gt;</code> <code class="type">text</code>
        → <code class="returnvalue">json</code>
       </p>
       <p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">-&gt;</code> <code class="type">text</code>
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Extrait le champ objet JSON avec la clé donnée.
       </p>
       <p>
        <code class="literal">'{"a": {"b":"foo"}}'::json -&gt; 'a'</code>
        → <code class="returnvalue">{"b":"foo"}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">json</code> <code class="literal">-&gt;&gt;</code> <code class="type">integer</code>
        → <code class="returnvalue">text</code>
       </p>
       <p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">-&gt;&gt;</code> <code class="type">integer</code>
        → <code class="returnvalue">text</code>
       </p>
       <p>
        Extrait le <em class="parameter"><code>n</code></em>-ième élément d'un tableau JSON,
        comme le <code class="type">text</code>.
       </p>
       <p>
        <code class="literal">'[1,2,3]'::json -&gt;&gt; 2</code>
        → <code class="returnvalue">3</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">json</code> <code class="literal">-&gt;&gt;</code> <code class="type">text</code>
        → <code class="returnvalue">text</code>
       </p>
       <p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">-&gt;&gt;</code> <code class="type">text</code>
        → <code class="returnvalue">text</code>
       </p>
       <p>
        Extrait le champ objet JSON d'après la clé donnée, comme
        <code class="type">text</code>.
       </p>
       <p>
        <code class="literal">'{"a":1,"b":2}'::json -&gt;&gt; 'b'</code>
        → <code class="returnvalue">2</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">json</code> <code class="literal">#&gt;</code> <code class="type">text[]</code>
        → <code class="returnvalue">json</code>
       </p>
       <p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">#&gt;</code> <code class="type">text[]</code>
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Extrait le sous-objet JSON d'un chemin spécifié, où les éléments du
        chemin peuvent être soit les clés d'un champ, soit les indices d'un
        tableau.
       </p>
       <p>
        <code class="literal">'{"a": {"b": ["foo","bar"]}}'::json #&gt; '{a,b,1}'</code>
        → <code class="returnvalue">"bar"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">json</code> <code class="literal">#&gt;&gt;</code> <code class="type">text[]</code>
        → <code class="returnvalue">text</code>
       </p>
       <p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">#&gt;&gt;</code> <code class="type">text[]</code>
        → <code class="returnvalue">text</code>
       </p>
       <p>
        Extrait le sous-objet JSON au chemin spécifié avec <code class="type">text</code>.
       </p>
       <p>
        <code class="literal">'{"a": {"b": ["foo","bar"]}}'::json #&gt;&gt; '{a,b,1}'</code>
        → <code class="returnvalue">bar</code>
       </p></td></tr></tbody></table></div></div><br class="table-break" /><div class="note"><h3 class="title">Note</h3><p>
    Les opérateurs d'extraction champ/élément/chemin renvoient NULL, plutôt
    qu'une erreur, si l'entrée JSON n'a pas la bonne structure correspondant à
    la requête ; par exemple si la clé ou l'élément du tableau n'existe
    pas.
   </p></div><p>
   Quelques opérateurs supplémentaires existent seulement pour le type
   <code class="type">jsonb</code>, comme indiqué dans <a class="xref" href="functions-json.html#FUNCTIONS-JSONB-OP-TABLE" title="Tableau 9.46. Opérateurs jsonb supplémentaires">Tableau 9.46</a>. <a class="xref" href="datatype-json.html#JSON-INDEXING" title="8.14.4. Indexation jsonb">Section 8.14.4</a>
   décrit comment ces opérateurs peuvent être utilisés pour rechercher
   efficacement les données <code class="type">jsonb</code> indexées.
  </p><div class="table" id="FUNCTIONS-JSONB-OP-TABLE"><p class="title"><strong>Tableau 9.46. Opérateurs <code class="type">jsonb</code> supplémentaires</strong></p><div class="table-contents"><table class="table" summary="Opérateurs jsonb supplémentaires" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Opérateur
       </p>
       <p>
        Description
       </p>
       <p>
        Exemple(s)
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">@&gt;</code> <code class="type">jsonb</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que la première valeur JSON contient la seconde ? (Voir
        <a class="xref" href="datatype-json.html#JSON-CONTAINMENT" title="8.14.3. Existence et inclusion jsonb">Section 8.14.3</a> pour les détails sur la notion de
        contenu.)
       </p>
       <p>
        <code class="literal">'{"a":1, "b":2}'::jsonb @&gt; '{"b":2}'::jsonb</code>
        → <code class="returnvalue">t</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">&lt;@</code> <code class="type">jsonb</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que la première valeur JSON est contenue dans la seconde ?
       </p>
       <p>
        <code class="literal">'{"b":2}'::jsonb &lt;@ '{"a":1, "b":2}'::jsonb</code>
        → <code class="returnvalue">t</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">?</code> <code class="type">text</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que la chaîne de caractères existe comme clé de haut niveau
        ou élément de tableau dans la valeur JSON ?
       </p>
       <p>
        <code class="literal">'{"a":1, "b":2}'::jsonb ? 'b'</code>
        → <code class="returnvalue">t</code>
       </p>
       <p>
        <code class="literal">'["a", "b", "c"]'::jsonb ? 'b'</code>
        → <code class="returnvalue">t</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">?|</code> <code class="type">text[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce qu'une des chaînes du tableau de texte existe comme clé
        de haut niveau ou comme élément de tableau ?
       </p>
       <p>
        <code class="literal">'{"a":1, "b":2, "c":3}'::jsonb ?| array['b', 'd']</code>
        → <code class="returnvalue">t</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">?&amp;</code> <code class="type">text[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que toutes les chaînes du tableau de texte existent comme clés
        de haut niveau ou comme éléments de tableau ?
       </p>
       <p>
        <code class="literal">'["a", "b", "c"]'::jsonb ?&amp; array['a', 'b']</code>
        → <code class="returnvalue">t</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">||</code> <code class="type">jsonb</code>
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Concatène deux valeurs <code class="type">jsonb</code>. Concaténer deux tableaux
        génère un tableau contenant tous les éléments de chaque entrée.
        Concaténer deux objets génère un objet contenant l'union de leurs
        clés, en prenant la valeur du deuxième objet quand il existe deux clés
        dupliquées. Tous les autres cas sont traités en convertissant une
        entrée non tableau en un tableau à un seul élément, puis en le
        traitant comme pour deux tableaux. N'est pas récursif : seul le
        tableau ou la structure objet de haut niveau est assemblé.
       </p>
       <p>
        <code class="literal">'["a", "b"]'::jsonb || '["a", "d"]'::jsonb</code>
        → <code class="returnvalue">["a", "b", "a", "d"]</code>
       </p>
       <p>
        <code class="literal">'{"a": "b"}'::jsonb || '{"c": "d"}'::jsonb</code>
        → <code class="returnvalue">{"a": "b", "c": "d"}</code>
       </p>
       <p>
        <code class="literal">'[1, 2]'::jsonb || '3'::jsonb</code>
        → <code class="returnvalue">[1, 2, 3]</code>
       </p>
       <p>
        <code class="literal">'{"a": "b"}'::jsonb || '42'::jsonb</code>
        → <code class="returnvalue">[{"a": "b"}, 42]</code>
       </p>
       <p>
        Pour concaténer un tableau à un autre tableau dans une entrée unique,
        il faut l'envelopper dans une couche supplémentaire de tableau, par exemple :
       </p>
       <p>
        <code class="literal">'[1, 2]'::jsonb || jsonb_build_array('[3, 4]'::jsonb)</code>
        → <code class="returnvalue">[1, 2, [3, 4]]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">-</code> <code class="type">text</code>
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Supprime une clé (et sa valeur) à partir d'un objet JSON, ou les
        valeurs correspondantes de chaînes à partir d'un tableau JSON.
       </p>
       <p>
        <code class="literal">'{"a": "b", "c": "d"}'::jsonb - 'a'</code>
        → <code class="returnvalue">{"c": "d"}</code>
       </p>
       <p>
        <code class="literal">'["a", "b", "c", "b"]'::jsonb - 'b'</code>
        → <code class="returnvalue">["a", "c"]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">-</code> <code class="type">text[]</code>
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Supprime toutes les clés ou tous les éléments de tableau correspondant
        à partir de l'opérande gauche.
       </p>
       <p>
        <code class="literal">'{"a": "b", "c": "d"}'::jsonb - '{a,c}'::text[]</code>
        → <code class="returnvalue">{}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">-</code> <code class="type">integer</code>
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Supprime l'élément de tableau pour l'index spécifié (les nombres
        négatifs se décomptent à partir de la fin). Renvoie une erreur si la
        valeur JSON n'est pas un tableau.
       </p>
       <p>
        <code class="literal">'["a", "b"]'::jsonb - 1 </code>
        → <code class="returnvalue">["a"]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">#-</code> <code class="type">text[]</code>
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Supprime le champ ou l'élément de tableau sur le chemin indiqué, les
        éléments du chemin pouvant être soit des clés de champ, soit des
        indices de tableau.
       </p>
       <p>
        <code class="literal">'["a", {"b":1}]'::jsonb #- '{1,b}'</code>
        → <code class="returnvalue">["a", {}]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">@?</code> <code class="type">jsonpath</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le chemin JSON renvoie tout élément pour la valeur JSON
        spécifiée ?
       </p>
       <p>
        <code class="literal">'{"a":[1,2,3,4,5]}'::jsonb @? '$.a[*] ? (@ &gt; 2)'</code>
        → <code class="returnvalue">t</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">jsonb</code> <code class="literal">@@</code> <code class="type">jsonpath</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Renvoie le résultat d'une vérification de prédicat du chemin JSON pour
        la valeur JSON indiquée. Seul le premier élément du résultat est pris
        en compte. Si le résultat n'est pas un booléen, alors
        <code class="literal">NULL</code> est renvoyé.
       </p>
       <p>
        <code class="literal">'{"a":[1,2,3,4,5]}'::jsonb @@ '$.a[*] &gt; 2'</code>
        → <code class="returnvalue">t</code>
       </p></td></tr></tbody></table></div></div><br class="table-break" /><div class="note"><h3 class="title">Note</h3><p>
    Les opérateurs <code class="literal">@?</code> et <code class="literal">@@</code> du type
    <code class="type">jsonpath</code> suppriment les erreurs suivantes : champ objet
    ou élément de tableau manquant, type d'élément JSON inattendu, erreurs de
    date/heure ou de numérique. Les fonctions relatives à
    <code class="type">jsonpath</code> décrites ci-dessous peuvent aussi supprimer ce type
    d'erreurs à la demande. Ce comportement pourrait être utile lors de la
    recherche de collections de documents JSON de différentes structures.
   </p></div><p>
   <a class="xref" href="functions-json.html#FUNCTIONS-JSON-CREATION-TABLE" title="Tableau 9.47. Fonctions de création de JSON">Tableau 9.47</a> montre les fonctions
   disponibles pour construire des valeurs <code class="type">json</code> et
   <code class="type">jsonb</code>. Certaines fonctions de cette table ont une clause
   <code class="literal">RETURNING</code>, qui indique le type de données renvoyées.
   Il doit être parmi <code class="type">json</code>, <code class="type">jsonb</code>,
   <code class="type">bytea</code>, un type chaîne de caractères (<code class="type">text</code>,
   <code class="type">char</code>, <code class="type">varchar</code> ou <code class="type">nchar</code>), ou un
   type qui peut être converti en <code class="type">json</code>. Par défaut, le type
   <code class="type">json</code> est renvoyé.
  </p><div class="table" id="FUNCTIONS-JSON-CREATION-TABLE"><p class="title"><strong>Tableau 9.47. Fonctions de création de JSON</strong></p><div class="table-contents"><table class="table" summary="Fonctions de création de JSON" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Fonction
       </p>
       <p>
        Description
       </p>
       <p>
        Exemple(s)
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.5.8.22.8.9.2.2.1.1.1.1" class="indexterm"></a>
        <code class="function">to_json</code> ( <code class="type">anyelement</code> )
        → <code class="returnvalue">json</code>
       </p>
       <p class="func_signature">
        <a id="id-1.5.8.22.8.9.2.2.1.1.2.1" class="indexterm"></a>
        <code class="function">to_jsonb</code> ( <code class="type">anyelement</code> )
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Convertit toute valeur SQL en <code class="type">json</code> ou <code class="type">jsonb</code>.
        Les tableaux et valeurs composites sont convertis récursivement en
        tableaux et en objets (les tableaux multidimensionnels deviennent des
        tableaux de tableaux en JSON). Sinon, s'il existe une conversion entre
        le type de données SQL et <code class="type">json</code>, la fonction de conversion
        sera utilisée pour réaliser la conversion ;<a href="#ftn.id-1.5.8.22.8.9.2.2.1.1.3.4" class="footnote"><sup class="footnote" id="id-1.5.8.22.8.9.2.2.1.1.3.4">[a]</sup></a>
        sinon, une valeur JSON scalaire est produite. Pour tout scalaire autre
        qu'un nombre, un booléen ou une valeur NULL, la représentation
        textuelle sera utilisée avec les échappements nécessaires pour la
        transformer en valeur JSON valide.
       </p>
       <p>
        <code class="literal">to_json('Fred said "Hi."'::text)</code>
        → <code class="returnvalue">"Fred said \"Hi.\""</code>
       </p>
       <p>
        <code class="literal">to_jsonb(row(42, 'Fred said "Hi."'::text))</code>
        → <code class="returnvalue">{"f1": 42, "f2": "Fred said \"Hi.\""}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.5.8.22.8.9.2.2.2.1.1.1" class="indexterm"></a>
        <code class="function">array_to_json</code> ( <code class="type">anyarray</code> [<span class="optional">, <code class="type">boolean</code> </span>] )
        → <code class="returnvalue">json</code>
       </p>
       <p>
        Convertit un tableau SQL en tableau JSON. Le comportement est le même
        que <code class="function">to_json</code> sauf que des sauts de ligne seront
        ajoutés entre les éléments de tableau de haut niveau si le paramètre
        booléen optionnel vaut true.
       </p>
       <p>
        <code class="literal">array_to_json('{{1,5},{99,100}}'::int[])</code>
        → <code class="returnvalue">[[1,5],[99,100]]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.5.8.22.8.9.2.2.3.1.1.1" class="indexterm"></a>
         <code class="function">json_array</code> (
         [<span class="optional"> { <em class="replaceable"><code>value_expression</code></em> [<span class="optional"> <code class="literal">FORMAT JSON</code> </span>] } [<span class="optional">, ...</span>] </span>]
         [<span class="optional"> { <code class="literal">NULL</code> | <code class="literal">ABSENT</code> } <code class="literal">ON NULL</code> </span>]
         [<span class="optional"> <code class="literal">RETURNING</code> <em class="replaceable"><code>data_type</code></em> [<span class="optional"> <code class="literal">FORMAT JSON</code> [<span class="optional"> <code class="literal">ENCODING UTF8</code> </span>] </span>] </span>])
        </p>
        <p class="func_signature">
         <code class="function">json_array</code> (
         [<span class="optional"> <em class="replaceable"><code>query_expression</code></em> </span>]
         [<span class="optional"> <code class="literal">RETURNING</code> <em class="replaceable"><code>data_type</code></em> [<span class="optional"> <code class="literal">FORMAT JSON</code> [<span class="optional"> <code class="literal">ENCODING UTF8</code> </span>] </span>] </span>])
        </p>
        <p>
         Construit un tableau JSON à partir d'une série de paramètres
         <em class="replaceable"><code>value_expression</code></em> ou à partir des résultats
         de <em class="replaceable"><code>query_expression</code></em>, qui doit être une
         requête SELECT renvoyant une seule colonne. Si
         <code class="literal">ABSENT ON NULL</code> est précisé, les valeurs NULL sont
         ignorées. C'est toujours le cas si une
         <em class="replaceable"><code>query_expression</code></em> est utilisée.
        </p>
        <p>
         <code class="literal">json_array(1,true,json '{"a":null}')</code>
         → <code class="returnvalue">[1, true, {"a":null}]</code>
        </p>
        <p>
         <code class="literal">json_array(SELECT * FROM (VALUES(1),(2)) t)</code>
         → <code class="returnvalue">[1, 2]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.5.8.22.8.9.2.2.4.1.1.1" class="indexterm"></a>
        <code class="function">row_to_json</code> ( <code class="type">record</code> [<span class="optional">, <code class="type">boolean</code> </span>] )
        → <code class="returnvalue">json</code>
       </p>
       <p>
        Convertit une valeur composite SQL en objet JSON. Le comportement est
        le même que <code class="function">to_json</code> sauf que des sauts de ligne
        seront ajoutés entre les éléments de tableau de haut niveau si le
        paramètre booléen optionnel vaut true.
       </p>
       <p>
        <code class="literal">row_to_json(row(1,'foo'))</code>
        → <code class="returnvalue">{"f1":1,"f2":"foo"}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.5.8.22.8.9.2.2.5.1.1.1" class="indexterm"></a>
        <code class="function">json_build_array</code> ( <code class="literal">VARIADIC</code> <code class="type">"any"</code> )
        → <code class="returnvalue">json</code>
       </p>
       <p class="func_signature">
        <a id="id-1.5.8.22.8.9.2.2.5.1.2.1" class="indexterm"></a>
        <code class="function">jsonb_build_array</code> ( <code class="literal">VARIADIC</code> <code class="type">"any"</code> )
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Construit un tableau JSON avec des types potentiellement hétérogènes à
        partir d'une liste d'arguments de longueur variable. Chaque argument
        est converti avec la fonction <code class="function">to_json</code> ou
        <code class="function">to_jsonb</code>.
       </p>
       <p>
        <code class="literal">json_build_array(1, 2, 'foo',4,5)</code>
        → <code class="returnvalue">[1, 2, "foo", 4, 5]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.5.8.22.8.9.2.2.6.1.1.1" class="indexterm"></a>
        <code class="function">json_build_object</code> ( <code class="literal">VARIADIC</code> <code class="type">"any"</code> )
        → <code class="returnvalue">json</code>
       </p>
       <p class="func_signature">
        <a id="id-1.5.8.22.8.9.2.2.6.1.2.1" class="indexterm"></a>
        <code class="function">jsonb_build_object</code> ( <code class="literal">VARIADIC</code> <code class="type">"any"</code> )
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Construit un objet JSON à partir d'une liste d'arguments de longueur
        indéfinie. Par convention, la liste d'arguments consiste en des clés
        et valeurs en alternance. Les arguments clés sont convertis en
        texte ; les arguments valeurs sont convertis via les fonctions
        <code class="function">to_json</code> ou <code class="function">to_jsonb</code>.
       </p>
       <p>
        <code class="literal">json_build_object('foo', 1, 2, row(3, 'bar'))</code>
        → <code class="returnvalue">{"foo" : 1, "2" : {"f1":3,"f2":"bar"}}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
         <a id="id-1.5.8.22.8.9.2.2.7.1.1.1" class="indexterm"></a>
         <code class="function">json_object</code> (
         [<span class="optional"> { <em class="replaceable"><code>key_expression</code></em> { <code class="literal">VALUE</code> | ':' }
          <em class="replaceable"><code>value_expression</code></em> [<span class="optional"> <code class="literal">FORMAT JSON</code> [<span class="optional"> <code class="literal">ENCODING UTF8</code> </span>] </span>] }[<span class="optional">, ...</span>] </span>]
         [<span class="optional"> { <code class="literal">NULL</code> | <code class="literal">ABSENT</code> } <code class="literal">ON NULL</code> </span>]
         [<span class="optional"> { <code class="literal">WITH</code> | <code class="literal">WITHOUT</code> } <code class="literal">UNIQUE</code> [<span class="optional"> <code class="literal">KEYS</code> </span>] </span>]
         [<span class="optional"> <code class="literal">RETURNING</code> <em class="replaceable"><code>data_type</code></em> [<span class="optional"> <code class="literal">FORMAT JSON</code> [<span class="optional"> <code class="literal">ENCODING UTF8</code> </span>] </span>] </span>])
        </p>
        <p>
         Construit un objet avec toutes les paires clé/valeur données ou un
         objet vide si aucune n'est donnée.
         <em class="replaceable"><code>key_expression</code></em> est une expression scalaire
         définissant la clé <acronym class="acronym">JSON</acronym>, qui est convertie dans le
         type <code class="type">text</code>. Elle ne peut pas être
         <code class="literal">NULL</code> et elle ne peut pas appartenir à un type qui a
         une conversion vers le type <code class="type">json</code>. Si
         <code class="literal">WITH UNIQUE KEYS</code> est indiqué, il ne doit pas y avoir
         de <em class="replaceable"><code>key_expression</code></em> dupliqué. Toute paire
         pour laquelle <em class="replaceable"><code>value_expression</code></em> vaut
         <code class="literal">NULL</code> est omise de la sortie si
         <code class="literal">ABSENT ON NULL</code> est indiquée ;
         si <code class="literal">NULL ON NULL</code> est indiquée ou si la clause est
         est omise, la clé est inclue avec la valeur <code class="literal">NULL</code>.
        </p>
        <p>
         <code class="literal">json_object('code' VALUE 'P123', 'title': 'Jaws')</code>
         → <code class="returnvalue">{"code" : "P123", "title" : "Jaws"}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.5.8.22.8.9.2.2.8.1.1.1" class="indexterm"></a>
        <code class="function">json_object</code> ( <code class="type">text[]</code> )
        → <code class="returnvalue">json</code>
       </p>
       <p class="func_signature">
        <a id="id-1.5.8.22.8.9.2.2.8.1.2.1" class="indexterm"></a>
        <code class="function">jsonb_object</code> ( <code class="type">text[]</code> )
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Construit un objet JSON à partir d'un tableau de texte. Le tableau
        doit avoir soit exactement une dimension avec un nombre pair de
        membres, auquel cas ils sont pris comme des paires alternantes
        clé/valeur, ou deux dimensions de telle façon que le tableau interne a
        exactement deux éléments, pris comme une paire clé/valeur. Toutes les
        valeurs sont converties en chaîne JSON.
       </p>
       <p>
        <code class="literal">json_object('{a, 1, b, "def", c, 3.5}')</code>
        → <code class="returnvalue">{"a" : "1", "b" : "def", "c" : "3.5"}</code>
       </p>
        <p><code class="literal">json_object('{{a, 1}, {b, "def"}, {c, 3.5}}')</code>
        → <code class="returnvalue">{"a" : "1", "b" : "def", "c" : "3.5"}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">json_object</code> ( <em class="parameter"><code>keys</code></em> <code class="type">text[]</code>, <em class="parameter"><code>values</code></em> <code class="type">text[]</code> )
        → <code class="returnvalue">json</code>
       </p>
       <p class="func_signature">
        <code class="function">jsonb_object</code> ( <em class="parameter"><code>keys</code></em> <code class="type">text[]</code>, <em class="parameter"><code>values</code></em> <code class="type">text[]</code> )
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Cette forme de <code class="function">json_object</code> prend les clés et
        valeurs à partir de tableaux de texte séparés. Pour le reste, elle est
        identique à la forme à un argument.
       </p>
       <p>
        <code class="literal">json_object('{a, b}', '{1,2}')</code>
        → <code class="returnvalue">{"a": "1", "b": "2"}</code>
       </p></td></tr></tbody><tbody class="footnotes"><tr><td colspan="1"><div id="ftn.id-1.5.8.22.8.9.2.2.1.1.3.4" class="footnote"><p><a href="#id-1.5.8.22.8.9.2.2.1.1.3.4" class="para"><sup class="para">[a] </sup></a>
          Par exemple, l'extension <a class="xref" href="hstore.html" title="F.18. hstore -- type de données clé/valeur hstore">hstore</a> contient une
          conversion de <code class="type">hstore</code> vers <code class="type">json</code>, pour que
          les valeurs <code class="type">hstore</code> converties par les fonctions de
          création JSON soient représentées en tant qu'objets JSON, et non pas
          comme des valeurs de type chaîne de caractères.
         </p></div></td></tr></tbody></table></div></div><br class="table-break" /><p>
   <a class="xref" href="functions-json.html#FUNCTIONS-SQLJSON-MISC" title="Tableau 9.48. Fonctions de test SQL/JSON">Tableau 9.48</a> détaille les possibilités de
   SQL/JSON pour tester du JSON.
  </p><div class="table" id="FUNCTIONS-SQLJSON-MISC"><p class="title"><strong>Tableau 9.48. Fonctions de test SQL/JSON</strong></p><div class="table-contents"><table class="table" summary="Fonctions de test SQL/JSON" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Fonction
       </p>
       <p>
        Description
       </p>
       <p>
        Exemple(s)
      </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.5.8.22.8.11.2.2.1.1.1.1" class="indexterm"></a>
        <em class="replaceable"><code>expression</code></em> <code class="literal">IS</code> [<span class="optional"> <code class="literal">NOT</code> </span>] <code class="literal">JSON</code>
        [<span class="optional"> { <code class="literal">VALUE</code> | <code class="literal">SCALAR</code> | <code class="literal">ARRAY</code> | <code class="literal">OBJECT</code> } </span>]
        [<span class="optional"> { <code class="literal">WITH</code> | <code class="literal">WITHOUT</code> } <code class="literal">UNIQUE</code> [<span class="optional"> <code class="literal">KEYS</code> </span>] </span>]
       </p>
       <p>
        Ce prédicat teste si <em class="replaceable"><code>expression</code></em> peut être
        analysé comme du JSON, possiblement d'un type indiqué. Si
        <code class="literal">SCALAR</code>, <code class="literal">ARRAY</code> ou
        <code class="literal">OBJECT</code> est précisé, le test revient à savoir si le
        JSON est de ce type spécifique. Si
        <code class="literal">WITH UNIQUE KEYS</code> est précisé, alors tout objet dans
        l'<em class="replaceable"><code>expression</code></em> est aussi testé pour voir s'il
        contient des clés dupliquées.
       </p>
       <p>
</p><pre class="programlisting">
SELECT js,
  js IS JSON "json?",
  js IS JSON SCALAR "scalar?",
  js IS JSON OBJECT "object?",
  js IS JSON ARRAY "array?"
FROM (VALUES
      ('123'), ('"abc"'), ('{"a": "b"}'), ('[1,2]'),('abc')) foo(js);
     js     | json? | scalar? | object? | array?
------------+-------+---------+---------+--------
 123        | t     | t       | f       | f
 "abc"      | t     | t       | f       | f
 {"a": "b"} | t     | f       | t       | f
 [1,2]      | t     | f       | f       | t
 abc        | f     | f       | f       | f
</pre><p>
       </p>
       <p>
</p><pre class="programlisting">
SELECT js,
  js IS JSON OBJECT "object?",
  js IS JSON ARRAY "array?",
  js IS JSON ARRAY WITH UNIQUE KEYS "array w. UK?",
  js IS JSON ARRAY WITHOUT UNIQUE KEYS "array w/o UK?"
FROM (VALUES ('[{"a":"1"},
 {"b":"2","b":"3"}]')) foo(js);
-[ RECORD 1 ]-+--------------------
js            | [{"a":"1"},        +
              |  {"b":"2","b":"3"}]
object?       | f
array?        | t
array w. UK?  | f
array w/o UK? | t
</pre><p>
      </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   <a class="xref" href="functions-json.html#FUNCTIONS-JSON-PROCESSING-TABLE" title="Tableau 9.49. Fonctions de traitement JSON">Tableau 9.49</a> montre les fonctions
   disponibles pour le traitement de valeurs <code class="type">json</code> et
   <code class="type">jsonb</code>.
  </p><div class="table" id="FUNCTIONS-JSON-PROCESSING-TABLE"><p class="title"><strong>Tableau 9.49. Fonctions de traitement JSON</strong></p><div class="table-contents"><table class="table" summary="Fonctions de traitement JSON" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Fonction
       </p>
       <p>
        Description
       </p>
       <p>
        Exemple(s)
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.5.8.22.8.13.2.2.1.1.1.1" class="indexterm"></a>
        <code class="function">json_array_elements</code> ( <code class="type">json</code> )
        → <code class="returnvalue">setof json</code>
       </p>
       <p class="func_signature">
        <a id="id-1.5.8.22.8.13.2.2.1.1.2.1" class="indexterm"></a>
        <code class="function">jsonb_array_elements</code> ( <code class="type">jsonb</code> )
        → <code class="returnvalue">setof jsonb</code>
       </p>
       <p>
        Étend le tableau JSON de haut niveau en un ensemble de valeurs JSON.
       </p>
       <p>
        <code class="literal">select * from json_array_elements('[1,true, [2,false]]')</code>
        → <code class="returnvalue"></code>
</p><pre class="programlisting">
   value
-----------
 1
 true
 [2,false]
       </pre><p>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.2.1.1.1" class="indexterm"></a>
       <code class="function">json_array_elements_text</code> ( <code class="type">json</code> )
       → <code class="returnvalue">setof text</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.2.1.2.1" class="indexterm"></a>
       <code class="function">jsonb_array_elements_text</code> ( <code class="type">jsonb</code> )
       → <code class="returnvalue">setof text</code>
      </p>
      <p>
       Étend le tableau JSON de haut niveau en un ensemble de valeurs de type
       <code class="type">text</code>.
      </p>
      <p>
       <code class="literal">select * from json_array_elements_text('["foo", "bar"]')</code>
       → <code class="returnvalue"></code>
       </p><pre class="programlisting">
   value
-----------
 foo
 bar
       </pre><p>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.3.1.1.1" class="indexterm"></a>
       <code class="function">json_array_length</code> ( <code class="type">json</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.3.1.2.1" class="indexterm"></a>
       <code class="function">jsonb_array_length</code> ( <code class="type">jsonb</code> )
       → <code class="returnvalue">integer</code>
      </p>
      <p>
       Renvoie le nombre d'éléments dans le tableau JSON de haut niveau.
      </p>
      <p>
       <code class="literal">json_array_length('[1,2,3,{"f1":1,"f2":[5,6]},4]')</code>
       → <code class="returnvalue">5</code>
      </p>
      <p>
       <code class="literal">jsonb_array_length('[]')</code>
       → <code class="returnvalue">0</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.4.1.1.1" class="indexterm"></a>
       <code class="function">json_each</code> ( <code class="type">json</code> )
       → <code class="returnvalue">setof record</code>
       ( <em class="parameter"><code>key</code></em> <code class="type">text</code>,
       <em class="parameter"><code>value</code></em> <code class="type">json</code> )
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.4.1.2.1" class="indexterm"></a>
       <code class="function">jsonb_each</code> ( <code class="type">jsonb</code> )
       → <code class="returnvalue">setof record</code>
       ( <em class="parameter"><code>key</code></em> <code class="type">text</code>,
       <em class="parameter"><code>value</code></em> <code class="type">jsonb</code> )
      </p>
      <p>
       Étend l'objet JSON de haut niveau en un ensemble de paires clé/valeur.
      </p>
      <p>
       <code class="literal">select * from json_each('{"a":"foo", "b":"bar"}')</code>
       → <code class="returnvalue"></code>
       </p><pre class="programlisting">
 key | value
-----+-------
 a   | "foo"
 b   | "bar"
       </pre><p>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.5.1.1.1" class="indexterm"></a>
       <code class="function">json_each_text</code> ( <code class="type">json</code> )
       → <code class="returnvalue">setof record</code>
       ( <em class="parameter"><code>key</code></em> <code class="type">text</code>,
       <em class="parameter"><code>value</code></em> <code class="type">text</code> )
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.5.1.2.1" class="indexterm"></a>
       <code class="function">jsonb_each_text</code> ( <code class="type">jsonb</code> )
       → <code class="returnvalue">setof record</code>
       ( <em class="parameter"><code>key</code></em> <code class="type">text</code>,
       <em class="parameter"><code>value</code></em> <code class="type">text</code> )
      </p>
      <p>
       Étend l'objet JSON de haut niveau en un ensemble de paires clé/valeur.
       Les <em class="parameter"><code>value</code></em> renvoyées seront de type
       <code class="type">text</code>.
      </p>
      <p>
       <code class="literal">select * from json_each_text('{"a":"foo", "b":"bar"}')</code>
       → <code class="returnvalue"></code>
       </p><pre class="programlisting">
 key | value
-----+-------
 a   | foo
 b   | bar
       </pre><p>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.6.1.1.1" class="indexterm"></a>
       <code class="function">json_extract_path</code> ( <em class="parameter"><code>from_json</code></em> <code class="type">json</code>, <code class="literal">VARIADIC</code> <em class="parameter"><code>path_elems</code></em> <code class="type">text[]</code> )
       → <code class="returnvalue">json</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.6.1.2.1" class="indexterm"></a>
       <code class="function">jsonb_extract_path</code> ( <em class="parameter"><code>from_json</code></em> <code class="type">jsonb</code>, <code class="literal">VARIADIC</code> <em class="parameter"><code>path_elems</code></em> <code class="type">text[]</code> )
       → <code class="returnvalue">jsonb</code>
      </p>
      <p>
       Extrait un sous-objet JSON au chemin spécifié. (Ceci est
       fonctionnellement équivalent à l'opérateur <code class="literal">#&gt;</code>,
       mais écrire le chemin sous la forme d'une liste peut être plus
       agréable dans certains cas.)
      </p>
      <p>
       <code class="literal">json_extract_path('{"f2":{"f3":1},"f4":{"f5":99,"f6":"foo"}}', 'f4', 'f6')</code>
       → <code class="returnvalue">"foo"</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.7.1.1.1" class="indexterm"></a>
       <code class="function">json_extract_path_text</code> ( <em class="parameter"><code>from_json</code></em> <code class="type">json</code>, <code class="literal">VARIADIC</code> <em class="parameter"><code>path_elems</code></em> <code class="type">text[]</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.7.1.2.1" class="indexterm"></a>
       <code class="function">jsonb_extract_path_text</code> ( <em class="parameter"><code>from_json</code></em> <code class="type">jsonb</code>, <code class="literal">VARIADIC</code> <em class="parameter"><code>path_elems</code></em> <code class="type">text[]</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Extrait le sous-objet JSON au chemin spécifié sous la forme d'un
       <code class="type">text</code>. (Ceci est équivalent fonctionnement à l'opérateur
       <code class="literal">#&gt;&gt;</code>.)
      </p>
      <p>
       <code class="literal">json_extract_path_text('{"f2":{"f3":1},"f4":{"f5":99,"f6":"foo"}}', 'f4', 'f6')</code>
       → <code class="returnvalue">foo</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.8.1.1.1" class="indexterm"></a>
       <code class="function">json_object_keys</code> ( <code class="type">json</code> )
       → <code class="returnvalue">setof text</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.8.1.2.1" class="indexterm"></a>
       <code class="function">jsonb_object_keys</code> ( <code class="type">jsonb</code> )
       → <code class="returnvalue">setof text</code>
      </p>
      <p>
       Renvoie l'ensemble de clés dans l'objet JSON de haut niveau.
      </p>
      <p>
       <code class="literal">select * from json_object_keys('{"f1":"abc","f2":{"f3":"a", "f4":"b"}}')</code>
       → <code class="returnvalue"></code>
       </p><pre class="programlisting">
 json_object_keys
------------------
 f1
 f2
       </pre><p>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.9.1.1.1" class="indexterm"></a>
       <code class="function">json_populate_record</code> ( <em class="parameter"><code>base</code></em> <code class="type">anyelement</code>, <em class="parameter"><code>from_json</code></em> <code class="type">json</code> )
       → <code class="returnvalue">anyelement</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.9.1.2.1" class="indexterm"></a>
       <code class="function">jsonb_populate_record</code> ( <em class="parameter"><code>base</code></em> <code class="type">anyelement</code>, <em class="parameter"><code>from_json</code></em> <code class="type">jsonb</code> )
       → <code class="returnvalue">anyelement</code>
      </p>
      <p>
       Étend l'objet JSON de haut niveau en une ligne ayant le type composite
       de l'argument <em class="parameter"><code>base</code></em>. L'objet JSON est parcouru
       pour y trouver les champs dont le nom correspond aux noms de colonnes
       du type de la ligne en sortie, et leurs valeurs sont insérées dans ces
       colonnes en sortie. (Les champs qui ne correspondent à aucun nom de
       colonne en sortie sont ignorés.) Dans le cas d'une utilisation
       typique, la valeur de <em class="parameter"><code>base</code></em> est simplement
       <code class="literal">NULL</code>, ce qui signifie que toute colonne en sortie
       qui ne correspond pas à un champ d'objet sera remplie avec un NULL.
       Néanmoins, si <em class="parameter"><code>base</code></em> ne vaut pas
       <code class="literal">NULL</code>, alors les valeurs qu'il contient seront
       utilisées pour les colonnes sans correspondance.
      </p>
      <p>
       Pour convertir une valeur JSON au type SQL d'une colonne en sortie,
       les règles suivantes sont appliquées sur cette séquence :
       </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: disc; "><li class="listitem"><p>
          Une valeur JSON null est convertie en NULL SQL dans tous les cas.
         </p></li><li class="listitem"><p>
          Si la colonne en sortie est de type <code class="type">json</code> ou
          <code class="type">jsonb</code>, la valeur JSON est reproduite exactement.
         </p></li><li class="listitem"><p>
          Si la colonne en sortie est un type (de ligne) composite, et que la
          valeur JSON est un objet JSON, les champs de l'objet sont convertis
          en colonnes du type de ligne par application récursive de ces
          règles.
         </p></li><li class="listitem"><p>
          De la même façon, si la colonne en sortie est un type tableau et que
          la valeur JSON est un tableau JSON, les éléments du tableau JSON
          sont convertis en éléments du tableau en sortie par application
          récursive de ces règles.
         </p></li><li class="listitem"><p>
          Sinon, si la valeur JSON est une chaîne, le contenu de la chaîne
          est donné à la fonction de conversion en entrée pour le type de
          données de la colonne.
         </p></li><li class="listitem"><p>
          Sinon, la représentation textuelle habituelle de la valeur JSON est
          envoyée à la fonction de conversion en entrée pour le type de
          données de la colonne.
         </p></li></ul></div><p>
      </p>
      <p>
       Bien que l'exemple ci-dessous utilise une valeur constante JSON, une
       utilisation typique serait de référencer une colonne <code class="type">json</code>
       ou <code class="type">jsonb</code> latéralement d'une autre table dans la clause
       <code class="literal">FROM</code> de la requête. Écrire
       <code class="function">json_populate_record</code> dans la clause
       <code class="literal">FROM</code> est une bonne pratique, car toutes les colonnes
       extraites sont utilisables sans avoir à faire des appels dupliqués à
       la fonction.
      </p>
      <p>
       <code class="literal">create type subrowtype as (d int, e text);</code>
       <code class="literal">create type myrowtype as (a int, b text[], c subrowtype);</code>
      </p>
      <p>
       <code class="literal">select * from json_populate_record(null::myrowtype,
        '{"a": 1, "b": ["2", "a b"], "c": {"d": 4, "e": "a  b c"}, "x": "foo"}')</code>
       → <code class="returnvalue"></code>
       </p><pre class="programlisting">
 a |   b       |      c
---+-----------+-------------
 1 | {2,"a b"} | (4,"a b c")
       </pre><p>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.10.1.1.1" class="indexterm"></a>
       <code class="function">json_populate_recordset</code> ( <em class="parameter"><code>base</code></em> <code class="type">anyelement</code>, <em class="parameter"><code>from_json</code></em> <code class="type">json</code> )
       → <code class="returnvalue">setof anyelement</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.10.1.2.1" class="indexterm"></a>
       <code class="function">jsonb_populate_recordset</code> ( <em class="parameter"><code>base</code></em> <code class="type">anyelement</code>, <em class="parameter"><code>from_json</code></em> <code class="type">jsonb</code> )
       → <code class="returnvalue">setof anyelement</code>
      </p>
      <p>
       Étend le tableau JSON de haut niveau composé d'objets en un ensemble
       de lignes ayant le type composite de l'argument
       <em class="parameter"><code>base</code></em>. Chaque élément du tableau JSON est traité
       comme décrit ci-dessus pour
       <code class="function">json[b]_populate_record</code>.
      </p>
      <p>
       <code class="literal">create type twoints as (a int, b int);</code>
      </p>
      <p>
       <code class="literal">select * from json_populate_recordset(null::twoints, '[{"a":1,"b":2}, {"a":3,"b":4}]')</code>
       → <code class="returnvalue"></code>
       </p><pre class="programlisting">
 a | b
---+---
 1 | 2
 3 | 4
       </pre><p>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.11.1.1.1" class="indexterm"></a>
       <code class="function">json_to_record</code> ( <code class="type">json</code> )
       → <code class="returnvalue">record</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.11.1.2.1" class="indexterm"></a>
       <code class="function">jsonb_to_record</code> ( <code class="type">jsonb</code> )
       → <code class="returnvalue">record</code>
      </p>
      <p>
       Étend l'objet JSON de haut niveau en une ligne ayant le type composite
       défini par une clause <code class="literal">AS</code>. (Comme avec toutes les
       fonctions renvoyant <code class="type">record</code>, la requête appelante doit
       explicitement définir la structure de l'enregistrement avec une clause
       <code class="literal">AS</code>.) L'enregistrement en sortie est rempli avec les
       champs de l'objet JSON, de la même façon que décrite ci-dessus pour
       <code class="function">json[b]_populate_record</code>. Comme il n'existe aucune
       valeur record en entrée, les colonnes sans correspondance sont
       remplies avec des NULL.
      </p>
      <p>
       <code class="literal">create type myrowtype as (a int, b text);</code>
      </p>
      <p>
       <code class="literal">select * from json_to_record('{"a":1, "b":[1,2,3], "c":[1,2,3], "e":"bar", "r": {"a": 123, "b": "a b c"}}') as x(a int, b text, c int[], d text, r myrowtype)</code>
       → <code class="returnvalue"></code>
       </p><pre class="programlisting">
 a |    b    |    c    | d |       r
---+---------+---------+---+---------------
 1 | [1,2,3] | {1,2,3} |   | (123,"a b c")
       </pre><p>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.12.1.1.1" class="indexterm"></a>
       <code class="function">json_to_recordset</code> ( <code class="type">json</code> )
       → <code class="returnvalue">setof record</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.12.1.2.1" class="indexterm"></a>
       <code class="function">jsonb_to_recordset</code> ( <code class="type">jsonb</code> )
       → <code class="returnvalue">setof record</code>
      </p>
      <p>
       Étend le tableau JSON de haut niveau composé d'objets en un ensemble
       de lignes ayant le type composite défini par une clause
       <code class="literal">AS</code>. (Comme avec toutes les fonctions renvoyant
       <code class="type">record</code>, la requête appelante doit explicitement définir
       la structure de l'enregistrement avec une clause
       <code class="literal">AS</code>.) Chaque élément du tableau JSON est traité
       comme décrit ci-dessus pour
       <code class="function">json[b]_populate_record</code>.
      </p>
      <p>
       <code class="literal">select * from json_to_recordset('[{"a":1,"b":"foo"}, {"a":"2","c":"bar"}]') as x(a int, b text)</code>
       → <code class="returnvalue"></code>
       </p><pre class="programlisting">
 a |  b
---+-----
 1 | foo
 2 |
       </pre><p>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.13.1.1.1" class="indexterm"></a>
       <code class="function">jsonb_set</code> ( <em class="parameter"><code>target</code></em> <code class="type">jsonb</code>, <em class="parameter"><code>path</code></em> <code class="type">text[]</code>, <em class="parameter"><code>new_value</code></em> <code class="type">jsonb</code> [<span class="optional">, <em class="parameter"><code>create_if_missing</code></em> <code class="type">boolean</code> </span>] )
       → <code class="returnvalue">jsonb</code>
      </p>
      <p>
       Renvoie <em class="parameter"><code>target</code></em> avec l'élément désigné par
       <em class="parameter"><code>path</code></em> remplacé par
       <em class="parameter"><code>new_value</code></em> ou avec
       <em class="parameter"><code>new_value</code></em> ajouté si
       <em class="parameter"><code>create_if_missing</code></em> vaut true (ce qui est la
       valeur par défaut) et si l'élément désigné par
       <em class="parameter"><code>path</code></em> n'existe pas. Toutes les étapes
       précédentes dans le chemin doivent exister, sinon le
       <em class="parameter"><code>target</code></em> est renvoyé intact. Comme avec les
       opérateurs orientés chemin, les entiers négatifs qui apparaissent dans
       <em class="parameter"><code>path</code></em> se décomptent à partir de la fin des
       tableaux JSON. Si l'étape du dernier chemin est un index inexistant
       (hors limite) du tableau et si
       <em class="parameter"><code>create_if_missing</code></em> vaut true, la nouvelle valeur
       est ajoutée au début du tableau si l'index est négatif et à la fin du
       tableau s'il est positif.
      </p>
      <p>
       <code class="literal">jsonb_set('[{"f1":1,"f2":null},2,null,3]', '{0,f1}','[2,3,4]', false)</code>
       → <code class="returnvalue">[{"f1": [2, 3, 4], "f2": null}, 2, null, 3]</code>
      </p>
      <p>
       <code class="literal">jsonb_set('[{"f1":1,"f2":null},2]', '{0,f3}', '[2,3,4]')</code>
       → <code class="returnvalue">[{"f1": 1, "f2": null, "f3": [2, 3, 4]}, 2]</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.14.1.1.1" class="indexterm"></a>
       <code class="function">jsonb_set_lax</code> ( <em class="parameter"><code>target</code></em> <code class="type">jsonb</code>, <em class="parameter"><code>path</code></em> <code class="type">text[]</code>, <em class="parameter"><code>new_value</code></em> <code class="type">jsonb</code> [<span class="optional">, <em class="parameter"><code>create_if_missing</code></em> <code class="type">boolean</code> [<span class="optional">, <em class="parameter"><code>null_value_treatment</code></em> <code class="type">text</code> </span>]</span>] )
       → <code class="returnvalue">jsonb</code>
      </p>
      <p>
       Si <em class="parameter"><code>new_value</code></em> n'est pas <code class="literal">NULL</code>,
       se comporte de façon identique à <code class="literal">jsonb_set</code>. Sinon
       se comporte suivant la valeur de
       <em class="parameter"><code>null_value_treatment</code></em> qui doit être parmi
       <code class="literal">'raise_exception'</code>,
       <code class="literal">'use_json_null'</code>, <code class="literal">'delete_key'</code> ou
       <code class="literal">'return_target'</code>. Par défaut, il s'agit de
       <code class="literal">'use_json_null'</code>.
      </p>
      <p>
       <code class="literal">jsonb_set_lax('[{"f1":1,"f2":null},2,null,3]', '{0,f1}', null)</code>
       → <code class="returnvalue">[{"f1": null, "f2": null}, 2, null, 3]</code>
      </p>
      <p>
       <code class="literal">jsonb_set_lax('[{"f1":99,"f2":null},2]', '{0,f3}', null, true, 'return_target')</code>
       → <code class="returnvalue">[{"f1": 99, "f2": null}, 2]</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.15.1.1.1" class="indexterm"></a>
       <code class="function">jsonb_insert</code> ( <em class="parameter"><code>target</code></em> <code class="type">jsonb</code>, <em class="parameter"><code>path</code></em> <code class="type">text[]</code>, <em class="parameter"><code>new_value</code></em> <code class="type">jsonb</code> [<span class="optional">, <em class="parameter"><code>insert_after</code></em> <code class="type">boolean</code> </span>] )
       → <code class="returnvalue">jsonb</code>
      </p>
      <p>
       Renvoie <em class="parameter"><code>target</code></em> avec
       <em class="parameter"><code>new_value</code></em> inséré. Si l'élément désigné par
       <em class="parameter"><code>path</code></em> est un élément de tableau,
       <em class="parameter"><code>new_value</code></em> sera inséré avant cet élément si
       <em class="parameter"><code>insert_after</code></em> vaut false (ce qui est la valeur
       par défaut) ou après si <em class="parameter"><code>insert_after</code></em> vaut true.
       Si l'élément désigné par <em class="parameter"><code>path</code></em> est un champ
       objet, <em class="parameter"><code>new_value</code></em> sera inséré seulement si
       l'objet ne contient pas déjà cette clé. Toutes les étapes précédentes
       dans le chemin doivent exister, sinon <em class="parameter"><code>target</code></em>
       est renvoyé non modifié. Comme avec les opérateurs orientés chemin,
       les nombres négatifs qui apparaissent dans <em class="parameter"><code>path</code></em>
       sont décomptés à partir de la fin des tableaux JSON. Si la dernière
       étape du chemin est un index hors limite de tableau, la nouvelle
       valeur est ajoutée au début du tableau si l'index est négatif ou à la
       fin du tableau s'il est positif.
      </p>
      <p>
       <code class="literal">jsonb_insert('{"a": [0,1,2]}', '{a, 1}', '"new_value"')</code>
       → <code class="returnvalue">{"a": [0, "new_value", 1, 2]}</code>
      </p>
      <p>
       <code class="literal">jsonb_insert('{"a": [0,1,2]}', '{a, 1}', '"new_value"', true)</code>
       → <code class="returnvalue">{"a": [0, 1, "new_value", 2]}</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.16.1.1.1" class="indexterm"></a>
       <code class="function">json_strip_nulls</code> ( <code class="type">json</code> )
       → <code class="returnvalue">json</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.16.1.2.1" class="indexterm"></a>
       <code class="function">jsonb_strip_nulls</code> ( <code class="type">jsonb</code> )
       → <code class="returnvalue">jsonb</code>
      </p>
      <p>
       Supprime tous les champs objets ayant des valeurs NULL à partir de la
       valeur JSON donnée, de façon récurvise. Les valeurs NULL qui ne sont
       pas des champs objets ne sont pas touchées.
      </p>
      <p>
       <code class="literal">json_strip_nulls('[{"f1":1, "f2":null}, 2, null, 3]')</code>
       → <code class="returnvalue">[{"f1":1},2,null,3]</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.17.1.1.1" class="indexterm"></a>
       <code class="function">jsonb_path_exists</code> ( <em class="parameter"><code>target</code></em> <code class="type">jsonb</code>, <em class="parameter"><code>path</code></em> <code class="type">jsonpath</code> [<span class="optional">, <em class="parameter"><code>vars</code></em> <code class="type">jsonb</code> [<span class="optional">, <em class="parameter"><code>silent</code></em> <code class="type">boolean</code> </span>]</span>] )
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Vérifie si le chemin JSON renvoie des éléments de la valeur JSON
       spécifiée. Si l'argument <em class="parameter"><code>vars</code></em> est indiqué, il
       doit correspondre à un objet JSON, et ses champs fournissent des
       valeurs nommées à substituer dans l'expression <code class="type">jsonpath</code>.
       Si l'argument <em class="parameter"><code>silent</code></em> est indiqué et vaut
       <code class="literal">true</code>, la fonction supprime les mêmes erreurs que
       les opérateurs <code class="literal">@?</code> et <code class="literal">@@</code>.
      </p>
      <p>
       <code class="literal">jsonb_path_exists('{"a":[1,2,3,4,5]}', '$.a[*] ? (@ &gt;= $min &amp;&amp; @ &lt;= $max)', '{"min":2,"max":4}')</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.18.1.1.1" class="indexterm"></a>
       <code class="function">jsonb_path_match</code> ( <em class="parameter"><code>target</code></em> <code class="type">jsonb</code>, <em class="parameter"><code>path</code></em> <code class="type">jsonpath</code> [<span class="optional">, <em class="parameter"><code>vars</code></em> <code class="type">jsonb</code> [<span class="optional">, <em class="parameter"><code>silent</code></em> <code class="type">boolean</code> </span>]</span>] )
       → <code class="returnvalue">boolean</code>
      </p>
      <p>
       Renvoie le résultat de la vérification d'un prédicat de chemin JSON
       pour la valeur JSON spécifiée. Seul le premier élément du résultat est
       pris en compte. Si le résultat n'est pas un booléen, alors
       <code class="literal">NULL</code> est renvoyé. Les arguments optionnels
       <em class="parameter"><code>vars</code></em> et <em class="parameter"><code>silent</code></em> agissent
       de la même façon que pour <code class="function">jsonb_path_exists</code>.
      </p>
      <p>
       <code class="literal">jsonb_path_match('{"a":[1,2,3,4,5]}', 'exists($.a[*] ? (@ &gt;= $min &amp;&amp; @ &lt;= $max))', '{"min":2,"max":4}')</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.19.1.1.1" class="indexterm"></a>
       <code class="function">jsonb_path_query</code> ( <em class="parameter"><code>target</code></em> <code class="type">jsonb</code>, <em class="parameter"><code>path</code></em> <code class="type">jsonpath</code> [<span class="optional">, <em class="parameter"><code>vars</code></em> <code class="type">jsonb</code> [<span class="optional">, <em class="parameter"><code>silent</code></em> <code class="type">boolean</code> </span>]</span>] )
       → <code class="returnvalue">setof jsonb</code>
      </p>
      <p>
       Renvoie tous les éléments JSON renvoyés par le chemin JSON pour la
       valeur JSON spécifiée. Les arguments optionnels
       <em class="parameter"><code>vars</code></em> et <em class="parameter"><code>silent</code></em> agissent
       de la même façon que pour <code class="function">jsonb_path_exists</code>.
      </p>
      <p>
       <code class="literal">select * from jsonb_path_query('{"a":[1,2,3,4,5]}', '$.a[*] ? (@ &gt;= $min &amp;&amp; @ &lt;= $max)', '{"min":2,"max":4}')</code>
       → <code class="returnvalue"></code>
       </p><pre class="programlisting">
 jsonb_path_query
------------------
 2
 3
 4
       </pre><p>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.20.1.1.1" class="indexterm"></a>
       <code class="function">jsonb_path_query_array</code> ( <em class="parameter"><code>target</code></em> <code class="type">jsonb</code>, <em class="parameter"><code>path</code></em> <code class="type">jsonpath</code> [<span class="optional">, <em class="parameter"><code>vars</code></em> <code class="type">jsonb</code> [<span class="optional">, <em class="parameter"><code>silent</code></em> <code class="type">boolean</code> </span>]</span>] )
       → <code class="returnvalue">jsonb</code>
      </p>
      <p>
       Renvoie tous les éléments JSON renvoyés par le chemin JSON pour la
       valeur JSON spécifiée, sous la forme d'un tableau JSON. Les arguments
       optionnels <em class="parameter"><code>vars</code></em> et
       <em class="parameter"><code>silent</code></em> agissent de la même façon que pour
       <code class="function">jsonb_path_exists</code>.
      </p>
      <p>
       <code class="literal">jsonb_path_query_array('{"a":[1,2,3,4,5]}', '$.a[*] ? (@ &gt;= $min &amp;&amp; @ &lt;= $max)', '{"min":2, "max":4}')</code>
       → <code class="returnvalue">[2, 3, 4]</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.21.1.1.1" class="indexterm"></a>
       <code class="function">jsonb_path_query_first</code> ( <em class="parameter"><code>target</code></em> <code class="type">jsonb</code>, <em class="parameter"><code>path</code></em> <code class="type">jsonpath</code> [<span class="optional">, <em class="parameter"><code>vars</code></em> <code class="type">jsonb</code> [<span class="optional">, <em class="parameter"><code>silent</code></em> <code class="type">boolean</code> </span>]</span>] )
       → <code class="returnvalue">jsonb</code>
      </p>
      <p>
       Renvoie le premier élément JSON renvoyé par le chemin JSON pour la
       valeur JSON spécifiée. Renvoie <code class="literal">NULL</code> s'il n'y a pas
       de résultat. Les arguments optionnels <em class="parameter"><code>vars</code></em> et
       <em class="parameter"><code>silent</code></em> agissent de la même façon que pour
       <code class="function">jsonb_path_exists</code>.
      </p>
      <p>
       <code class="literal">jsonb_path_query_first('{"a":[1,2,3,4,5]}', '$.a[*] ? (@ &gt;= $min &amp;&amp; @ &lt;= $max)', '{"min":2, "max":4}')</code>
       → <code class="returnvalue">2</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.22.1.1.1" class="indexterm"></a>
       <code class="function">jsonb_path_exists_tz</code> ( <em class="parameter"><code>target</code></em> <code class="type">jsonb</code>, <em class="parameter"><code>path</code></em> <code class="type">jsonpath</code> [<span class="optional">, <em class="parameter"><code>vars</code></em> <code class="type">jsonb</code> [<span class="optional">, <em class="parameter"><code>silent</code></em> <code class="type">boolean</code> </span>]</span>] )
       → <code class="returnvalue">boolean</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.22.1.2.1" class="indexterm"></a>
       <code class="function">jsonb_path_match_tz</code> ( <em class="parameter"><code>target</code></em> <code class="type">jsonb</code>, <em class="parameter"><code>path</code></em> <code class="type">jsonpath</code> [<span class="optional">, <em class="parameter"><code>vars</code></em> <code class="type">jsonb</code> [<span class="optional">, <em class="parameter"><code>silent</code></em> <code class="type">boolean</code> </span>]</span>] )
       → <code class="returnvalue">boolean</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.22.1.3.1" class="indexterm"></a>
       <code class="function">jsonb_path_query_tz</code> ( <em class="parameter"><code>target</code></em> <code class="type">jsonb</code>, <em class="parameter"><code>path</code></em> <code class="type">jsonpath</code> [<span class="optional">, <em class="parameter"><code>vars</code></em> <code class="type">jsonb</code> [<span class="optional">, <em class="parameter"><code>silent</code></em> <code class="type">boolean</code> </span>]</span>] )
       → <code class="returnvalue">setof jsonb</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.22.1.4.1" class="indexterm"></a>
       <code class="function">jsonb_path_query_array_tz</code> ( <em class="parameter"><code>target</code></em> <code class="type">jsonb</code>, <em class="parameter"><code>path</code></em> <code class="type">jsonpath</code> [<span class="optional">, <em class="parameter"><code>vars</code></em> <code class="type">jsonb</code> [<span class="optional">, <em class="parameter"><code>silent</code></em> <code class="type">boolean</code> </span>]</span>] )
       → <code class="returnvalue">jsonb</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.22.1.5.1" class="indexterm"></a>
       <code class="function">jsonb_path_query_first_tz</code> ( <em class="parameter"><code>target</code></em> <code class="type">jsonb</code>, <em class="parameter"><code>path</code></em> <code class="type">jsonpath</code> [<span class="optional">, <em class="parameter"><code>vars</code></em> <code class="type">jsonb</code> [<span class="optional">, <em class="parameter"><code>silent</code></em> <code class="type">boolean</code> </span>]</span>] )
       → <code class="returnvalue">jsonb</code>
      </p>
      <p>
       Ces fonctions agissent comme leurs homologues décrits ci-dessus sans
       le suffixe <code class="literal">_tz</code>, sauf que ces fonctions acceptent la
       comparaison de valeurs date/heure qui nécessitent des conversions
       adaptées suivant le fuseau horaire. L'exemple ci-dessous requiert
       l'interprétation de la valeur date seule <code class="literal">2015-08-02</code>
       comme un horodatage avec fuseau horaire, pour que le résultat dépende
       du paramétrage actuel de <a class="xref" href="runtime-config-client.html#GUC-TIMEZONE">TimeZone</a>. Du fait de
       cette dépendance, ces fonctions sont marquées stables, ce qui signifie
       que ces fonctions ne peuvent pas être utilisées dans les index. Leurs
       homologues sont immuables, et donc peuvent être utilisés dans les
       index ; cependant, elles renverront des erreurs si on leur
       demande ce type de comparaison.
      </p>
      <p>
       <code class="literal">jsonb_path_exists_tz('["2015-08-01 12:00:00-05"]', '$[*] ? (@.datetime() &lt; "2015-08-02".datetime())')</code>
       → <code class="returnvalue">t</code>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.23.1.1.1" class="indexterm"></a>
       <code class="function">jsonb_pretty</code> ( <code class="type">jsonb</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Convertit la valeur JSON donnée en un texte proprement indenté.
      </p>
      <p>
       <code class="literal">jsonb_pretty('[{"f1":1, "f2":null}, 2]')</code>
       → <code class="returnvalue"></code>
       </p><pre class="programlisting">
[
    {
        "f1": 1,
        "f2": null
    },
    2
]
       </pre><p>
      </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.24.1.1.1" class="indexterm"></a>
       <code class="function">json_typeof</code> ( <code class="type">json</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p class="func_signature">
       <a id="id-1.5.8.22.8.13.2.2.24.1.2.1" class="indexterm"></a>
       <code class="function">jsonb_typeof</code> ( <code class="type">jsonb</code> )
       → <code class="returnvalue">text</code>
      </p>
      <p>
       Renvoie le type de la valeur JSON de haut niveau sous la forme d'une
       chaîne de caractères. Les types possibles sont
       <code class="literal">object</code>, <code class="literal">array</code>,
       <code class="literal">string</code>, <code class="literal">number</code>,
       <code class="literal">boolean</code> et <code class="literal">null</code>. (Le résultat
       <code class="literal">null</code> ne doit pas être pris pour un NULL SQL ;
       voir les exemples.)
      </p>
      <p>
       <code class="literal">json_typeof('-123.4')</code>
       → <code class="returnvalue">number</code>
      </p>
      <p>
       <code class="literal">json_typeof('null'::json)</code>
       → <code class="returnvalue">null</code>
      </p>
      <p>
       <code class="literal">json_typeof(NULL::json) IS NULL</code>
       → <code class="returnvalue">t</code>
      </p></td></tr></tbody></table></div></div><br class="table-break" /></div>

### 9\.16\.2\. Le langage de chemin SQL/JSON { id="FUNCTIONS-SQLJSON-PATH" }

<div class="pgContent"><a id="id-1.5.8.22.9.2" class="indexterm"></a><p>
  Les expressions de chemin SQL/JSON indiquent les éléments à récupérer à
  partir de données JSON, similaires aux expressions XPath utilisées pour
  l'accès SQL au XML. Dans <span class="productname">PostgreSQL</span>, les
  expressions de chemin sont implémentées sous la forme du type de données
  <code class="type">jsonpath</code> et peuvent utiliser tout élément décrit dans <a class="xref" href="datatype-json.html#DATATYPE-JSONPATH" title="8.14.7. Type jsonpath">Section 8.14.7</a>.
 </p><p>
  Les fonctions et opérateurs de requêtes JSON passent l'expression de chemin
  fournie au <em class="firstterm">moteur de chemin</em> pour évaluation. Si
  l'expression correspond à la donnée JSON requêtée, l'élément JSON
  correspondant ou l'ensemble d'éléments est renvoyé. Les expressions de
  chemin sont écrites dans le langage de chemin SQL/JSON et peuvent inclure
  les expressions et fonctions arithmétiques.
 </p><p>
  Une expression de chemin consiste en une séquence d'éléments autorisés par
  le type de données <code class="type">jsonpath</code>. L'expression de chemin est
  habituellement évaluée de gauche à droite, mais vous pouvez utiliser les
  parenthèses pour modifier l'ordre des opérations. Si l'évaluation réussit,
  une séquence d'éléments JSON est produite et le résultat de l'évaluation
  est renvoyé à la fonction de requête JSON qui termine le traitement
  indiqué.
 </p><p>
  Pour faire référence à la valeur JSON en cours de requêtage
  (l'<em class="firstterm">élément de contexte</em>), utilisez la variable
  <code class="literal">$</code> dans l'expression de chemin. Elle peut être suivie par
  un ou plusieurs <a class="link" href="datatype-json.html#TYPE-JSONPATH-ACCESSORS" title="Tableau 8.25. Accesseurs jsonpath">opérateurs
   d'accesseurs</a>, qui descendent dans la structure JSON, étape par
  étape, pour récupérer les sous-éléments de l'élément de contexte. Chaque
  opérateur qui suit traite le résultat de l'étape d'évaluation précédente.
 </p><p>
  Par exemple, supposez que vous ayez certaines données JSON à partir d'un
  traqueur GPS que vous voulez analyser, tel que :
  </p><pre class="programlisting">
{
  "track": {
    "segments": [
      {
        "location":   [ 47.763, 13.4034 ],
        "start time": "2018-10-14 10:05:14",
        "HR": 73
      },
      {
        "location":   [ 47.706, 13.2635 ],
        "start time": "2018-10-14 10:39:21",
        "HR": 135
      }
    ]
  }
}
  </pre><p>
 </p><p>
  Pour récupérer les segments de piste disponibles, vous avez besoin
  d'utiliser l'opérateur d'accesseur
  <code class="literal">.<em class="replaceable"><code>key</code></em></code> pour descendre à travers
  les objets JSON tout autour :
  </p><pre class="programlisting">
$.track.segments
  </pre><p>
 </p><p>
  Pour récupérer le contenu d'un tableau, vous utilisez typiquement
  l'opérateur <code class="literal">[*]</code>. Par exemple, le chemin suivant renverra
  les coordonnées d'emplacement pour tous les segments de piste
  disponibles :
  </p><pre class="programlisting">
$.track.segments[*].location
  </pre><p>
 </p><p>
  Pour renvoyer les coordonnées du premier segment seulement, vous pouvez
  indiquer l'indice correspondant dans l'opérateur <code class="literal">[]</code>.
  Rappellez-vous que les indices de tableau JSON commencent à 0 :
  </p><pre class="programlisting">
$.track.segments[0].location
  </pre><p>
 </p><p>
  Le résultat de chaque étape d'évaluation de chemin peut être traité par un
  ou plusieurs opérateurs et méthodes <code class="type">jsonpath</code>, listés dans
  <a class="xref" href="functions-json.html#FUNCTIONS-SQLJSON-PATH-OPERATORS" title="9.16.2.2. Opérateurs et méthodes de chemin SQL/JSON">Section 9.16.2.2</a>. Chaque nom de méthode
  doit être précédé d'un point. Par exemple, vous pouvez obtenir la taille
  d'un tableau :
  </p><pre class="programlisting">
$.track.segments.size()
  </pre><p>
  D'autres exemples d'utilisation d'opérateurs et méthodes
  <code class="type">jsonpath</code> à l'intérieur d'expressions de chemins apparaissent
  ci-dessous dans <a class="xref" href="functions-json.html#FUNCTIONS-SQLJSON-PATH-OPERATORS" title="9.16.2.2. Opérateurs et méthodes de chemin SQL/JSON">Section 9.16.2.2</a>.
 </p><p>
  Lors de la définition d'un chemin, vous pouvez aussi utiliser une ou
  plusieurs <em class="firstterm">expressions de filtre</em> qui fonctionnent de
  façon similaire à la clause <code class="literal">WHERE</code> en SQL. Une expression
  de filtre commence avec un point d'interrogation et fournit une condition
  entre parenthèses :

  </p><pre class="programlisting">
? (<em class="replaceable"><code>condition</code></em>)
  </pre><p>
 </p><p>
  Les expressions de filtre doivent être écrites juste après l'étape
  d'évaluation du chemin auquel elles s'appliquent. Le résultat de cette
  étape est filtré pour inclure seulement les éléments qui satisfont la
  condition fournie. SQL/JSON définit une logique à trois valeurs, donc la
  condition peut valoir <code class="literal">true</code>, <code class="literal">false</code> ou
  <code class="literal">unknown</code>. La valeur <code class="literal">unknown</code> joue le
  même rôle que le <code class="literal">NULL</code> SQL et peut être testée avec le
  prédicat <code class="literal">is unknown</code>. Les étapes suivantes d'évaluation
  du chemin utilisent seulement les éléments pour lesquels l'expression de
  filtre renvoie <code class="literal">true</code>.
 </p><p>
  Les fonctions et opérateurs pouvant être utilisés dans des expressions de
  filtre sont listés dans <a class="xref" href="functions-json.html#FUNCTIONS-SQLJSON-FILTER-EX-TABLE" title="Tableau 9.51. Éléments d'expression de filtre jsonpath">Tableau 9.51</a>. À l'intérieur d'une
  expression de filtre, la variable <code class="literal">@</code> dénote la valeur en
  cours de filtrage (un résultat de l'étape de chemin précédente). Vous
  pouvez écrire les opérateurs d'accesseurs après <code class="literal">@</code> pour
  récupérer les éléments du composant.
 </p><p>
  Par exemple, supposez que vous vouliez récupérer toutes les valeurs de
  fréquence cardiaque supérieures à 130. Vous pouvez le faire en utilisant
  l'expression suivante :
  </p><pre class="programlisting">
$.track.segments[*].HR ? (@ &gt; 130)
  </pre><p>
 </p><p>
  Pour obtenir les heures de début des segments ayant une telle valeur, vous
  devez filtrer les segments incompatiables avant de renvoyer les heures de
  début, donc l'expression de filtre est appliquée à l'étape précédente, et
  le chemin utilisé dans la condition est différent :

  </p><pre class="programlisting">
$.track.segments[*] ? (@.HR &gt; 130)."start time"
  </pre><p>
 </p><p>
  Vous pouvez utiliser plusieurs expressions de filtre en séquence, si
  nécessaire. Par exemple, l'expression suivante sélectionne les heures de
  début de tous les segments qui contiennent des emplacements avec les bonnes
  coordonnées et les valeurs hautes de fréquence cardiaque :
  </p><pre class="programlisting">
$.track.segments[*] ? (@.location[1] &lt; 13.4) ? (@.HR &gt; 130)."start time"
  </pre><p>
 </p><p>
  Il est aussi autorisé d'utiliser des expressions de filtre à différents
  niveaux de profondeur. L'exemple suivant filtre tout d'abord tous les
  segments par emplacement, puis renvoie les valeurs hautes de fréquence
  cardiaque sur ces segments, si disponibles :
  </p><pre class="programlisting">
$.track.segments[*] ? (@.location[1] &lt; 13.4).HR ? (@ &gt; 130)
  </pre><p>
 </p><p>
  Vous pouvez aussi imbriquer les expressions de filtre :
  </p><pre class="programlisting">
$.track ? (exists(@.segments[*] ? (@.HR &gt; 130))).segments.size()
  </pre><p>
  Cette expression renvoie la taille de la trace si elle contient des
  segments avec des valeurs hautes de fréquence cardiaque ou, sinon, une
  séquence vide.
 </p><p>
  L'implémentation <span class="productname">PostgreSQL</span> du langage de chemin
  SQL/JSON présente les différences suivantes sur le standard SQL/JSON :
 </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
    Une expression de chemin peut être un prédicat booléen, bien que le
    standard SQL/JSON autorise les prédicats uniquement dans les filtres.
    Ceci est nécessaire pour l'implémentation de l'opérateur
    <code class="literal">@@</code>. Par exemple, l'expression <code class="type">jsonpath</code>
    suivante est valide dans <span class="productname">PostgreSQL</span> :
    </p><pre class="programlisting">
$.track.segments[*].HR &lt; 70
    </pre><p>
   </p></li><li class="listitem"><p>
    Il existe des différences mineures dans l'interprétation des motifs
    d'expression rationnelle utilisés dans les filtres
    <code class="literal">like_regex</code>, comme décrit dans <a class="xref" href="functions-json.html#JSONPATH-REGULAR-EXPRESSIONS" title="9.16.2.3. Expressions rationnelles SQL/JSON">Section 9.16.2.3</a>.
   </p></li></ul></div></div>

#### 9\.16\.2\.1\. Modes strict et permissif { id="STRICT-AND-LAX-MODES" }

<div class="pgContent"><p>
   Quand vous requêtez des données JSON, l'expression de chemin pourrait ne
   pas correspondre à la structure de données JSON actuelle. Une tentative
   d'accéder à un membre inexistant d'un objet ou d'un élément d'un tableau
   résulterait en une erreur de structure. Les expressions de chemin
   SQL/JSON ont deux modes pour la gestion des erreurs de structure :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     lax (permissif, par défaut)  --  le moteur de chemin adapte
     implicitement la donnée requêtée au chemin spécifié. Toute erreur de
     structure restante est supprimée et convertie en des séquences SQL/JSON
     vides.
    </p></li><li class="listitem"><p>
     strict  --  si une erreur de structure survient, une erreur est levée.
    </p></li></ul></div><p>
   Le mode permissif facilite la correspondance de la structure d'un document
   JSON et celle d'une expression de chemin si la donnée JSON n'est pas
   conforme au schéma attendu. Si un opérande ne correspond pas aux demandes
   d'une opération particulière, il peut être automatiquement intégré à un
   tableau SQL/JSON ou déballé en convertissant ses éléments en une séquence
   SQL/JSON avant de réaliser cette opération. De plus, les opérateurs de
   comparaison déballent automatiquement leurs opérandes dans le mode
   permissif, donc vous pouvez directement comparer les tableaux SQL/JSON. Un
   tableau de taille 1 est considéré égal à son seul élément. Le déballage
   automatique n'est pas réaliser si :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      L'expression de chemin contient les méthodes <code class="literal">type()</code>
      ou <code class="literal">size()</code> qui renvoient respectivement le type et le
      nombre d'éléments dans le tableau.
     </p></li><li class="listitem"><p>
      Les données JSON requêtées contiennent des tableaux imbriqués. Dans ce
      cas, seul le tableau externe est déballé alors que les tableaux
      internes restent inchangés. De ce fait, le déballage implicite peut
      seulement descendre d'un niveau à chaque étape d'évaluation du chemin.
     </p></li></ul></div><p>
  </p><p>
   Par exemple, lors du requêtage de données GPS ci-dessus, vous pouvez
   faire abstraction du fait qu'il stocke un tableau de segments en utilisant
   le mode permissif :
   </p><pre class="programlisting">
lax $.track.segments.location
   </pre><p>
  </p><p>
   Dans le mode strict, le chemin spécifié doit correspondre exactement à la
   structure du document JSON requêté pour renvoyer un élément SQL/JSON, donc
   utiliser cette expression de chemin causera une erreur. Pour obtenir le
   même résultat que dans le mode permissif, vous devez explicitement
   déballer le tableau <code class="literal">segments</code> :
   </p><pre class="programlisting">
strict $.track.segments[*].location
   </pre><p>
  </p><p>
    L'accesseur <code class="literal">.**</code> peut apporter des résultats surprenants
    lors de l'utilisation du mode non strict. Par exemple, la requête suivante
    sélectionne chaque valeur <code class="literal">HR</code> deux fois :
</p><pre class="programlisting">
lax $.**.HR
</pre><p>
    Ceci survient parce que l'accesseur <code class="literal">.**</code> sélectionne à
    la fois le tableau de <code class="literal">segments</code> et chacun de ses
    éléments, alors que l'accesseur <code class="literal">.HR</code> déballe
    automatiquement les tableaux lors de l'utilisation du mode non strict.
    Pour éviter des résultats surprenants, nous recommandons d'utiliser
    l'accesseur <code class="literal">.**</code> uniquement dans le mode strict. la
    requête suivant sélectionne chaque valeur <code class="literal">HR</code> une seule
    fois :
</p><pre class="programlisting">
strict $.**.HR
</pre><p>
   </p></div>

#### 9\.16\.2\.2\. Opérateurs et méthodes de chemin SQL/JSON { id="FUNCTIONS-SQLJSON-PATH-OPERATORS" }

<div class="pgContent"><p>
   <a class="xref" href="functions-json.html#FUNCTIONS-SQLJSON-OP-TABLE" title="Tableau 9.50. Opérateurs et méthodes jsonpath">Tableau 9.50</a> montre les opérateurs et
   méthodes disponibles pour <code class="type">jsonpath</code>. Notez que, bien que les
   opérateurs et méthodes unaires puissent être appliqués à de nombreuses
   valeurs résultant d'une étape de chemin précédente, les opérateurs
   binaires (addition etc.) peuvent seulement être appliqués à des valeurs
   seules.
  </p><div class="table" id="FUNCTIONS-SQLJSON-OP-TABLE"><p class="title"><strong>Tableau 9.50. Opérateurs et méthodes <code class="type">jsonpath</code></strong></p><div class="table-contents"><table class="table" summary="Opérateurs et méthodes jsonpath" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Opérateur/Méthode
       </p>
       <p>
        Description
       </p>
       <p>
        Exemple(s)
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>number</code></em> <code class="literal">+</code> <em class="replaceable"><code>number</code></em>
        → <code class="returnvalue"><em class="replaceable"><code>number</code></em></code>
       </p>
       <p>
        Addition
       </p>
       <p>
        <code class="literal">jsonb_path_query('[2]', '$[0] + 3')</code>
        → <code class="returnvalue">5</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="literal">+</code> <em class="replaceable"><code>number</code></em>
        → <code class="returnvalue"><em class="replaceable"><code>number</code></em></code>
       </p>
       <p>
        Plus unaire (pas d'opération) ; contrairement à l'addition, ceci
        peut itérer sur plusieurs valeurs
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('{"x": [2,3,4]}', '+ $.x')</code>
        → <code class="returnvalue">[2, 3, 4]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>number</code></em> <code class="literal">-</code> <em class="replaceable"><code>number</code></em>
        → <code class="returnvalue"><em class="replaceable"><code>number</code></em></code>
       </p>
       <p>
        Soustraction
       </p>
       <p>
        <code class="literal">jsonb_path_query('[2]', '7 - $[0]')</code>
        → <code class="returnvalue">5</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="literal">-</code> <em class="replaceable"><code>number</code></em>
        → <code class="returnvalue"><em class="replaceable"><code>number</code></em></code>
       </p>
       <p>
        Négation ; contrairement à la soustraction, ceci peut itérer sur
        plusieurs valeurs
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('{"x": [2,3,4]}', '- $.x')</code>
        → <code class="returnvalue">[-2, -3, -4]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>number</code></em> <code class="literal">*</code> <em class="replaceable"><code>number</code></em>
        → <code class="returnvalue"><em class="replaceable"><code>number</code></em></code>
       </p>
       <p>
        Multiplication
       </p>
       <p>
        <code class="literal">jsonb_path_query('[4]', '2 * $[0]')</code>
        → <code class="returnvalue">8</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>number</code></em> <code class="literal">/</code> <em class="replaceable"><code>number</code></em>
        → <code class="returnvalue"><em class="replaceable"><code>number</code></em></code>
       </p>
       <p>
        Division
       </p>
       <p>
        <code class="literal">jsonb_path_query('[8.5]', '$[0] / 2')</code>
        → <code class="returnvalue">4.2500000000000000</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>number</code></em> <code class="literal">%</code> <em class="replaceable"><code>number</code></em>
        → <code class="returnvalue"><em class="replaceable"><code>number</code></em></code>
       </p>
       <p>
        Modulo (reste)
       </p>
       <p>
        <code class="literal">jsonb_path_query('[32]', '$[0] % 10')</code>
        → <code class="returnvalue">2</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>value</code></em> <code class="literal">.</code> <code class="literal">type()</code>
        → <code class="returnvalue"><em class="replaceable"><code>string</code></em></code>
       </p>
       <p>
        Type de l'élément JSON (voir <code class="function">json_typeof</code>)
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('[1, "2", {}]', '$[*].type()')</code>
        → <code class="returnvalue">["number", "string", "object"]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>value</code></em> <code class="literal">.</code> <code class="literal">size()</code>
        → <code class="returnvalue"><em class="replaceable"><code>number</code></em></code>
       </p>
       <p>
        Taille de l'élément JSON (nombre d'éléments d'un tableau, ou 1 si ce
        n'est pas un tableau)
       </p>
       <p>
        <code class="literal">jsonb_path_query('{"m": [11, 15]}', '$.m.size()')</code>
        → <code class="returnvalue">2</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>value</code></em> <code class="literal">.</code> <code class="literal">double()</code>
        → <code class="returnvalue"><em class="replaceable"><code>number</code></em></code>
       </p>
       <p>
        Nombre flottant approximatif converti en nombre JSON ou en chaîne
       </p>
       <p>
        <code class="literal">jsonb_path_query('{"len": "1.9"}', '$.len.double() * 2')</code>
        → <code class="returnvalue">3.8</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>number</code></em> <code class="literal">.</code> <code class="literal">ceiling()</code>
        → <code class="returnvalue"><em class="replaceable"><code>number</code></em></code>
       </p>
       <p>
        Entier le plus proche, plus grand ou égal au nombre donné
       </p>
       <p>
        <code class="literal">jsonb_path_query('{"h": 1.3}', '$.h.ceiling()')</code>
        → <code class="returnvalue">2</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>number</code></em> <code class="literal">.</code> <code class="literal">floor()</code>
        → <code class="returnvalue"><em class="replaceable"><code>number</code></em></code>
       </p>
       <p>
        Entier le plus proche, plus petit ou égal au nombre donné
       </p>
       <p>
        <code class="literal">jsonb_path_query('{"h": 1.7}', '$.h.floor()')</code>
        → <code class="returnvalue">1</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>number</code></em> <code class="literal">.</code> <code class="literal">abs()</code>
        → <code class="returnvalue"><em class="replaceable"><code>number</code></em></code>
       </p>
       <p>
        Valeur absolue du nombre donné
       </p>
       <p>
        <code class="literal">jsonb_path_query('{"z": -0.3}', '$.z.abs()')</code>
        → <code class="returnvalue">0.3</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>string</code></em> <code class="literal">.</code> <code class="literal">datetime()</code>
        → <code class="returnvalue"><em class="replaceable"><code>datetime_type</code></em></code>
        (voir note)
       </p>
       <p>
        Valeur date/heure convertie en chaîne
       </p>
       <p>
        <code class="literal">jsonb_path_query('["2015-8-1", "2015-08-12"]', '$[*] ? (@.datetime() &lt; "2015-08-2".datetime())')</code>
        → <code class="returnvalue">"2015-8-1"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>string</code></em> <code class="literal">.</code> <code class="literal">datetime(<em class="replaceable"><code>template</code></em>)</code>
        → <code class="returnvalue"><em class="replaceable"><code>datetime_type</code></em></code>
        (voir note)
       </p>
       <p>
        Valeur date/heure convertie en une chaîne en utilisant le modèle
        <code class="function">to_timestamp</code> indiqué
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('["12:30", "18:40"]', '$[*].datetime("HH24:MI")')</code>
        → <code class="returnvalue">["12:30:00", "18:40:00"]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>object</code></em> <code class="literal">.</code> <code class="literal">keyvalue()</code>
        → <code class="returnvalue"><em class="replaceable"><code>array</code></em></code>
       </p>
       <p>
        Les paires clé-valeur de l'objet, représentées sous la forme d'un
        tableau d'objets contenant trois champs :
        <code class="literal">"key"</code>, <code class="literal">"value"</code> et
        <code class="literal">"id"</code> ; <code class="literal">"id"</code> est un
        identifiant unique de l'objet auquel la paire clé-valeur appartient
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('{"x": "20", "y": 32}', '$.keyvalue()')</code>
        → <code class="returnvalue">[{"id": 0, "key": "x", "value": "20"}, {"id": 0, "key": "y", "value": 32}]</code>
       </p></td></tr></tbody></table></div></div><br class="table-break" /><div class="note"><h3 class="title">Note</h3><p>
    Le type de résultat des méthodes <code class="literal">datetime()</code> et
    <code class="literal">datetime(<em class="replaceable"><code>template</code></em>)</code> peut
    être <code class="type">date</code>, <code class="type">timetz</code>, <code class="type">time</code>,
    <code class="type">timestamptz</code> ou <code class="type">timestamp</code>. Les deux méthodes
    déterminent dynamiquement le type du résultat.
   </p><p>
    La méthode <code class="literal">datetime()</code> trie en séquence pour faire
    correspondre sa chaîne en entrée aux formats ISO pour les types
    <code class="type">date</code>, <code class="type">timetz</code>, <code class="type">time</code>,
    <code class="type">timestamptz</code> et <code class="type">timestamp</code>. Elle s'arrête au
    premier format correspondant et émet le type de données correspondant.
   </p><p>
    La méthode <code class="literal">datetime(<em class="replaceable"><code>template</code></em>)</code>
    détermine le type de résultat suivant les champs utilisés dans la chaîne
    modèle fournie.
   </p><p>
    Les méthodes <code class="literal">datetime()</code> et
    <code class="literal">datetime(<em class="replaceable"><code>template</code></em>)</code>
    utilisent les mêmes règles d'analyse que la fonction SQL
    <code class="literal">to_timestamp</code> (voir <a class="xref" href="functions-formatting.html" title="9.8. Fonctions de formatage de type de données">Section 9.8</a>), avec trois exceptions. Tout d'abord,
    ces méthodes n'autorisent pas les motifs de modèle sans correspondance.
    Ensuite, seuls les séparateurs suivants sont autorisés dans la chaîne
    modèle : signe moins, point, barre oblique, virgule, apostrophe,
    point-virgule, deux-points et espace. Enfin, les séparateurs dans la
    chaîne modèle doivent correspondre exactement à la chaîne en entrée.
   </p><p>
    Si différents types date/heure doivent être comparés, une conversion
    implicite est appliquée. Une valeur <code class="type">date</code> peut être
    convertie en <code class="type">timestamp</code> ou <code class="type">timestamptz</code>, une
    valeur <code class="type">timestamp</code> peut être convertie en
    <code class="type">timestamptz</code>, et une valeur <code class="type">time</code> en
    <code class="type">timetz</code>. Néanmoins, toutes sauf la première de ces
    conversions dépendent du paramétrage actuel de <a class="xref" href="runtime-config-client.html#GUC-TIMEZONE">TimeZone</a>, et de ce fait peuvent seulement être réalisées
    à travers les fonctions <code class="type">jsonpath</code> sensibles au fuseau
    horaire.
   </p></div><p>
   <a class="xref" href="functions-json.html#FUNCTIONS-SQLJSON-FILTER-EX-TABLE" title="Tableau 9.51. Éléments d'expression de filtre jsonpath">Tableau 9.51</a> montre les éléments
   d'expression de filtre disponibles.
  </p><div class="table" id="FUNCTIONS-SQLJSON-FILTER-EX-TABLE"><p class="title"><strong>Tableau 9.51. Éléments d'expression de filtre <code class="type">jsonpath</code></strong></p><div class="table-contents"><table class="table" summary="Éléments d'expression de filtre jsonpath" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Prédicat/valeur
       </p>
       <p>
        Description
       </p>
       <p>
        Exemple(s)
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>value</code></em> <code class="literal">==</code> <em class="replaceable"><code>value</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Comparaison d'égalité (ceci, et les autres opérateurs de comparaison,
        fonctionnent sur toutes les valeurs scalaires JSON)
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('[1, "a", 1, 3]', '$[*] ? (@ == 1)')</code>
        → <code class="returnvalue">[1, 1]</code>
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('[1, "a", 1, 3]', '$[*] ? (@ == "a")')</code>
        → <code class="returnvalue">["a"]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>value</code></em> <code class="literal">!=</code> <em class="replaceable"><code>value</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p class="func_signature">
        <em class="replaceable"><code>value</code></em> <code class="literal">&lt;&gt;</code> <em class="replaceable"><code>value</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Comparaison de non égalité
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('[1, 2, 1, 3]', '$[*] ? (@ != 1)')</code>
        → <code class="returnvalue">[2, 3]</code>
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('["a", "b", "c"]', '$[*] ? (@ &lt;&gt; "b")')</code>
        → <code class="returnvalue">["a", "c"]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>value</code></em> <code class="literal">&lt;</code> <em class="replaceable"><code>value</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Comparaison inférieur
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('[1, 2, 3]', '$[*] ? (@ &lt; 2)')</code>
        → <code class="returnvalue">[1]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>value</code></em> <code class="literal">&lt;=</code> <em class="replaceable"><code>value</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Comparaison inférieur ou égal
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('["a", "b", "c"]', '$[*] ? (@ &lt;= "b")')</code>
        → <code class="returnvalue">["a", "b"]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>value</code></em> <code class="literal">&gt;</code> <em class="replaceable"><code>value</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Comparaison supérieur
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('[1, 2, 3]', '$[*] ? (@ &gt; 2)')</code>
        → <code class="returnvalue">[3]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>value</code></em> <code class="literal">&gt;=</code> <em class="replaceable"><code>value</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Comparaison supérieur ou égal
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('[1, 2, 3]', '$[*] ? (@ &gt;= 2)')</code>
        → <code class="returnvalue">[2, 3]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="literal">true</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Constante JSON <code class="literal">true</code>
       </p>
       <p>
        <code class="literal">jsonb_path_query('[{"name": "John", "parent": false}, {"name": "Chris", "parent": true}]', '$[*] ? (@.parent == true)')</code>
        → <code class="returnvalue">{"name": "Chris", "parent": true}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="literal">false</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Constante JSON <code class="literal">false</code>
       </p>
       <p>
        <code class="literal">jsonb_path_query('[{"name": "John", "parent": false}, {"name": "Chris", "parent": true}]', '$[*] ? (@.parent == false)')</code>
        → <code class="returnvalue">{"name": "John", "parent": false}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="literal">null</code>
        → <code class="returnvalue"><em class="replaceable"><code>value</code></em></code>
       </p>
       <p>
        Constante JSON <code class="literal">null</code> (notez que, contrairement au
        SQL, la comparaison avec <code class="literal">null</code> fonctionne
        normalement)
       </p>
       <p>
        <code class="literal">jsonb_path_query('[{"name": "Mary", "job": null}, {"name": "Michael", "job": "driver"}]', '$[*] ? (@.job == null) .name')</code>
        → <code class="returnvalue">"Mary"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>boolean</code></em> <code class="literal">&amp;&amp;</code> <em class="replaceable"><code>boolean</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        AND booléen
       </p>
       <p>
        <code class="literal">jsonb_path_query('[1, 3, 7]', '$[*] ? (@ &gt; 1 &amp;&amp; @ &lt; 5)')</code>
        → <code class="returnvalue">3</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>boolean</code></em> <code class="literal">||</code> <em class="replaceable"><code>boolean</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        OR booléen
       </p>
       <p>
        <code class="literal">jsonb_path_query('[1, 3, 7]', '$[*] ? (@ &lt; 1 || @ &gt; 5)')</code>
        → <code class="returnvalue">7</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="literal">!</code> <em class="replaceable"><code>boolean</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        NOT booléen
       </p>
       <p>
        <code class="literal">jsonb_path_query('[1, 3, 7]', '$[*] ? (!(@ &lt; 5))')</code>
        → <code class="returnvalue">7</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>boolean</code></em> <code class="literal">is unknown</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Teste si une condition booléenne est <code class="literal">unknown</code>.
       </p>
       <p>
        <code class="literal">jsonb_path_query('[-1, 2, 7, "foo"]', '$[*] ? ((@ &gt; 0) is unknown)')</code>
        → <code class="returnvalue">"foo"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>string</code></em> <code class="literal">like_regex</code> <em class="replaceable"><code>string</code></em> [<span class="optional"> <code class="literal">flag</code> <em class="replaceable"><code>string</code></em> </span>]
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Teste si le premier opérande correspond à l'expression rationnelle
        donnée par le deuxième opérande, optionnellement avec les
        modifications décrites par une chaîne avec les caractères de
        <code class="literal">flag</code> (voir <a class="xref" href="functions-json.html#JSONPATH-REGULAR-EXPRESSIONS" title="9.16.2.3. Expressions rationnelles SQL/JSON">Section 9.16.2.3</a>).
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('["abc", "abd", "aBdC", "abdacb", "babc"]', '$[*] ? (@ like_regex "^ab.*c")')</code>
        → <code class="returnvalue">["abc", "abdacb"]</code>
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('["abc", "abd", "aBdC", "abdacb", "babc"]', '$[*] ? (@ like_regex "^ab.*c" flag "i")')</code>
        → <code class="returnvalue">["abc", "aBdC", "abdacb"]</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <em class="replaceable"><code>string</code></em> <code class="literal">starts with</code> <em class="replaceable"><code>string</code></em>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Teste si le deuxième opérande est une sous-chaîne initiale du premier
        opérande.
       </p>
       <p>
        <code class="literal">jsonb_path_query('["John Smith", "Mary Stone", "Bob Johnson"]', '$[*] ? (@ starts with "John")')</code>
        → <code class="returnvalue">"John Smith"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="literal">exists</code> <code class="literal">(</code> <em class="replaceable"><code>path_expression</code></em> <code class="literal">)</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Teste si une expression de chemin correspond à au moins un élément
        SQL/JSON. Renvoie <code class="literal">unknown</code> si l'expression de chemin
        retourne une erreur ; le deuxième exemple utilise ceci pour
        éviter une erreur de clé inexistante dans le mode strict.
       </p>
       <p>
        <code class="literal">jsonb_path_query('{"x": [1, 2], "y": [2, 4]}', 'strict $.* ? (exists (@ ? (@[*] &gt; 2)))')</code>
        → <code class="returnvalue">[2, 4]</code>
       </p>
       <p>
        <code class="literal">jsonb_path_query_array('{"value": 41}', 'strict $ ? (exists (@.name)) .name')</code>
        → <code class="returnvalue">[]</code>
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>

#### 9\.16\.2\.3\. Expressions rationnelles SQL/JSON { id="JSONPATH-REGULAR-EXPRESSIONS" }

<div class="pgContent"><a id="id-1.5.8.22.9.24.2" class="indexterm"></a><p>
   Les expressions de chemin SQL/JSON permettent la correspondance de texte
   selon une expression rationnelle avec le filtre
   <code class="literal">like_regex</code>. Par exemple, la requête de chemin SQL/JSON
   suivante correspondrait, sans sensibilité à la casse, à toutes les
   chaînes d'un tableau commençant avec une voyelle anglaise :
   </p><pre class="programlisting">
$[*] ? (@ like_regex "^[aeiou]" flag "i")
   </pre><p>
  </p><p>
   La chaîne optionnelle <code class="literal">flag</code> pourrait inclure un ou
   plusieurs caractères : <code class="literal">i</code> pour une recherche
   insensible à la casse, <code class="literal">m</code> pour autoriser
   <code class="literal">^</code> et <code class="literal">$</code> à correspondre aux nouvelles
   lignes, <code class="literal">s</code> pour autoriser <code class="literal">.</code> à
   correspondre à une nouvelle ligne, et <code class="literal">q</code> pour englober
   le motif complet (réduisant le comportement à une simple correspondance
   de sous-chaîne).
  </p><p>
   Le standard SQL/JSON emprunte sa définition d'expressions rationnelles de
   l'opérateur <code class="literal">LIKE_REGEX</code> qui, à son tour, utilise le
   standard XQuery. PostgreSQL n'accepte pas actuellement l'opérateur
   <code class="literal">LIKE_REGEX</code>. De ce fait, le filtre
   <code class="literal">like_regex</code> est implémenté en utilisant le moteur
   d'expression rationnelle POSIX décrit dans <a class="xref" href="functions-matching.html#FUNCTIONS-POSIX-REGEXP" title="9.7.3. Expressions rationnelles POSIX">Section 9.7.3</a>. Ceci amène différentes variations
   mineures du comportement du standard SQL/JSON, listées dans <a class="xref" href="functions-matching.html#POSIX-VS-XQUERY" title="9.7.3.8. Differences avec le standard SQL et XQuery">Section 9.7.3.8</a>. Notez, néanmoins, que les incompatibilités
   au niveau des lettres du drapeau décrites ici ne s'appliquent pas à
   SQL/JSON, car elles traduisent les lettres drapeau de XQuery pour
   correspondre à ce que le moteur POSIX attend.
  </p><p>
   Gardez en tête que l'argument motif de <code class="literal">like_regex</code> est
   une chaîne littérale de chemin JSON, écrite suivant les règles données
   dans <a class="xref" href="datatype-json.html#DATATYPE-JSONPATH" title="8.14.7. Type jsonpath">Section 8.14.7</a>. Ceci signifie en particulier
   que tout antislash utilisé dans l'expression rationnelle doit être
   doublé. Par exemple, pour établir une correspondance aux valeurs de type
   chaîne de caractères du document racine ne contenant que des chiffres :
   </p><pre class="programlisting">
$.* ? (@ like_regex "^\\d+$")
   </pre><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="functions-xml.html" title="9.15. Fonctions XML"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 9.15. Fonctions XML</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="functions.html" title="Chapitre 9. Fonctions et opérateurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/functions-json.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="functions-sequence.html" title="9.17. Fonctions de manipulation de séquence">9.17. Fonctions de manipulation de séquence <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/functions-json.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/func/func-json.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
