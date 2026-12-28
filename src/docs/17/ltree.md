---
title: "F.22. ltree -- type de données hiérarchique style arbre"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">ltree  --  type de données hiérarchique style arbre</span><div class="supported-versions">Supported Versions: <a href="../18/ltree.html">18</a> / <strong>17</strong> / <a href="../16/ltree.html">16</a> / <a href="../15/ltree.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="lo.html" title="F.21. lo  --  gérer les Large Objects"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.21. lo  --  gérer les Large Objects</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/ltree.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pageinspect.html" title="F.23. pageinspect  --  inspection bas niveau des blocs d&#x27;une base de données">F.23. pageinspect  --  inspection bas niveau des blocs d&#x27;une base de données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.22\. ltree \-\- type de données hiérarchique style arbre { id="LTREE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="ltree.html#LTREE-DEFINITIONS">F.22.1. Définitions</a></span></dt><dt><span class="sect2"><a href="ltree.html#LTREE-OPS-FUNCS">F.22.2. Opérateurs et fonctions</a></span></dt><dt><span class="sect2"><a href="ltree.html#LTREE-INDEXES">F.22.3. Index</a></span></dt><dt><span class="sect2"><a href="ltree.html#LTREE-EXAMPLE">F.22.4. Exemple</a></span></dt><dt><span class="sect2"><a href="ltree.html#LTREE-TRANSFORMS">F.22.5. Transformations</a></span></dt><dt><span class="sect2"><a href="ltree.html#LTREE-AUTHORS">F.22.6. Auteurs</a></span></dt></dl></div><a id="id-1.11.7.33.2" class="indexterm"></a><p>
  Ce module implémente le type de données <code class="type">ltree</code> pour représenter
  des labels de données stockés dans une structure hiérarchique de type arbre.
  Des fonctionnalités étendues de recherche sont fournies.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p></div>

### F\.22\.1\. Définitions { id="LTREE-DEFINITIONS" }

<div class="pgContent"><p>
   Un <em class="firstterm">label</em> est une séquence de caractères alphanumériques,
   tirets bas, et traits d'union. L'ensemble des caractères alphanumériques
   valides est dépendant de la locale de la base. Par exemple, dans la locale C,
   les caractères <code class="literal">A-Za-z0-9_-</code> sont autorisés. Les labels ne
   doivent pas avoir plus de 1000 caractères.
  </p><p>
   Exemples : <code class="literal">42</code>, <code class="literal">Personal_Services</code>
  </p><p>
   Le <em class="firstterm">chemin de label</em> est une séquence de zéro
   ou plusieurs labels séparés par des points, par exemple
   <code class="literal">L1.L2.L3</code>, ce qui représente le chemin de la racine
   jusqu'à un nœud particulier. La longueur d'un chemin
   est limitée à 65535 labels.
  </p><p>
   Exemple : <code class="literal">Top.Countries.Europe.Russia</code>
  </p><p>
   Le module <code class="filename">ltree</code> fournit plusieurs types de
   données :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     <code class="type">ltree</code> stocke un chemin de label.
    </p></li><li class="listitem"><p>
     <code class="type">lquery</code> représente un type d'expression rationnelle du chemin
     pour la correspondance de valeurs de type <code class="type">ltree</code>. Un mot
     simple établit une correspondance avec ce label dans un chemin. Le
     caractère joker (<code class="literal">*</code>) est utilisé pour spécifier tout
     nombre de labels (niveaux). Ils peuvent être liés avec des points
     pour former des motifs qui doivent correspondre au chemin entier
     du label. Par exemple :
     </p><pre class="synopsis">
foo         <em class="lineannotation"><span class="lineannotation">Correspond au chemin exact <code class="literal">foo</code></span></em>
*.foo.*     <em class="lineannotation"><span class="lineannotation">Correspond à tout chemin contenant le label <code class="literal">foo</code></span></em>
*.foo       <em class="lineannotation"><span class="lineannotation">Correspond à tout chemin dont le dernier label est
<code class="literal">foo</code></span></em>
     </pre><p>
    </p><p>
     Les caractères joker et les mots simples peuvent être quantifiés pour
     restreindre le nombre de labels de la correspondance :
     </p><pre class="synopsis">
