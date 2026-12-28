---
title: "F.18. hstore -- type de données clé/valeur hstore"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">hstore  --  type de données clé/valeur hstore</span><div class="supported-versions">Supported Versions: <a href="../18/hstore.html">18</a> / <a href="../17/hstore.html">17</a> / <strong>16</strong> / <a href="../15/hstore.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="fuzzystrmatch.html" title="F.17. fuzzystrmatch  --  déterminer les similarités et les distances
 sur des chaînes de caractères"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.17. fuzzystrmatch  --  déterminer les similarités et les distances
 sur des chaînes de caractères</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/hstore.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="intagg.html" title="F.19. intagg  --  agrégateur et énumérateur d&#x27;entiers">F.19. intagg  --  agrégateur et énumérateur d&#x27;entiers <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.18\. hstore \-\- type de données clé/valeur hstore { id="HSTORE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="hstore.html#HSTORE-EXTERNAL-REP">F.18.1. Représentation externe de <code class="type">hstore</code></a></span></dt><dt><span class="sect2"><a href="hstore.html#HSTORE-OPS-FUNCS">F.18.2. Opérateurs et fonctions <code class="type">hstore</code></a></span></dt><dt><span class="sect2"><a href="hstore.html#HSTORE-INDEXES">F.18.3. Index</a></span></dt><dt><span class="sect2"><a href="hstore.html#HSTORE-EXAMPLES">F.18.4. Exemples</a></span></dt><dt><span class="sect2"><a href="hstore.html#HSTORE-STATISTICS">F.18.5. Statistiques</a></span></dt><dt><span class="sect2"><a href="hstore.html#HSTORE-COMPATIBILITY">F.18.6. Compatibilité</a></span></dt><dt><span class="sect2"><a href="hstore.html#HSTORE-TRANSFORMS">F.18.7. Transformations</a></span></dt><dt><span class="sect2"><a href="hstore.html#HSTORE-AUTHORS">F.18.8. Auteurs</a></span></dt></dl></div><a id="id-1.11.7.29.2" class="indexterm"></a><p>
  Ce module code le type de données <code class="type">hstore</code>, qui permet de stocker
  des ensembles de paires clé/valeur dans une simple valeur
  <span class="productname">PostgreSQL</span>. Ce peut être utile dans divers
  cas, comme des lignes avec de nombreux attributs rarement examinés ou des données
  semi-structurées. Les clés et les valeurs sont de simples chaînes de texte.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, c'est-à-dire qu'il peut
  être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) ayant le droit <code class="literal">CREATE</code> sur la
  base de données courante.
 </p></div>

### F\.18\.1\. Représentation externe de <code class="type">hstore</code> { id="HSTORE-EXTERNAL-REP" }

<div class="pgContent"><p>
   La représentation textuelle d'une valeur <code class="type">hstore</code>, utilisée en
   entrée et en sortie, inclut zéro ou plusieurs paires
   <em class="replaceable"><code>clé</code></em>
   <code class="literal">=&gt;</code> <em class="replaceable"><code>valeur</code></em> séparées par
   des virgules. Par exemple :

   </p><pre class="synopsis">
    k =&gt; v
    foo =&gt; bar, baz =&gt; whatever
    "1-a" =&gt; "anything at all"
   </pre><p>

   L'ordre des paires n'est pas significatif (et peut ne pas être reproduit
   en sortie). Les espaces blancs entre les paires ou autour des signes
   <code class="literal">=&gt;</code> sont ignorés. Ajoutez des guillemets
   pour les clés et valeurs contenant des espaces, virgules, <code class="literal">=</code> ou
   <code class="literal">&gt;</code>. Pour inclure un guillemet double ou un antislash
   dans une clé ou une valeur, échappez-le avec un antislash.
  </p><p>
   Chaque clé dans un <code class="type">hstore</code> est unique. Si vous déclarez un
   <code class="type">hstore</code> avec des clés dupliquées, seule une sera stockée dans
   <code class="type">hstore</code> et il n'y a pas de garantie sur celle qui sera
   conservée :

   </p></div>

```sql
SELECT 'a=>1,a=>2'::hstore;
  hstore
----------
 "a"=>"1"
   
```

