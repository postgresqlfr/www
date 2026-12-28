---
title: "67.3. Fonctions de support B-Tree"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="btree.html">Index B-Tree</a></span> » <span class="breadcrumb-node">Fonctions de support B-Tree</span><div class="supported-versions">Supported Versions: <strong>16</strong> / <a href="../15/btree-support-funcs.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="btree-behavior.html" title="67.2. Comportement des classes d&#x27;opérateur B-Tree"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 67.2. Comportement des classes d&#x27;opérateur B-Tree</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="btree.html" title="Chapitre 67. Index B-Tree"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/btree-support-funcs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="btree-implementation.html" title="67.4. Implémentation">67.4. Implémentation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 67\.3\. Fonctions de support B\-Tree { id="BTREE-SUPPORT-FUNCS" }

<div class="pgContent"><p>
   Comme montré dans <a class="xref" href="xindex.html#XINDEX-BTREE-SUPPORT-TABLE" title="Tableau 38.9. Fonctions d'appui de B-tree">Tableau 38.9</a>, btree
   définit une fonction de support obligatoire et quatre facultatives. Les
   cinq méthodes définies par l'utilisateur sont :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="function">order</code></span></dt><dd><p>
      Pour chaque combinaison de types de données pour laquelle une famille
      d'opérateur B-tree fournit des opérateurs de comparaison, elle doit
      fournir une fonction de support de comparaison inscrite dans
      <code class="structname">pg_amproc</code> avec la fonction de support 1 et
      <code class="structfield">amproclefttype</code>/<code class="structfield">amprocrighttype</code>
      égaux aux types de données gauche et droit pour la comparaison
      (c'est-à-dire les mêmes types de données que l'opérateur correspondant a
      inscrit dans <code class="structname">pg_amop</code>). La fonction de
      comparaison doit prendre en entrée deux valeurs non nulles
      <em class="replaceable"><code>A</code></em> et <em class="replaceable"><code>B</code></em> et
      retourner une valeur <code class="type">int32</code> qui est <code class="literal">&lt;</code>
      <code class="literal">0</code>, <code class="literal">0</code>, ou <code class="literal">&gt;</code>
      <code class="literal">0</code> quand, respectivement <em class="replaceable"><code>A</code></em>
      <code class="literal">&lt;</code> <em class="replaceable"><code>B</code></em>,
      <em class="replaceable"><code>A</code></em> <code class="literal">=</code>
      <em class="replaceable"><code>B</code></em>, ou <em class="replaceable"><code>A</code></em>
      <code class="literal">&gt;</code> <em class="replaceable"><code>B</code></em>. Une valeur de
      retour NULL est également interdite : toutes les valeurs du type de
      données doivent être comparables. Voir
      <code class="filename">src/backend/access/nbtree/nbtcompare.c</code> pour plus
      d'exemples.
     </p><p>
      Si les valeurs comparées sont d'un type avec collation, l'identifiant de
      collation approprié sera passé à la fonction de support de comparaison,
      en utilisant le mécanisme standard
      <code class="function">PG_GET_COLLATION()</code>.
     </p></dd><dt><span class="term"><code class="function">sortsupport</code></span></dt><dd><p>
      De manière facultative, une famille d'opérateurs B-tree peut fournir une
      ou plusieurs fonctions <em class="firstterm">sort support</em>, inscrites
      comme fonctions de support numéro 2. Ces fonctions permettent
      d'implémenter des comparaisons dans l'optique de tri de manière plus
      efficace qu'appeler naivement la fonction de support de comparaison.
      Les API impliquées pour cela sont définies dans
      <code class="filename">src/include/utils/sortsupport.h</code>.
     </p></dd><dt><span class="term"><code class="function">in_range</code></span></dt><dd><a id="id-1.10.18.5.3.3.2.1" class="indexterm"></a><a id="id-1.10.18.5.3.3.2.2" class="indexterm"></a><p>
      De manière facultative, une famille d'opérateurs B-tree peut fournir une
      ou plusieurs fonctions de support <em class="firstterm">in_range</em>
      inscrites comme fonction de support numéro 3. Celles-ci ne sont pas
      utilisées durant les opérations d'index B-tree ; mais plutôt, elles
      étendent les sémantiques de la famille d'opérateurs de telle manière
      qu'elles puissent supporter les clauses de fenêtrage contenant les types
      de limite de cadre <code class="literal">RANGE</code>
      <em class="replaceable"><code>décalage</code></em> <code class="literal">PRECEDING</code> et
      <code class="literal">RANGE</code> <em class="replaceable"><code>décalage</code></em>
      <code class="literal">FOLLOWING</code> (voir <a class="xref" href="sql-expressions.html#SYNTAX-WINDOW-FUNCTIONS" title="4.2.8. Appels de fonction de fenêtrage">Section 4.2.8</a>). Fondamentalement, les
      informations supplémentaires fournies sont comment additionner et
      soustraire une valeur d'un <em class="replaceable"><code>décalage</code></em> d'une
      manière qui est compatible avec le tri de données de la famille.
     </p><p>
      Une fonction <code class="function">in_range</code> doit avoir la signature
      </p><pre class="synopsis">