*{<em class="replaceable"><code>n</code></em>}        <em class="lineannotation"><span class="lineannotation">Correspond à exactement <em class="replaceable"><code>n</code></em> labels</span></em>
*{<em class="replaceable"><code>n</code></em>,}       <em class="lineannotation"><span class="lineannotation">Correspond à au moins <em class="replaceable"><code>n</code></em> labels</span></em>
*{<em class="replaceable"><code>n</code></em>,<em class="replaceable"><code>m</code></em>}      <em class="lineannotation"><span class="lineannotation">Correspond à au moins <em class="replaceable"><code>n</code></em> labels mais à pas plus de <em class="replaceable"><code>m</code></em></span></em>
*{,<em class="replaceable"><code>m</code></em>}       <em class="lineannotation"><span class="lineannotation">Correspond à au plus <em class="replaceable"><code>m</code></em> labels  --  identiques à </span></em>*{0,<em class="replaceable"><code>m</code></em>}
foo{<em class="replaceable"><code>n</code></em>,<em class="replaceable"><code>m</code></em>}    <em class="lineannotation"><span class="lineannotation">Correspond à au moins <em class="replaceable"><code>n</code></em> mais pas plus que <em class="replaceable"><code>m</code></em> occurrences de <code class="literal">foo</code></span></em>
foo{,}      <em class="lineannotation"><span class="lineannotation">Correspond à n'importe quel nombre d'occurrences de <code class="literal">foo</code>, incluant zéro</span></em>
     </pre><p>
     En absence d'un quantificateur explicite, le défaut pour un symbole étoile
     est de correspondre à n'importe quel nombre de labels (c'est-à-dire <code class="literal">{,}</code>)
     tandis que le défaut pour un élément non-étoile est qu'il doit correspondre exactement
     une fois (c'est-à-dire <code class="literal">{1}</code>).
    </p><p>
     Il existe plusieurs modificateurs qui peuvent être placés à la fin
     d'un élément <code class="type">lquery</code> sans joker pour que la
     correspondance se fasse sur plus que la correspondance exacte :
     </p><pre class="synopsis">
@           <em class="lineannotation"><span class="lineannotation">Correspondance sans vérification de casse, par exemple <code class="literal">a@</code> établit une correspondance avec <code class="literal">A</code></span></em>
*           <em class="lineannotation"><span class="lineannotation">Correspondance d'un préfixe pour un label, par exemple <code class="literal">foo*</code> établit une correspondance avec <code class="literal">foobar</code></span></em>
%           <em class="lineannotation"><span class="lineannotation">Correspondance avec les mots séparés par des tirets bas</span></em>
     </pre><p>
     Le comportement de <code class="literal">%</code> est un peu complexe. Il tente
     d'établir une correspondance avec des mots plutôt qu'avec un label
     complet. Par exemple, <code class="literal">foo_bar%</code> établit une
     correspondance avec <code class="literal">foo_bar_baz</code> mais pas avec
     <code class="literal">foo_barbaz</code>. S'il est combiné avec
     <code class="literal">*</code>, la correspondance du préfixe s'applique à chaque
     mot séparément. Par exemple, <code class="literal">foo_bar%*</code> établit une
     correspondance avec <code class="literal">foo1_bar2_baz</code>, mais pas avec
     <code class="literal">foo1_br2_baz</code>.
    </p><p>
     Vous pouvez aussi écrire de nombreux éléments non-étoiles, modifiés ou non, séparés avec
     <code class="literal">|</code> (OR) pour correspondre à au moins un de ces éléments, et
     vous pouvez mettre un <code class="literal">!</code> (NOT) au début d'un groupe non-étoile
     pour correspondre à tout label qui ne correspond à aucune alternative.
     Un quantificateur, s'il y a, va toujours à la fin du groupe ; cela signifie
     un certain nombre de correspondances pour le groupe entier (c'est-à-dire,
     un certain nombre de labels correspondants ou non correspondants à n'importe quelle
     alternative.)
    </p><p>
     Voici un exemple annoté d'une <code class="type">lquery</code> :
     </p><pre class="programlisting">
Top.*{0,2}.sport*@.!football|tennis{1,}.Russ*|Spain
a.  b.     c.      d.                   e.
     </pre><p>
     Cette requête établira une correspondance avec tout chemin qui :
    </p><div class="orderedlist"><ol class="orderedlist" type="a"><li class="listitem"><p>
       commence avec le label <code class="literal">Top</code>
      </p></li><li class="listitem"><p>
       et suit avec zéro ou deux labels jusqu'à
      </p></li><li class="listitem"><p>
       un label commençant avec le préfixe <code class="literal">sport</code> quelque
       soit la casse
      </p></li><li class="listitem"><p>
       puis un ou plusieurs labels, dont aucun ne correspond ni à
       <code class="literal">football</code> ni à <code class="literal">tennis</code>
      </p></li><li class="listitem"><p>
       et se termine enfin avec un label commençant par
       <code class="literal">Russ</code> ou correspond strictement à
       <code class="literal">Spain</code>.
      </p></li></ol></div></li><li class="listitem"><p><code class="type">ltxtquery</code> représente en quelque sorte une recherche
     plein texte pour la correspondance de valeurs <code class="type">ltree</code>. Une
     valeur <code class="type">ltxtquery</code> contient des mots, quelque fois avec
     les modificateurs <code class="literal">@</code>, <code class="literal">*</code>,
     <code class="literal">%</code> à la fin ; les modifications ont la même
     signification que dans un <code class="type">lquery</code>. Les mots peuvent être
     combinés avec <code class="literal">&amp;</code> (AND), <code class="literal">|</code> (OR),
     <code class="literal">!</code> (NOT) et des parenthèses. La différence clé d'une
     <code class="type">lquery</code> est que <code class="type">ltxtquery</code> établit une
     correspondance avec des mots sans relation avec leur position dans
     le chemin de labels.
    </p><p>
     Voici un exemple de <code class="type">ltxtquery</code> :
     </p><pre class="programlisting">
     Europe &amp; Russia*@ &amp; !Transportation
     </pre><p>
     Ceci établira une correspondance avec les chemins contenant le label
     <code class="literal">Europe</code> et tout label commençant par
     <code class="literal">Russia</code> (quelque soit la casse), mais pas les chemins
     contenant le label <code class="literal">Transportation</code>. L'emplacement de
     ces mots dans le chemin n'est pas important. De plus, quand
     <code class="literal">%</code> est utilisé, le mot peut établir une correspondance
     avec tout mot séparé par un tiret bas dans un label, quelque soit sa
     position.
    </p></li></ul></div><p>
   Note : <code class="type">ltxtquery</code> autorise un espace blanc entre des
   symboles mais <code class="type">ltree</code> et <code class="type">lquery</code> ne le permettent
   pas.
  </p></div>

### F\.22\.2\. Opérateurs et fonctions { id="LTREE-OPS-FUNCS" }

<div class="pgContent"><p>
   Le type <code class="type">ltree</code> dispose des opérateurs de comparaison habituels
   <code class="literal">=</code>, <code class="literal">&lt;&gt;</code>, <code class="literal">&lt;</code>,
   <code class="literal">&gt;</code>, <code class="literal">&lt;=</code>, <code class="literal">&gt;=</code>.
   Les comparaisons trient dans l'ordre du parcours d'un arbre, avec les
   enfants d'un nœud trié par le texte du label. De plus, les opérateurs
   spécialisés indiqués dans <a class="xref" href="ltree.html#LTREE-OP-TABLE" title="Tableau F.12. Opérateurs ltree">Tableau F.12</a> sont
   disponibles.
  </p><div class="table" id="LTREE-OP-TABLE"><p class="title"><strong>Tableau F.12. Opérateurs <code class="type">ltree</code></strong></p><div class="table-contents"><table class="table" summary="Opérateurs ltree" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Opérateur
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree</code> <code class="literal">@&gt;</code> <code class="type">ltree</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        L'argument gauche est-il un ancêtre de l'argument droit (ou
        identique) ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree</code> <code class="literal">&lt;@</code> <code class="type">ltree</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        L'argument gauche est-il un descendant de l'argument droit (ou
        identique) ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree</code> <code class="literal">~</code> <code class="type">lquery</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p class="func_signature">
        <code class="type">lquery</code> <code class="literal">~</code> <code class="type">ltree</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que <code class="type">ltree</code> établit une correspondance avec
        <code class="type">lquery</code> ??
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree</code> <code class="literal">?</code> <code class="type">lquery[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p class="func_signature">
        <code class="type">lquery[]</code> <code class="literal">?</code> <code class="type">ltree</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que <code class="type">ltree</code> établit une correspondance avec au moins un
        <code class="type">lquery</code> dans ce tableau ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree</code> <code class="literal">@</code> <code class="type">ltxtquery</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p class="func_signature">
        <code class="type">ltxtquery</code> <code class="literal">@</code> <code class="type">ltree</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que <code class="type">ltree</code> établit une correspondance avec
        <code class="type">ltxtquery</code> ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree</code> <code class="literal">||</code> <code class="type">ltree</code>
        → <code class="returnvalue">ltree</code>
       </p>
       <p>
        Concatène des chemins <code class="type">ltree</code>.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree</code> <code class="literal">||</code> <code class="type">text</code>
        → <code class="returnvalue">ltree</code>
       </p>
       <p class="func_signature">
        <code class="type">text</code> <code class="literal">||</code> <code class="type">ltree</code>
        → <code class="returnvalue">ltree</code>
       </p>
       <p>
        Convertit du texte en <code class="type">ltree</code> et concatène.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree[]</code> <code class="literal">@&gt;</code> <code class="type">ltree</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p class="func_signature">
        <code class="type">ltree</code> <code class="literal">&lt;@</code> <code class="type">ltree[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le tableau contient un ancêtre de
        <code class="type">ltree</code> ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree[]</code> <code class="literal">&lt;@</code> <code class="type">ltree</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p class="func_signature">
        <code class="type">ltree</code> <code class="literal">@&gt;</code> <code class="type">ltree[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le tableau contient un descendant de
        <code class="type">ltree</code> ??
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree[]</code> <code class="literal">~</code> <code class="type">lquery</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p class="func_signature">
        <code class="type">lquery</code> <code class="literal">~</code> <code class="type">ltree[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le tableau contient au moins un chemin correspondant à
        <code class="type">lquery</code> ??
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree[]</code> <code class="literal">?</code> <code class="type">lquery[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p class="func_signature">
        <code class="type">lquery[]</code> <code class="literal">?</code> <code class="type">ltree[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le tableau <code class="type">ltree</code> contient au moins un chemin
        correspondant à un <code class="type">lquery</code> ?
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree[]</code> <code class="literal">@</code> <code class="type">ltxtquery</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p class="func_signature">
        <code class="type">ltxtquery</code> <code class="literal">@</code> <code class="type">ltree[]</code>
        → <code class="returnvalue">boolean</code>
       </p>
       <p>
        Est-ce que le tableau contient au moins un chemin correspondant à
        <code class="type">ltxtquery</code> ??
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree[]</code> <code class="literal">?@&gt;</code> <code class="type">ltree</code>
        → <code class="returnvalue">ltree</code>
       </p>
       <p>
        Renvoie la première entrée du tableau ancêtre de
        <code class="type">ltree</code> ou NULL sinon.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree[]</code> <code class="literal">?&lt;@</code> <code class="type">ltree</code>
        → <code class="returnvalue">ltree</code>
       </p>
       <p>
        Renvoie la première entrée du tableau qui est un descendant de
        <code class="type">ltree</code> ou NULL sinon.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree[]</code> <code class="literal">?~</code> <code class="type">lquery</code>
        → <code class="returnvalue">ltree</code>
       </p>
       <p>
        Renvoie la première entrée du tableau établissant une correspondance avec
        <code class="type">lquery</code> et NULL sinon.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">ltree[]</code> <code class="literal">?@</code> <code class="type">ltxtquery</code>
        → <code class="returnvalue">ltree</code>
       </p>
       <p>
        Renvoie la première entrée du tableau établissant une correspondance avec
        <code class="type">ltxtquery</code> et NULL sinon.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Les opérateurs operators <code class="literal">&lt;@</code>, <code class="literal">@&gt;</code>,
   <code class="literal">@</code> et <code class="literal">~</code> ont des versions analogues
   <code class="literal">^&lt;@</code>, <code class="literal">^@&gt;</code>, <code class="literal">^@</code>,
   <code class="literal">^~</code>, qui sont identiques sauf qu'elles n'utilisent pas les
   index. Elles sont utiles pour tester.
  </p><p>
   Les fonctions disponibles sont indiquées dans
   <a class="xref" href="ltree.html#LTREE-FUNC-TABLE" title="Tableau F.13. Fonctions ltree">Tableau F.13</a>.
  </p><div class="table" id="LTREE-FUNC-TABLE"><p class="title"><strong>Tableau F.13. Fonctions <code class="type">ltree</code></strong></p><div class="table-contents"><table class="table" summary="Fonctions ltree" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Fonction
       </p>
       <p>
        Description
       </p>
       <p>
        Exemple(s)
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.33.6.6.2.2.1.1.1.1" class="indexterm"></a>
        <code class="function">subltree</code> ( <code class="type">ltree</code>, <em class="parameter"><code>start</code></em> <code class="type">integer</code>, <em class="parameter"><code>end</code></em> <code class="type">integer</code> )
        → <code class="returnvalue">ltree</code>
       </p>
       <p>
        Retourne le sous-chemin du <code class="type">ltree</code> à partir de la position
        <em class="parameter"><code>start</code></em> jusqu'à la position <em class="parameter"><code>end</code></em>-1
        (comptée à partir de 0).
       </p>
       <p>
        <code class="literal">subltree('Top.Child1.Child2', 1, 2)</code>
        → <code class="returnvalue">Child1</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.33.6.6.2.2.2.1.1.1" class="indexterm"></a>
        <code class="function">subpath</code> ( <code class="type">ltree</code>, <em class="parameter"><code>offset</code></em> <code class="type">integer</code>, <em class="parameter"><code>len</code></em> <code class="type">integer</code> )
        → <code class="returnvalue">ltree</code>
       </p>
       <p>
        Retourne le sous-ensemble du <code class="type">ltree</code> en commençant à
        la position <em class="parameter"><code>offset</code></em>, avec une longueur <em class="parameter"><code>len</code></em>.
        Si <em class="parameter"><code>offset</code></em> est négatif, le sous-ensemble débute depuis
        la fin de chemin et s'étend vers le début.
        Si <em class="parameter"><code>len</code></em> est négatif, cela élimine ce nombre (en valeur absolue)
        de labels depuis la fin du chemin.
       </p>
       <p>
        <code class="literal">subpath('Top.Child1.Child2', 0, 2)</code>
        → <code class="returnvalue">Top.Child1</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">subpath</code> ( <code class="type">ltree</code>, <em class="parameter"><code>offset</code></em> <code class="type">integer</code> )
        → <code class="returnvalue">ltree</code>
       </p>
       <p>
        Retourne le sous-ensemble du <code class="type">ltree</code> en commençant à
        la position <em class="parameter"><code>offset</code></em>, avec une longueur <em class="parameter"><code>len</code></em>.
        Si <em class="parameter"><code>offset</code></em> est négatif, le sous-ensemble débute depuis
        la fin de chemin et s'étend vers le début.
       </p>
       <p>
        <code class="literal">subpath('Top.Child1.Child2', 1)</code>
        → <code class="returnvalue">Child1.Child2</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.33.6.6.2.2.4.1.1.1" class="indexterm"></a>
        <code class="function">nlevel</code> ( <code class="type">ltree</code> )
        → <code class="returnvalue">integer</code>
       </p>
       <p>
        Retourne le nombre de label dans le chemin.
       </p>
       <p>
        <code class="literal">nlevel('Top.Child1.Child2')</code>
        → <code class="returnvalue">3</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.33.6.6.2.2.5.1.1.1" class="indexterm"></a>
        <code class="function">index</code> ( <em class="parameter"><code>a</code></em> <code class="type">ltree</code>, <em class="parameter"><code>b</code></em> <code class="type">ltree</code> )
        → <code class="returnvalue">integer</code>
       </p>
       <p>
        Retourne la position de la première occurrence de <em class="parameter"><code>b</code></em>
        dans <em class="parameter"><code>a</code></em>, ou -1 si non trouvé.
       </p>
       <p>
        <code class="literal">index('0.1.2.3.5.4.5.6.8.5.6.8', '5.6')</code>
        → <code class="returnvalue">6</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">index</code> ( <em class="parameter"><code>a</code></em> <code class="type">ltree</code>,  <em class="parameter"><code>b</code></em> <code class="type">ltree</code>, <em class="parameter"><code>offset</code></em> <code class="type">integer</code> )
        → <code class="returnvalue">integer</code>
       </p>
       <p>
        Retourne la position de la première occurrence de <em class="parameter"><code>b</code></em>
        dans <em class="parameter"><code>a</code></em>, ou -1 si non trouvé. La recherche débute à
        la position <em class="parameter"><code>offset</code></em> ; un <em class="parameter"><code>offset</code></em> négatif
        indique un départ à <em class="parameter"><code>-offset</code></em> label depuis la fin du chemin.
       </p>
       <p>
        <code class="literal">index('0.1.2.3.5.4.5.6.8.5.6.8', '5.6', -4)</code>
        → <code class="returnvalue">9</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.33.6.6.2.2.7.1.1.1" class="indexterm"></a>
        <code class="function">text2ltree</code> ( <code class="type">text</code> )
        → <code class="returnvalue">ltree</code>
       </p>
       <p>
        Convertit un <code class="type">text</code> en <code class="type">ltree</code>.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.33.6.6.2.2.8.1.1.1" class="indexterm"></a>
        <code class="function">ltree2text</code> ( <code class="type">ltree</code> )
        → <code class="returnvalue">text</code>
       </p>
       <p>
        Convertit un <code class="type">ltree</code> en <code class="type">text</code>.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.33.6.6.2.2.9.1.1.1" class="indexterm"></a>
        <code class="function">lca</code> ( <code class="type">ltree</code> [<span class="optional">, <code class="type">ltree</code> [<span class="optional">, ... </span>]</span>] )
        → <code class="returnvalue">ltree</code>
       </p>
       <p>
        Calcule le plus long ancêtre commun des chemins.
        (8 arguments sont supportés au maximum).
       </p>
       <p>
        <code class="literal">lca('1.2.3', '1.2.3.4.5.6')</code>
        → <code class="returnvalue">1.2</code>
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <code class="function">lca</code> ( <code class="type">ltree[]</code> )
        → <code class="returnvalue">ltree</code>
       </p>
       <p>
        Calcule le plus long ancêtre commun des chemins dans un tableau.
       </p>
       <p>
        <code class="literal">lca(array['1.2.3'::ltree, '1.2.3.4'])</code>
        → <code class="returnvalue">1.2</code>
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>

### F\.22\.3\. Index { id="LTREE-INDEXES" }

<div class="pgContent"><p>
   <code class="filename">ltree</code> accepte différents types d'index pouvant
   améliorer les performances des opérateurs indiqués :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Index B-tree sur <code class="type">ltree</code> :
     <code class="literal">&lt;</code>, <code class="literal">&lt;=</code>, <code class="literal">=</code>,
     <code class="literal">&gt;=</code>, <code class="literal">&gt;</code>
    </p></li><li class="listitem"><p>
     Index Hash sur <code class="type">ltree</code> :
     <code class="literal">=</code>
    </p></li><li class="listitem"><p>
     Index GiST sur <code class="type">ltree</code> (classe d'opérateurs
     <code class="literal">gist_ltree_ops</code>) :
     <code class="literal">&lt;</code>, <code class="literal">&lt;=</code>, <code class="literal">=</code>,
     <code class="literal">&gt;=</code>, <code class="literal">&gt;</code>,
     <code class="literal">@&gt;</code>, <code class="literal">&lt;@</code>,
     <code class="literal">@</code>, <code class="literal">~</code>, <code class="literal">?</code>
    </p><p>
     La classe d'opérateurs GiST <code class="literal">gist_ltree_ops</code> effectue une
     approximation sur un ensemble de chemins de labels sous format de
     signature bitmap. La taille de la signature par défaut est 8 octets.
     La longueur doit être un multiple positif de l'alignement d'un type
     <code class="type">int</code> (4 octets sur la plupart des machines) jusqu'à 2024.
     Des tailles de signatures plus longues permettent une recherche plus précise (en
     parcourant une fraction plus petite de l'index et moins de pages heap), au coût
     d'un plus large index.
    </p><p>
     Exemple de création d'un tel index avec une taille de signature par défaut
     de 8 octets :
    </p><pre class="programlisting">
     CREATE INDEX path_gist_idx ON test USING GIST (path);
    </pre><p>
     Exemple de création d'un tel index avec une taille de signature de 100
     octets :
    </p><pre class="programlisting">
CREATE INDEX path_gist_idx ON test USING GIST (path gist_ltree_ops(siglen=100));
    </pre></li><li class="listitem"><p>
     Index GiST sur <code class="type">ltree[]</code> (classe d'opérateurs
     <code class="literal">gist__ltree_ops</code> :
     <code class="literal">ltree[] &lt;@ ltree</code>, <code class="literal">ltree @&gt; ltree[]</code>,
     <code class="literal">@</code>, <code class="literal">~</code>, <code class="literal">?</code>
    </p><p>
     La classe d'opérateurs GiST <code class="literal">gist__ltree_ops</code> fonctionne
     de façon similaire à <code class="literal">gist_ltree_ops</code> et aussi prend
     une taille de signature en paramètre. La valeur par défaut de
     <code class="literal">siglen</code> dans <code class="literal">gist__ltree_ops</code> est 28
     octets.
    </p><p>
     Exemple de création d'un tel index avec la taille de signature par défaut
     de 28 octets :
    </p><pre class="programlisting">
     CREATE INDEX path_gist_idx ON test USING GIST (array_path);
    </pre><p>
     Note : ce type d'index est à perte.
    </p></li></ul></div></div>

### F\.22\.4\. Exemple { id="LTREE-EXAMPLE" }

<div class="pgContent"><p>
   Cet exemple utilise les données suivantes (disponibles dans le fichier
   <code class="filename">contrib/ltree/ltreetest.sql</code> des sources) :
  </p></div>

```sql
CREATE TABLE test (path ltree);
INSERT INTO test VALUES ('Top');
INSERT INTO test VALUES ('Top.Science');
INSERT INTO test VALUES ('Top.Science.Astronomy');
INSERT INTO test VALUES ('Top.Science.Astronomy.Astrophysics');
INSERT INTO test VALUES ('Top.Science.Astronomy.Cosmology');
INSERT INTO test VALUES ('Top.Hobbies');
INSERT INTO test VALUES ('Top.Hobbies.Amateurs_Astronomy');
INSERT INTO test VALUES ('Top.Collections');
INSERT INTO test VALUES ('Top.Collections.Pictures');
INSERT INTO test VALUES ('Top.Collections.Pictures.Astronomy');
INSERT INTO test VALUES ('Top.Collections.Pictures.Astronomy.Stars');
INSERT INTO test VALUES ('Top.Collections.Pictures.Astronomy.Galaxies');
INSERT INTO test VALUES ('Top.Collections.Pictures.Astronomy.Astronauts');
CREATE INDEX path_gist_idx ON test USING GIST (path);
CREATE INDEX path_idx ON test USING BTREE (path);
CREATE INDEX path_hash_idx ON test USING HASH (path);
  
```

<div class="pgContent"><p>
   Maintenant, nous avons une table <code class="structname">test</code> peuplée
   avec des données décrivant la hiérarchie ci-dessous :
  </p><pre class="programlisting">
                            Top
                         /   |  \
                 Science Hobbies Collections
                     /       |              \
            Astronomy   Amateurs_Astronomy Pictures
               /  \                            |
    Astrophysics  Cosmology                Astronomy
                                            /  |    \
                                     Galaxies Stars Astronauts
  </pre><p>
   Nous pouvons faire de l'héritage :
  </p><pre class="screen">
ltreetest=&gt; SELECT path FROM test WHERE path &lt;@ 'Top.Science';
                path
------------------------------------
 Top.Science
 Top.Science.Astronomy
 Top.Science.Astronomy.Astrophysics
 Top.Science.Astronomy.Cosmology
(4 rows)
  </pre><p>
   Voici quelques exemples de correspondance de chemins :
  </p><pre class="screen">
ltreetest=&gt; SELECT path FROM test WHERE path ~ '*.Astronomy.*';
                     path
-----------------------------------------------
 Top.Science.Astronomy
 Top.Science.Astronomy.Astrophysics
 Top.Science.Astronomy.Cosmology
 Top.Collections.Pictures.Astronomy
 Top.Collections.Pictures.Astronomy.Stars
 Top.Collections.Pictures.Astronomy.Galaxies
 Top.Collections.Pictures.Astronomy.Astronauts
(7 rows)

ltreetest=&gt; SELECT path FROM test WHERE path ~ '*.!pictures@.Astronomy.*';
                path
------------------------------------
 Top.Science.Astronomy
 Top.Science.Astronomy.Astrophysics
 Top.Science.Astronomy.Cosmology
(3 rows)
  </pre><p>
   Voici quelques exemples de recherche plein texte :
  </p><pre class="screen">
ltreetest=&gt; SELECT path FROM test WHERE path @ 'Astro*% &amp; !pictures@';
                path
------------------------------------
 Top.Science.Astronomy
 Top.Science.Astronomy.Astrophysics
 Top.Science.Astronomy.Cosmology
 Top.Hobbies.Amateurs_Astronomy
(4 rows)

ltreetest=&gt; SELECT path FROM test WHERE path @ 'Astro* &amp; !pictures@';
                path
------------------------------------
 Top.Science.Astronomy
 Top.Science.Astronomy.Astrophysics
 Top.Science.Astronomy.Cosmology
(3 rows)
  </pre><p>
   Construction d'un chemin en utilisant les fonctions :
  </p><pre class="screen">
ltreetest=&gt; SELECT subpath(path,0,2)||'Space'||subpath(path,2) FROM test WHERE path &lt;@ 'Top.Science.Astronomy';
                 ?column?
------------------------------------------
 Top.Science.Space.Astronomy
 Top.Science.Space.Astronomy.Astrophysics
 Top.Science.Space.Astronomy.Cosmology
(3 rows)
  </pre><p>
   Nous pouvons simplifier ceci en créant une fonction SQL qui insère un
   label à une position spécifiée dans un chemin :
  </p><pre class="screen">
CREATE FUNCTION ins_label(ltree, int, text) RETURNS ltree
    AS 'select subpath($1,0,$2) || $3 || subpath($1,$2);'
    LANGUAGE SQL IMMUTABLE;

ltreetest=&gt; SELECT ins_label(path,2,'Space') FROM test WHERE path &lt;@ 'Top.Science.Astronomy';
                ins_label
------------------------------------------
 Top.Science.Space.Astronomy
 Top.Science.Space.Astronomy.Astrophysics
 Top.Science.Space.Astronomy.Cosmology
(3 rows)
  </pre></div>

### F\.22\.5\. Transformations { id="LTREE-TRANSFORMS" }

<div class="pgContent"><p>
   L'extension <code class="literal">ltree_plpython3u</code> implémente les
   transformations du type <code class="type">ltree</code> pour PL/Python. Si elle est
   installée et indiquée lors de la création d'une fonction, les valeurs
   <code class="type">ltree</code> sont converties en listes Python. Il est à noter que
   l'inverse n'est pas encore supportée.
  </p><div class="caution"><h3 class="title">Attention</h3><p>
    Il est fortement recommandé que l'extension de transformation soit
    installée dans le même schéma que <code class="filename">ltree</code>. Sinon il
    existe un risque au moment de l'installation si le schéma de l'extension de
    transformation contient des objets définis par un utilisateur hostile.
   </p></div></div>

### F\.22\.6\. Auteurs { id="LTREE-AUTHORS" }

<div class="pgContent"><p>
   Tout le travail a été réalisé par Teodor Sigaev
   (<code class="email">&lt;<a class="email" href="mailto:teodor@stack.net">teodor@stack.net</a>&gt;</code>) et Oleg Bartunov
   (<code class="email">&lt;<a class="email" href="mailto:oleg@sai.msu.su">oleg@sai.msu.su</a>&gt;</code>). Voir
   <a class="ulink" href="http://www.sai.msu.su/~megera/postgres/gist" target="_top">http://www.sai.msu.su/~megera/postgres/gist</a> pour des
   informations supplémentaires. Les auteurs voudraient remercier Eugeny
   Rodichev pour son aide. Commentaires et rapports de bogue sont les
   bienvenus.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="lo.html" title="F.21. lo  --  gérer les Large Objects"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.21. lo  --  gérer les Large Objects</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/ltree.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pageinspect.html" title="F.23. pageinspect  --  inspection bas niveau des blocs d&#x27;une base de données">F.23. pageinspect  --  inspection bas niveau des blocs d&#x27;une base de données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/ltree.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ltree.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