<div class="pgContent"><p>
  </p><p>
   Une valeur, mais pas une clé, peut être un <code class="literal">NULL</code> SQL. Par
   exemple :

   </p><pre class="programlisting">
    key =&gt; NULL
   </pre><p>

   Le mot-clé <code class="literal">NULL</code> est insensible à la casse.
   Ajoutez des guillemets autour du <code class="literal">NULL</code> pour qu'il soit
   traité comme toute autre chaîne.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Gardez en tête que le format texte <code class="type">hstore</code>, lorsqu'il est
    utilisé en entrée, s'applique <span class="emphasis"><em>avant</em></span> tout guillemet ou
    échappement nécessaire. Si vous passez une valeur littérale de type
    <code class="type">hstore</code> via un paramètre, aucun traitement supplémentaire n'est
    nécessaire. Par contre, si vous la passez comme constante littérale entre
    guillemets, alors les guillemets simples et, suivant la configuration du
    paramètre <code class="varname">standard_conforming_strings</code>, les caractères
    antislash doivent être échappés correctement. Voir <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-STRINGS" title="4.1.2.1. Constantes de chaînes">Section 4.1.2.1</a> pour plus d'informations sur la gestion des
    chaînes constantes.
   </p></div><p>
   En sortie, mettez toujours des guillemets doubles autour des clés et valeurs,
   même quand cela n'est pas strictement nécessaire.
  </p></div>

### F\.18\.2\. Opérateurs et fonctions <code class="type">hstore</code> { id="HSTORE-OPS-FUNCS" }