in_range(<em class="replaceable"><code>val</code></em> type1, <em class="replaceable"><code>base</code></em> type1, <em class="replaceable"><code>offset</code></em> type2, <em class="replaceable"><code>sub</code></em> bool, <em class="replaceable"><code>less</code></em> bool)
returns bool
      </pre><p>
      <em class="replaceable"><code>val</code></em> et <em class="replaceable"><code>base</code></em>
      doivent être du même type, qui est un des types supportés par la famille
      d'opérateur (c'est-à-dire un type pour lequel elle fournit un tri).
      Cependant, <em class="replaceable"><code>offset</code></em> peut être d'un type de
      données différent, qui peut par ailleurs ne pas être supporté par la
      famille. Un exemple est que la famille <code class="literal">time_ops</code>
      incluse par défaut fournit une fonction <code class="function">in_range</code>
      qui a un <em class="replaceable"><code>offset</code></em> de type
      <code class="type">interval</code>. Une famille peut fournir des fonctions
      <code class="function">in_range</code> pour n'importe lesquels des types de
      données qu'elle supporte, et un ou plusieurs types
      <em class="replaceable"><code>offset</code></em>. Chaque fonction
      <code class="function">in_range</code> devrait être inscrite dans
      <code class="structname">pg_amproc</code> avec
      <code class="structfield">amproclefttype</code> égal à <code class="type">type1</code> et
      <code class="structfield">amprocrighttype</code> égal à <code class="type">type2</code>.
     </p><p>
      Les sémantiques essentielles pour une fonction
      <code class="function">in_range</code> dépendent des deux paramètres de drapeau
      booléens. Elle devrait ajouter ou soustraire
      <em class="replaceable"><code>base</code></em> et <em class="replaceable"><code>offset</code></em>,
      puis comparer <em class="replaceable"><code>val</code></em> au résultat, comme
      ceci :

      </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
         si <code class="literal">!</code><em class="replaceable"><code>sub</code></em> et
         <code class="literal">!</code><em class="replaceable"><code>less</code></em>,
         renvoyer <em class="replaceable"><code>val</code></em> <code class="literal">&gt;=</code>
         (<em class="replaceable"><code>base</code></em> <code class="literal">+</code>
         <em class="replaceable"><code>offset</code></em>)
        </p></li><li class="listitem"><p>
         si <code class="literal">!</code><em class="replaceable"><code>sub</code></em>
         et <em class="replaceable"><code>less</code></em>,
         renvoyer <em class="replaceable"><code>val</code></em> <code class="literal">&lt;=</code>
         (<em class="replaceable"><code>base</code></em> <code class="literal">+</code>
         <em class="replaceable"><code>offset</code></em>)
        </p></li><li class="listitem"><p>
         si <em class="replaceable"><code>sub</code></em>
         et <code class="literal">!</code><em class="replaceable"><code>less</code></em>,
         renvoyer <em class="replaceable"><code>val</code></em> <code class="literal">&gt;=</code>
         (<em class="replaceable"><code>base</code></em> <code class="literal">-</code>
         <em class="replaceable"><code>offset</code></em>)
        </p></li><li class="listitem"><p>
         si <em class="replaceable"><code>sub</code></em> et <em class="replaceable"><code>less</code></em>,
         renvoyer <em class="replaceable"><code>val</code></em> <code class="literal">&lt;=</code>
         (<em class="replaceable"><code>base</code></em> <code class="literal">-</code>
         <em class="replaceable"><code>offset</code></em>)
        </p></li></ul></div><p>

      Avant de procéder, la fonction devrait vérifier le signe d'<em class="replaceable"><code>
       offset</code></em> : s'il est inférieur à zéro, lever l'erreur
      <code class="literal">ERRCODE_INVALID_PRECEDING_OR_FOLLOWING_SIZE</code> (22013)
      avec un message d'erreur tel que <span class="quote">« <span class="quote">taille précédente ou suivante
       invalide dans la fonction de fenêtrage</span> »</span>. (Cela est requis par le
      standard SQL, bien que des familles d'opérateur non standards pourraient
      peut être choisir d'ignorer cette restriction, puisqu'il n'y a pas
      vraiment de nécessité de sémantique dans ce cas.)  Cette exigence est
      déléguée à la fonction <code class="function">in_range</code> si bien que le code
      du moteur n'a pas besoin de comprendre ce que <span class="quote">« <span class="quote">inférieur à
       zéro</span> »</span> signifie pour un type de données particulier.
     </p><p>
      Une autre attente est que les fonctions <code class="function">in_range</code>
      devraient, si applicable, éviter de générer une erreur si
      <em class="replaceable"><code>base</code></em> <code class="literal">+</code>
      <em class="replaceable"><code>offset</code></em> ou <em class="replaceable"><code>base</code></em>
      <code class="literal">-</code> <em class="replaceable"><code>offset</code></em> devait causer un
      débordement. Le résultat de comparaison correct peut être déterminé même
      si cette valeur devait être en dehors de l'intervalle des valeurs du
      type de données. Notez que si le type de données inclut des concepts
      tels que <span class="quote">« <span class="quote">infinity</span> »</span> ou <span class="quote">« <span class="quote">NaN</span> »</span>, des précautions
      supplémentaires pourraient être nécessaires pour s'assurer que les
      résultats de <code class="function">in_range</code> soient en accord avec l'ordre
      de tri normal de la famille d'opérateurs.
     </p><p>
      Les résultats de la fonction <code class="function">in_range</code> doivent être
      cohérents avec l'ordre de tri imposé par la famille d'opérateurs. Pour
      être précis, pour n'importe quelles valeurs fixées de
      <em class="replaceable"><code>offset</code></em> et <em class="replaceable"><code>sub</code></em>,
      alors :

      </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
         Si <code class="function">in_range</code> avec <em class="replaceable"><code>less</code></em> =
         true est vrai pour certains <em class="replaceable"><code>val1</code></em>
         et <em class="replaceable"><code>base</code></em>, il doit être vrai pour chaque
         <em class="replaceable"><code>val2</code></em> <code class="literal">&lt;=</code>
         <em class="replaceable"><code>val1</code></em> avec le même
         <em class="replaceable"><code>base</code></em>.
        </p></li><li class="listitem"><p>
         Si <code class="function">in_range</code> avec <em class="replaceable"><code>less</code></em> =
         true est faux pour certains <em class="replaceable"><code>val1</code></em>
         et <em class="replaceable"><code>base</code></em>, il doit être faux pour chaque
         <em class="replaceable"><code>val2</code></em> <code class="literal">&gt;=</code>
         <em class="replaceable"><code>val1</code></em> avec le même
         <em class="replaceable"><code>base</code></em>.
        </p></li><li class="listitem"><p>
         Si <code class="function">in_range</code> avec <em class="replaceable"><code>less</code></em> =
         true est vrai pour certains <em class="replaceable"><code>val</code></em>
         et <em class="replaceable"><code>base1</code></em>, il doit être vrai pour chaque
         <em class="replaceable"><code>base2</code></em> <code class="literal">&gt;=</code>
         <em class="replaceable"><code>base1</code></em> avec le même
         <em class="replaceable"><code>val</code></em>.
        </p></li><li class="listitem"><p>
         Si <code class="function">in_range</code> avec <em class="replaceable"><code>less</code></em> =
         true est faux pour certains <em class="replaceable"><code>val</code></em>
         et <em class="replaceable"><code>base1</code></em>, il doit être faux pour chaque
         <em class="replaceable"><code>base2</code></em> <code class="literal">&lt;=</code>
         <em class="replaceable"><code>base1</code></em> avec le même
         <em class="replaceable"><code>val</code></em>.
        </p></li></ul></div><p>

      Des déclarations similaires avec des conditions inversées continuent à
      s'appliquer quand <em class="replaceable"><code>less</code></em> = false.
     </p><p>
      Si le type est trié (<code class="type">type1</code>) par rapport à une collation,
      l'OID de collation approprié sera passé à la fonction
      <code class="function">in_range</code> en utilisant le mécanisme standard
      <code class="function">PG_GET_COLLATION()</code>.
     </p><p>
      Les fonctions <code class="function">in_range</code> n'ont pas besoin de gérer
      les valeurs en entrée NULL, et typiquement elles seront marquées comme
      strict.
     </p></dd><dt><span class="term"><code class="function">equalimage</code></span></dt><dd><p>
      Une famille d'opérateurs B-tree facultative peut fournir les fonctions de
      support <code class="function">equalimage</code> (<span class="quote">« <span class="quote">l'égalité implique une
       égalité d'image</span> »</span>), inscrites comme fonctions de support numéro 4.
      Ces fonctions permettent au code du moteur de déterminer quand il est
      sûr d'appliquer l'optimisation de dédoublonnage B-tree. Actuellement, les
      fonctions <code class="function">equalimage</code> sont seulement appelées lors
      de la construction ou reconstruction d'un index.
     </p><p>
      Une fonction <code class="function">equalimage</code> doit avoir comme signature
      </p><pre class="synopsis">
equalimage(<em class="replaceable"><code>opcintype</code></em> <code class="type">oid</code>) returns bool
      </pre><p>
      La valeur retournée est une information statique relative à une classe
      d'opérateur et une collation. Retourner <code class="literal">true</code> indique
      que la fonction <code class="function">order</code> pour la classe d'opérateurs
      est garantie de retourner seulement <code class="literal">0</code> (<span class="quote">« <span class="quote">les
       arguments sont égaux</span> »</span>) quand ses arguments
      <em class="replaceable"><code>A</code></em> et <em class="replaceable"><code>B</code></em> sont aussi
      interchangeables sans aucune perte d'information sémantique. Ne pas
      inscrire une fonction <code class="function">equalimage</code> ou retourner
      <code class="literal">false</code> indique que cette condition ne peut être tenue.
     </p><p>
      L'argument <em class="replaceable"><code>opcintype</code></em> est le
      <code class="literal"><code class="structname">pg_type</code>.oid</code> du type de
      données que la classe d'opérateurs indexe. Ceci est une commodité qui
      permet de réutiliser la même fonction <code class="function">equalimage</code>
      sous-jacente entre plusieurs classes d'opérateurs. Si
      <em class="replaceable"><code>opcintype</code></em> est un type de données collationné,
      l'identifiant de collation appropriée sera passé à la fonction
      <code class="function">equalimage</code>, par le mécanisme standard
      <code class="function">PG_GET_COLLATION()</code>.
     </p><p>
      Tant que la classe d'opérateurs est concernée, retourner
      <code class="literal">true</code> indique que le dédoublement est sûr (ou sûr pour
      la collation dont l'identifiant a été passé à sa fonction
      <code class="function">equalimage</code>). Cependant, le code du moteur
      considérera le dédoublonnage sécurisé pour un index, si
      <span class="emphasis"><em>chaque</em></span> colonne indexée utilise une classe
      d'opérateur ayant inscrit une fonction <code class="function">equalimage</code>,
      et si chaque fonction retourne <code class="literal">true</code> par appel.
     </p><p>
      L'égalité d'image est <span class="emphasis"><em>presque</em></span> la même condition
      qu'une simple égalité bit à bit. Il n'y a qu'une seule et subtile
      différence : en indexant un type de données <span class="quote">« <span class="quote">varlena</span> »</span>,
      la représentation sur disque de deux images de données égales peuvent ne
      pas être identiques bit à bit, à cause des incohérences lors de
      l'application de la compression <acronym class="acronym">TOAST</acronym> sur les données
      en entrée. Dans les règles, quand une fonction
      <code class="function">equalimage</code> d'une classe d'opérateurs retourne
      <code class="literal">true</code>, on peut présumer sans se tromper que la
      fonction C <code class="literal">datum_image_eq()</code> correspondra avec la
      fonction <code class="function">order</code> de la classe d'opérateurs (sous
      réserve que le même identifiant de collation soit passé aux fonctions
      <code class="function">equalimage</code> et <code class="function">order</code>).
     </p><p>
      Le code du moteur est fondamentalement incapable de déduire quoi que ce
      soit au sujet du statut <span class="quote">« <span class="quote">l'égalité implique l'égalité
       d'image</span> »</span> d'une classe d'opérateurs incluse dans une famille de
      types de données multiples en se basant sur les détails d'autres classes
      d'opérateur de la même famille. Aussi, il n'est pas pertinent pour une
      famille d'opérateurs d'inscrire une fonction
      <code class="function">equalimage</code> inter-type, et essayer déclenchera une
      error. En effet, le statut de <span class="quote">« <span class="quote">l'égalité implique l'égalité
       d'image</span> »</span> ne dépend pas juste de la sémantique de l'ordre/égalité,
      qui est plus ou moins définie au niveau de la famille d'opérateurs. En
      général, les sémantiques d'un type particulier de données doivent être
      considérées séparément.
     </p><p>
      La convention suivie par les classes d'opérateurs incluses avec la
      distribution principale <span class="productname">PostgreSQL</span> est
      d'inscrire une fonction générique <code class="function">equalimage</code>. La
      plupart des classes d'opérateurs inscrivent
      <code class="function">btequalimage()</code>, qui indique que le dédoublonnage
      est sécurisé sans conditions. Les classes d'opérateurs pour les types de
      données collationnés comme <code class="type">text</code> inscrivent
      <code class="function">btvarstrequalimage()</code>, qui indique que le
      dédoublonnage est sécurisé avec les collations déterministes. La bonne
      pratique pour une extension tierce est d'inscrire leur propre fonction
      personnalisée pour garder le contrôle.
     </p></dd><dt><span class="term"><code class="function">options</code></span></dt><dd><p>
      En option, une famille d'opérateurs B-tree peut fournir des fonctions de
      support des <code class="function">options</code> (<span class="quote">« <span class="quote">options spécifiques à
       la classe d'opérateurs</span> »</span>), enregistrées sous le numéro 5 des
      fonctions de support. Ces fonctions définissent un ensemble de
      paramètres visibles à l'utilisateur et contrôlant le comportement de la
      classe d'opérateurs.
     </p><p>
      Une fonction de support <code class="function">options</code> doit avoir cette
      signature 
      </p><pre class="synopsis">
options(<em class="replaceable"><code>relopts</code></em> <code class="type">local_relopts *</code>) returns void
      </pre><p>
      La fonction se voit fournie un pointeur vers une structure
      <code class="structname">local_relopts</code> qui doit être remplie avec un
      ensemble d'options spécifiques à une classe d'opérateurs. Les options
      sont accessibles à partir des autres fonctions de support en utilisant
      les macros <code class="literal">PG_HAS_OPCLASS_OPTIONS()</code> et
      <code class="literal">PG_GET_OPCLASS_OPTIONS()</code>.
     </p><p>
      Actuellement, aucune classe d'opérateurs B-Tree n'a de fonction de
      support <code class="function">options</code>. B-tree n'autorise pas une
      représentation flexible des clés comme GiST, SP-GiST, GIN et BRIN le
      font. Donc, <code class="function">options</code> n'a probablement pas beaucoup
      d'intérêt pour la méthode d'accès aux index B-tree actuellement.
      Néanmoins, cette fonction de support a été ajouté au B-tree par
      cohérence, et trouvera probablement son utilité lors des prochaines
      évolutions du B-tree dans <span class="productname">PostgreSQL</span>.
     </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="btree-behavior.html" title="67.2. Comportement des classes d&#x27;opérateur B-Tree"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 67.2. Comportement des classes d&#x27;opérateur B-Tree</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="btree.html" title="Chapitre 67. Index B-Tree"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/btree-support-funcs.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="btree-implementation.html" title="67.4. Implémentation">67.4. Implémentation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/btree-support-funcs.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/btree.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