<div class="pgContent"><p>
   Les opérateurs fournis par le module <code class="literal">hstore</code> sont
   montrés dans <a class="xref" href="hstore.html#HSTORE-OP-TABLE" title="Tableau F.7. Opérateurshstore">Tableau F.7</a> et les fonctions
   dans <a class="xref" href="hstore.html#HSTORE-FUNC-TABLE" title="Tableau F.8. hstore Functions">Tableau F.8</a>.
  </p><div class="table" id="HSTORE-OP-TABLE"><p class="title"><strong>Tableau F.7. Opérateurs<code class="type">hstore</code></strong></p><div class="table-contents"><table class="table" summary="Opérateurshstore" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Operator
       </p>
       <p>
        Description
       </p>
       <p>
        Exemple(s)
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">hstore</code> <code class="literal">-&gt;</code> <code class="type">text</code>
        → <code class="returnvalue">text</code>
       </p>
       <p>
        Renvoie la valeur associée à une clé donnée
        (<code class="literal">NULL</code> si inexistante).
       </p>
       <p>
        <code class="literal">'a=&gt;x, b=&gt;y'::hstore -&gt; 'a'</code>
        → <code class="returnvalue">x</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">hstore</code> <code class="literal">-&gt;</code> <code class="type">text[]</code>
        → <code class="returnvalue">text[]</code>
       </p>
       <p>
        Retourne la valeur associée à des clés
        (<code class="literal">NULL</code> si inexistantes).
       </p>
       <p>
        <code class="literal">'a=&gt;x, b=&gt;y, c=&gt;z'::hstore -&gt; ARRAY['c','a']</code>
        → <code class="returnvalue">{"z","x"}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">hstore</code> <code class="literal">||</code> <code class="type">hstore</code>
        → <code class="returnvalue">hstore</code>
       </p>
       <p>
        Concatène deux <code class="type">hstore</code>s.
       </p>
       <p>
        <code class="literal">'a=&gt;b, c=&gt;d'::hstore || 'c=&gt;x, d=&gt;q'::hstore</code>
        → <code class="returnvalue">"a"=&gt;"b", "c"=&gt;"x", "d"=&gt;"q"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">hstore</code> <code class="literal">?</code> <code class="type">text</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Ce <code class="type">hstore</code> contient-il une clé donnée ?
       </p>
       <p>
        <code class="literal">'a=&gt;1'::hstore ? 'a'</code>
        → <code class="returnvalue">t</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">hstore</code> <code class="literal">?&amp;</code> <code class="type">text[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Ce <code class="type">hstore</code> contient-il toutes les clés indiquées ?
       </p>
       <p>
        <code class="literal">'a=&gt;1,b=&gt;2'::hstore ?&amp; ARRAY['a','b']</code>
        → <code class="returnvalue">t</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">hstore</code> <code class="literal">?|</code> <code class="type">text[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Ce <code class="type">hstore</code> contient-il une des clés indiquées ?
       </p>
       <p>
        <code class="literal">'a=&gt;1,b=&gt;2'::hstore ?| ARRAY['b','c']</code>
        → <code class="returnvalue">t</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">hstore</code> <code class="literal">@&gt;</code> <code class="type">hstore</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        L'opérande gauche contient-il le droit ?
       </p>
       <p>
        <code class="literal">'a=&gt;b, b=&gt;1, c=&gt;NULL'::hstore @&gt; 'b=&gt;1'</code>
        → <code class="returnvalue">t</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">hstore</code> <code class="literal">&lt;@</code> <code class="type">hstore</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        L'opérande gauche est-il contenu dans le droit ?
       </p>
       <p>
        <code class="literal">'a=&gt;c'::hstore &lt;@ 'a=&gt;b, b=&gt;1, c=&gt;NULL'</code>
        → <code class="returnvalue">f</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">hstore</code> <code class="literal">-</code> <code class="type">text</code>
        → <code class="returnvalue">hstore</code>
       </p>
       <p>
        Supprime la clé dans l'opérande gauche.
       </p>
       <p>
        <code class="literal">'a=&gt;1, b=&gt;2, c=&gt;3'::hstore - 'b'::text</code>
        → <code class="returnvalue">"a"=&gt;"1", "c"=&gt;"3"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">hstore</code> <code class="literal">-</code> <code class="type">text[]</code>
        → <code class="returnvalue">hstore</code>
       </p>
       <p>
        Supprime les clés dans l'opérande gauche.
       </p>
       <p>
        <code class="literal">'a=&gt;1, b=&gt;2, c=&gt;3'::hstore - ARRAY['a','b']</code>
        → <code class="returnvalue">"c"=&gt;"3"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">hstore</code> <code class="literal">-</code> <code class="type">hstore</code>
        → <code class="returnvalue">hstore</code>
       </p>
       <p>
        Supprime les clés de l'opérande gauche qui correspondent à des paires
        de l'opérande droit.
       </p>
       <p>
        <code class="literal">'a=&gt;1, b=&gt;2, c=&gt;3'::hstore - 'a=&gt;4, b=&gt;2'::hstore</code>
        → <code class="returnvalue">"a"=&gt;"1", "c"=&gt;"3"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">anyelement</code> <code class="literal">#=</code> <code class="type">hstore</code>
        → <code class="returnvalue">anyelement</code>
       </p>
       <p>
        Remplace les champs de l'opérande gauche (qui doit être un type composite)
        avec les valeurs correspondantes du <code class="type">hstore</code>.
       </p>
       <p>
        <code class="literal">ROW(1,3) #= 'f1=&gt;11'::hstore</code>
        → <code class="returnvalue">(11,3)</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="literal">%%</code> <code class="type">hstore</code>
        → <code class="returnvalue">text[]</code>
       </p>
       <p>
        Convertit un <code class="type">hstore</code> en tableau
        alternant les clés et les valeurs.
       </p>
       <p>
        <code class="literal">%% 'a=&gt;foo, b=&gt;bar'::hstore</code>
        → <code class="returnvalue">{a,foo,b,bar}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="literal">%#</code> <code class="type">hstore</code>
        → <code class="returnvalue">text[]</code>
       </p>
       <p>
        Convertit <code class="type">hstore</code> en un tableau
        à deux dimensions clé/valeur.
       </p>
       <p>
        <code class="literal">%# 'a=&gt;foo, b=&gt;bar'::hstore</code>
        → <code class="returnvalue">{{a,foo},{b,bar}}</code>
       </p></td></tr></tbody></table></div></div><br class="table-break" /><div class="table" id="HSTORE-FUNC-TABLE"><p class="title"><strong>Tableau F.8. <code class="type">hstore</code> Functions</strong></p><div class="table-contents"><table class="table" summary="hstore Functions" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Fonction
       </p>
       <p>
        Description
       </p>
       <p>
        Exemple(s)
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.1.1.1.1" class="indexterm"></a>
        <code class="function">hstore</code> ( <code class="type">record</code> )
        → <code class="returnvalue">hstore</code>
       </p>
       <p>
        Construit un <code class="type">hstore</code> à partir d'un enregistrement
        ou d'une ligne.
       </p>
       <p>
        <code class="literal">hstore(ROW(1,2))</code>
        → <code class="returnvalue">"f1"=&gt;"1", "f2"=&gt;"2"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">hstore</code> ( <code class="type">text[]</code> )
        → <code class="returnvalue">hstore</code>
       </p>
       <p>
        Construit un <code class="type">hstore</code> à partir d'un tableau, qui peut
        être soit un tableau clé/valeur, soit un tableau à deux dimensions.
       </p>
       <p>
        <code class="literal">hstore(ARRAY['a','1','b','2'])</code>
        → <code class="returnvalue">"a"=&gt;"1", "b"=&gt;"2"</code>
       </p>
       <p>
        <code class="literal">hstore(ARRAY[['c','3'],['d','4']])</code>
        → <code class="returnvalue">"c"=&gt;"3", "d"=&gt;"4"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">hstore</code> ( <code class="type">text[]</code>, <code class="type">text[]</code> )
        → <code class="returnvalue">hstore</code>
       </p>
       <p>
        Construit un <code class="type">hstore</code> à partir de tableaux séparés
        pour les clés et les valeurs.
       </p>
       <p>
        <code class="literal">hstore(ARRAY['a','b'], ARRAY['1','2'])</code>
        → <code class="returnvalue">"a"=&gt;"1", "b"=&gt;"2"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">hstore</code> ( <code class="type">text</code>, <code class="type">text</code> )
        → <code class="returnvalue">hstore</code>
       </p>
       <p>
        Construit un <code class="type">hstore</code> à un seul élément.
       </p>
       <p>
        <code class="literal">hstore('a', 'b')</code>
        → <code class="returnvalue">"a"=&gt;"b"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.5.1.1.1" class="indexterm"></a>
        <code class="function">akeys</code> ( <code class="type">hstore</code> )
        → <code class="returnvalue">text[]</code>
       </p>
       <p>
        Extrait les clés du <code class="type">hstore</code> dans un tableau.
       </p>
       <p>
        <code class="literal">akeys('a=&gt;1,b=&gt;2')</code>
        → <code class="returnvalue">{a,b}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.6.1.1.1" class="indexterm"></a>
        <code class="function">skeys</code> ( <code class="type">hstore</code> )
        → <code class="returnvalue">setof text</code>
       </p>
       <p>
        Extrait les clés du <code class="type">hstore</code> dans un ensemble.
       </p>
       <p>
        <code class="literal">skeys('a=&gt;1,b=&gt;2')</code>
        → <code class="returnvalue"></code>
        </p><pre class="programlisting">
 a
 b
        </pre><p>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.7.1.1.1" class="indexterm"></a>
        <code class="function">avals</code> ( <code class="type">hstore</code> )
        → <code class="returnvalue">text[]</code>
       </p>
       <p>
        Extrait les valeurs du <code class="type">hstore</code> dans un tableau.
       </p>
       <p>
        <code class="literal">avals('a=&gt;1,b=&gt;2')</code>
        → <code class="returnvalue">{1,2}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.8.1.1.1" class="indexterm"></a>
        <code class="function">svals</code> ( <code class="type">hstore</code> )
        → <code class="returnvalue">setof text</code>
       </p>
       <p>
        Extrait les valeurs du <code class="type">hstore</code> dans un ensemble.
       </p>
       <p>
        <code class="literal">svals('a=&gt;1,b=&gt;2')</code>
        → <code class="returnvalue"></code>
        </p><pre class="programlisting">
 1
 2
        </pre><p>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.9.1.1.1" class="indexterm"></a>
        <code class="function">hstore_to_array</code> ( <code class="type">hstore</code> )
        → <code class="returnvalue">text[]</code>
       </p>
       <p>
        Extrait les clés et les valeurs du <code class="type">hstore</code> sous
        la forme d'un tableau de clés et valeurs alternées.
       </p>
       <p>
        <code class="literal">hstore_to_array('a=&gt;1,b=&gt;2')</code>
        → <code class="returnvalue">{a,1,b,2}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.10.1.1.1" class="indexterm"></a>
        <code class="function">hstore_to_matrix</code> ( <code class="type">hstore</code> )
        → <code class="returnvalue">text[]</code>
       </p>
       <p>
        Extrait les clés et valeurs <code class="type">hstore</code> sous la forme
        d'un tableau à deux dimensions.
       </p>
       <p>
        <code class="literal">hstore_to_matrix('a=&gt;1,b=&gt;2')</code>
        → <code class="returnvalue">{{a,1},{b,2}}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.11.1.1.1" class="indexterm"></a>
        <code class="function">hstore_to_json</code> ( <code class="type">hstore</code> )
        → <code class="returnvalue">json</code>
       </p>
       <p>
        Convertit une valeur <code class="type">hstore</code> en <code class="type">json</code>,
        en convertissant toutes les valeurs non NULL en chaînes JSON.
       </p>
       <p>
        Cette fonction est appelée implicitement
        quand une valeur <code class="type">hstore</code>
        est convertie vers du <code class="type">json</code>.
       </p>
       <p>
        <code class="literal">hstore_to_json('"a key"=&gt;1, b=&gt;t, c=&gt;null, d=&gt;12345, e=&gt;012345, f=&gt;1.234, g=&gt;2.345e+4')</code>
        → <code class="returnvalue">{"a key": "1", "b": "t", "c": null, "d": "12345", "e": "012345", "f": "1.234", "g": "2.345e+4"}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.12.1.1.1" class="indexterm"></a>
        <code class="function">hstore_to_jsonb</code> ( <code class="type">hstore</code> )
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Convertit une valeur <code class="type">hstore</code> en <code class="type">jsonb</code>,
        en convertissant toutes les valeurs non NULL en chaînes JSON.
       </p>
       <p>
        Cette fonction est appelée implicitement
        quand une valeur <code class="type">hstore</code>
        est convertie vers du <code class="type">jsonb</code>.
       </p>
       <p>
        <code class="literal">hstore_to_jsonb('"a key"=&gt;1, b=&gt;t, c=&gt;null, d=&gt;12345, e=&gt;012345, f=&gt;1.234, g=&gt;2.345e+4')</code>
        → <code class="returnvalue">{"a key": "1", "b": "t", "c": null, "d": "12345", "e": "012345", "f": "1.234", "g": "2.345e+4"}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.13.1.1.1" class="indexterm"></a>
        <code class="function">hstore_to_json_loose</code> ( <code class="type">hstore</code> )
        → <code class="returnvalue">json</code>
       </p>
       <p>
        Convertit un <code class="type">hstore</code> en une valeur <code class="type">json</code>, mais
        en essayant de repérer les valeurs numériques et booléennes pour
        qu'elles ne soient pas entre guillemets dans le JSON.
       </p>
       <p>
        <code class="literal">hstore_to_json_loose('"a key"=&gt;1, b=&gt;t, c=&gt;null, d=&gt;12345, e=&gt;012345, f=&gt;1.234, g=&gt;2.345e+4')</code>
        → <code class="returnvalue">{"a key": 1, "b": true, "c": null, "d": 12345, "e": "012345", "f": 1.234, "g": 2.345e+4}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.14.1.1.1" class="indexterm"></a>
        <code class="function">hstore_to_jsonb_loose</code> ( <code class="type">hstore</code> )
        → <code class="returnvalue">jsonb</code>
       </p>
       <p>
        Convertit un <code class="type">hstore</code> en une valeur <code class="type">jsonb</code>, mais
        en essayant de repérer les valeurs numériques et booléennes pour
        qu'elles ne soient pas entre guillemets dans le JSON.
       </p>
       <p>
        <code class="literal">hstore_to_jsonb_loose('"a key"=&gt;1, b=&gt;t, c=&gt;null, d=&gt;12345, e=&gt;012345, f=&gt;1.234, g=&gt;2.345e+4')</code>
        → <code class="returnvalue">{"a key": 1, "b": true, "c": null, "d": 12345, "e": "012345", "f": 1.234, "g": 2.345e+4}</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.15.1.1.1" class="indexterm"></a>
        <code class="function">slice</code> ( <code class="type">hstore</code>, <code class="type">text[]</code> )
        → <code class="returnvalue">hstore</code>
       </p>
       <p>
        Extrait un sous-ensemble d'un <code class="type">hstore</code> contenant seulement
        les clés indiquées.
       </p>
       <p>
        <code class="literal">slice('a=&gt;1,b=&gt;2,c=&gt;3'::hstore, ARRAY['b','c','x'])</code>
        → <code class="returnvalue">"b"=&gt;"2", "c"=&gt;"3"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.16.1.1.1" class="indexterm"></a>
        <code class="function">each</code> ( <code class="type">hstore</code> )
        → <code class="returnvalue">setof record</code>
        ( <em class="parameter"><code>key</code></em> <code class="type">text</code>,
        <em class="parameter"><code>value</code></em> <code class="type">text</code> )
       </p>
       <p>
        Extrait les clés et valeurs d'un <code class="type">hstore</code> sous la forme
        d'un ensemble d'enregistrements.
       </p>
       <p>
        <code class="literal">select * from each('a=&gt;1,b=&gt;2')</code>
        → <code class="returnvalue"></code>
        </p><pre class="programlisting">
  key | value
 -----+-------
  a   | 1
  b   | 2
        </pre><p>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.17.1.1.1" class="indexterm"></a>
        <code class="function">exist</code> ( <code class="type">hstore</code>, <code class="type">text</code> )
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Le <code class="type">hstore</code> contient-il une clé donnée ?
       </p>
       <p>
        <code class="literal">exist('a=&gt;1', 'a')</code>
        → <code class="returnvalue">t</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.18.1.1.1" class="indexterm"></a>
        <code class="function">defined</code> ( <code class="type">hstore</code>, <code class="type">text</code> )
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Le <code class="type">hstore</code> contient-il une valeur non <code class="literal">NULL</code>
        comme clé ?
       </p>
       <p>
        <code class="literal">defined('a=&gt;NULL', 'a')</code>
        → <code class="returnvalue">f</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.19.1.1.1" class="indexterm"></a>
        <code class="function">delete</code> ( <code class="type">hstore</code>, <code class="type">text</code> )
        → <code class="returnvalue">hstore</code>
       </p>
       <p>
        Supprime la paire correspondant à une clé donnée.
       </p>
       <p>
        <code class="literal">delete('a=&gt;1,b=&gt;2', 'b')</code>
        → <code class="returnvalue">"a"=&gt;"1"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">delete</code> ( <code class="type">hstore</code>, <code class="type">text[]</code> )
        → <code class="returnvalue">hstore</code>
       </p>
       <p>
        Supprime toutes les paires correspondant à ces clés.
       </p>
       <p>
        <code class="literal">delete('a=&gt;1,b=&gt;2,c=&gt;3', ARRAY['a','b'])</code>
        → <code class="returnvalue">"c"=&gt;"3"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">delete</code> ( <code class="type">hstore</code>, <code class="type">hstore</code> )
        → <code class="returnvalue">hstore</code>
       </p>
       <p>
        Supprime les paires correspondant à celles du second argument.
       </p>
       <p>
        <code class="literal">delete('a=&gt;1,b=&gt;2', 'a=&gt;4,b=&gt;2'::hstore)</code>
        → <code class="returnvalue">"a"=&gt;"1"</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.29.6.4.2.2.22.1.1.1" class="indexterm"></a>
        <code class="function">populate_record</code> ( <code class="type">anyelement</code>, <code class="type">hstore</code> )
        → <code class="returnvalue">anyelement</code>
       </p>
       <p>
        Remplacer tous les champs de l'opérande gauche (qui doit être un type composite)
        avec les valeurs correspondantes du <code class="type">hstore</code>.
       </p>
       <p>
        <code class="literal">populate_record(ROW(1,2), 'f1=&gt;42'::hstore)</code>
        → <code class="returnvalue">(42,2)</code>
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   En plus de ces opérateurs et fonctions, les valeurs du type
   <code class="type">hstore</code> peuvent utiliser des indices, leur permettant ainsi
   d'agir comme des tableaux associatifs. Seul un indice simple de type
   <code class="type">text</code> peut être indiqué ; il est interprété comme la clé,
   et la valeur correspondante est récupérée ou stockée. Par exemple,

</p></div>

```sql
CREATE TABLE mytable (h hstore);
INSERT INTO mytable VALUES ('a=>b, c=>d');
SELECT h['a'] FROM mytable;
 h
---
 b
(1 row)

UPDATE mytable SET h['c'] = 'new';
SELECT h FROM mytable;
          h
----------------------
 "a"=>"b", "c"=>"new"
(1 row)
```

<div class="pgContent"><p>

   Une lecture par indice renvoie <code class="literal">NULL</code> si l'indice est
   <code class="literal">NULL</code> ou si la clé n'existe pas dans ce
   <code class="type">hstore</code>. (De ce fait, une lecture par indice n'est pas
   fortement différente de l'opérateur <code class="literal">-&gt;</code>.) Une mise à
   jour par indice échoue si l'indice est <code class="literal">NULL</code> ;
   sinon elle remplace la valeur pour cette clé, ajoutant une entrée au
   <code class="type">hstore</code> si la clé n'existe pas déjà.
  </p></div>

### F\.18\.3\. Index { id="HSTORE-INDEXES" }

<div class="pgContent"><p>
   <code class="type">hstore</code> est supporté par les index GiST et GIN pour les
   opérateurs <code class="literal">@&gt;</code>, <code class="literal">?</code>,
   <code class="literal">?&amp;</code> et <code class="literal">?|</code>. Par exemple :
  </p></div>

```sql
CREATE INDEX hidx ON testhstore USING GIST (h);

CREATE INDEX hidx ON testhstore USING GIN (h);
  
```

<div class="pgContent"><p>
   La classe d'opérateurs GiST <code class="literal">gist_hstore_ops</code>
   opère une approximation d'un ensemble de clés/valeurs avec une signature bitmap.
   Son paramètre optionnel entier, <code class="literal">siglen</code>,
   détermine la longueur de la signature en octets.
   La longueur par défaut est 16 octets.
   Les valeurs valides de longueur de signature vont de 1 à 2024 octets.
   Des signatures plus longues mènent à des recherches plus précises
   (scannant une partie plus courte de l'index et moins de pages de la table),
   au prix d'un index plus gros.
  </p><p>
   Exemple de création d'un tel index avec une longueur de signature
   de 32 octets :
   </p></div>

```sql
CREATE INDEX hidx ON testhstore USING GIST (h gist_hstore_ops(siglen=32));
   
```

<div class="pgContent"><p>
  </p><p>
   <code class="type">hstore</code> supporte aussi les index <code class="type">btree</code> ou
   <code class="type">hash</code> pour l'opérateur <code class="literal">=</code>. Cela permet aux
   colonnes <code class="type">hstore</code> d'être déclarées <code class="literal">UNIQUE</code> et
   d'être utilisées dans des expressions <code class="literal">GROUP BY</code>,
   <code class="literal">ORDER BY</code> et <code class="literal">DISTINCT</code>. L'ordre de tri
   pour les valeurs <code class="type">hstore</code> n'est pas particulièrement utile mais
   ces index peuvent servir à des recherches d'équivalence. Créez des
   index de comparaisons <code class="literal">=</code> de la façon suivante :
  </p></div>

```sql
CREATE INDEX hidx ON testhstore USING BTREE (h);

CREATE INDEX hidx ON testhstore USING HASH (h);
  
```

### F\.18\.4\. Exemples { id="HSTORE-EXAMPLES" }

<div class="pgContent"><p>
   Ajouter une clé, ou mettre à jour une clé existante avec une nouvelle
   valeur :
   </p></div>

```sql
UPDATE tab SET h['c'] = '3';
```

<div class="pgContent"><p>
   Voici une autre façon de faire la même chose :
   </p></div>

```sql
UPDATE tab SET h = h || hstore('c', '3');
```

<div class="pgContent"><p>
   Si plusieurs clés doivent être ajoutées ou modifiées en une seule
   opération, l'approche par concaténation est plus efficace que par
   indice :
   </p></div>

```sql
UPDATE tab SET h = h || hstore(array['q', 'w'], array['11', '12']);
```

<div class="pgContent"><p>
  </p><p>
   Supprimer une clé :
  </p></div>

```sql
UPDATE tab SET h = delete(h, 'k1');
  
```

<div class="pgContent"><p>
   Convertir un enregistrement (<code class="type">record</code>) en un <code class="type">hstore</code> :
  </p></div>

```sql
CREATE TABLE test (col1 integer, col2 text, col3 text);
INSERT INTO test VALUES (123, 'foo', 'bar');

SELECT hstore(t) FROM test AS t;
                   hstore
---------------------------------------------
 "col1"=>"123", "col2"=>"foo", "col3"=>"bar"
(1 row)
  
```

<div class="pgContent"><p>
   Convertir un type <code class="type">hstore</code> en un type <code class="type">record</code>
   prédéfini :
  </p></div>

```sql
CREATE TABLE test (col1 integer, col2 text, col3 text);

SELECT * FROM populate_record(null::test,
                              '"col1"=>"456", "col2"=>"zzz"');
 col1 | col2 | col3
------+------+------
  456 | zzz  |
(1 row)
  
```

<div class="pgContent"><p>
   Modifier un enregistrement existant en utilisant les valeurs provenant
   d'un <code class="type">hstore</code> :
  </p></div>

```sql
CREATE TABLE test (col1 integer, col2 text, col3 text);
INSERT INTO test VALUES (123, 'foo', 'bar');

SELECT (r).* FROM (SELECT t #= '"col3"=>"baz"' AS r FROM test t) s;
 col1 | col2 | col3
------+------+------
  123 | foo  | baz
(1 row)
  
```

### F\.18\.5\. Statistiques { id="HSTORE-STATISTICS" }

<div class="pgContent"><p>
   Le type <code class="type">hstore</code>, du fait de sa libéralité intrinsèque, peut
   contenir beaucoup de clés différentes. C'est à l'application de vérifier
   la validité des clés. Les exemples ci-dessous présentent plusieurs
   techniques pour vérifier les clés et obtenir des statistiques.
  </p><p>
   Exemple simple :
  </p></div>

```sql
SELECT * FROM each('aaa=>bq, b=>NULL, ""=>1');
  
```

<div class="pgContent"><p>
   En utilisant une table :
  </p></div>

```sql
CREATE TABLE stat AS SELECT (each(h)).key, (each(h)).value FROM testhstore;
  
```

<div class="pgContent"><p>
   Statistiques en ligne :
  </p></div>

```sql
SELECT key, count(*) FROM
  (SELECT (each(h)).key FROM testhstore) AS stat
  GROUP BY key
  ORDER BY count DESC, key;
    key    | count
-----------+-------
 line      |   883
 query     |   207
 pos       |   203
 node      |   202
 space     |   197
 status    |   195
 public    |   194
 title     |   190
 org       |   189
...................
  
```

### F\.18\.6\. Compatibilité { id="HSTORE-COMPATIBILITY" }

<div class="pgContent"><p>
   À partir de PostgreSQL 9.0, <code class="type">hstore</code> utilise une représentation
   interne différente des anciennes versions. Cela ne présente aucun obstacle
   pour les mises à jour par sauvegarde/restauration car la représentation
   textuelle utilisée dans la sauvegarde n'est pas changée.
  </p><p>
   Dans le cas d'une mise à jour binaire, la compatibilité ascendante est
   maintenue en faisant en sorte que le nouveau code reconnaisse les données
   dans l'ancien format. Ceci aura pour conséquence une légère pénalité au
   niveau des performances lors du traitement de données qui n'auront pas été
   modifiées par le nouveau code. Il est possible de forcer une mise à jour de
   toutes les valeurs d'une colonne de la table en réalisant la requête
   <code class="literal">UPDATE</code> suivante :
  </p></div>

```sql
UPDATE nom_table SET col_hstore = col_hstore || '';
  
```

<div class="pgContent"><p>
   Une autre façon de le faire :
   </p></div>

```sql
ALTER TABLE nom_table ALTER col_hstore TYPE col_hstore USING hstorecol || '';
   
```

<div class="pgContent"><p>
   La méthode <code class="command">ALTER TABLE</code> requiert un verrou de type
   <code class="literal">ACCESS EXCLUSIVE</code> sur
   la table, mais n'a pas pour résultat un gonflement de la table à cause
   d'anciennes versions des lignes.
  </p></div>

### F\.18\.7\. Transformations { id="HSTORE-TRANSFORMS" }

<div class="pgContent"><p>
   Des extensions supplémentaires sont disponibles, qui implémentent des
   transformations pour le type <code class="type">hstore</code> pour les langages PL/Perl et
   PL/Python. Les extensions pour PL/Perl sont appelées
   <code class="literal">hstore_plperl</code> et <code class="literal">hstore_plperlu</code>, pour
   les deux versions de PL/Perl. Si vous installez ces transformations et si
   vous les spécifiez lors de la création d'une fonction, les valeurs
   <code class="type">hstore</code> sont converties en hachage Perl. L'extension pour
   PL/Python s'appelle <code class="literal">hstore_plpython3u</code>. Si vous l'utilisez,
   les valeurs <code class="type">hstore</code> sont converties en dictionnaires Python.
  </p><p>
   De ces extensions additionnelles, <code class="literal">hstore_plperl</code> est
   considéré <span class="quote">« <span class="quote">trusted</span> »</span> ; pas les autres.
  </p><div class="caution"><h3 class="title">Attention</h3><p>
    Il est fortement recommandé que les extensions de transformation soient
    installées dans le même schéma que <code class="filename">hstore</code>. Sinon, il
    existe un risque de sécurité si le schéma d'une extension de
    transformation contient des objets définis par un utilisateur hostile.
   </p></div></div>

### F\.18\.8\. Auteurs { id="HSTORE-AUTHORS" }

<div class="pgContent"><p>
   Oleg Bartunov <code class="email">&lt;<a class="email" href="mailto:oleg@sai.msu.su">oleg@sai.msu.su</a>&gt;</code>, Moscou, Université de Moscou,
   Russie
  </p><p>
   Teodor Sigaev <code class="email">&lt;<a class="email" href="mailto:teodor@sigaev.ru">teodor@sigaev.ru</a>&gt;</code>, Moscou, Delta-Soft Ltd.,
   Russie
  </p><p>
   Améliorations supplémentaires par Andrew Gierth <code class="email">&lt;<a class="email" href="mailto:andrew@tao11.riddles.org.uk">andrew@tao11.riddles.org.uk</a>&gt;</code>,
   Royaume Uni
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="fuzzystrmatch.html" title="F.17. fuzzystrmatch  --  déterminer les similarités et les distances
 sur des chaînes de caractères"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.17. fuzzystrmatch  --  déterminer les similarités et les distances
 sur des chaînes de caractères</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/hstore.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="intagg.html" title="F.19. intagg  --  agrégateur et énumérateur d&#x27;entiers">F.19. intagg  --  agrégateur et énumérateur d&#x27;entiers <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/hstore.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/hstore.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
