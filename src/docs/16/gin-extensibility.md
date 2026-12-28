---
title: "70.3. Extensibilité"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="gin.html">Index GIN</a></span> » <span class="breadcrumb-node">Extensibilité</span><div class="supported-versions">Supported Versions: <strong>16</strong> / <a href="../15/gin-extensibility.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="gin-builtin-opclasses.html" title="70.2. Classes d&#x27;opérateur natives"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 70.2. Classes d&#x27;opérateur natives</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="gin.html" title="Chapitre 70. Index GIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/gin-extensibility.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="gin-implementation.html" title="70.4. Implantation">70.4. Implantation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 70\.3\. Extensibilité { id="GIN-EXTENSIBILITY" }

<div class="pgContent"><p>
   L'interface <acronym class="acronym">GIN</acronym> a un haut niveau d'abstraction. De ce
   fait, la personne qui code la méthode d'accès n'a besoin d'implanter que
   les sémantiques du type de données accédé. La couche
   <acronym class="acronym">GIN</acronym> prend en charge la gestion de la concurrence, des
   traces et des recherches dans la structure de l'arbre.
  </p><p>
   Pour développer une méthode d'accès <acronym class="acronym">GIN</acronym> fonctionnelle,
   il suffit d'implanter quelques méthodes utilisateur. Celles-ci définissent
   le comportement des clés dans l'arbre et les relations entre clés, valeurs
   d'éléments indexées et requêtes indexables. En résumé,
   <acronym class="acronym">GIN</acronym> combine extensibilité, généricité, réutilisation
   du code, et une interface claire.
  </p><p>
   Voici les deux méthodes qu'une classe d'opérateurs <acronym class="acronym">GIN</acronym>
   doit fournir sont :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="function">Datum *extractValue(Datum inputValue, int32 *nkeys,
      bool **nullFlags)</code></span></dt><dd><p>
      Retourne un tableau de clés alloué par palloc en fonction d'un élément à
      indexer. Le nombre de clés renvoyées doit être stocké dans
      <code class="literal">*nkeys</code>. Si une des clés peut être nulle, allouez
      aussi par palloc un tableau de <code class="literal">*nkeys</code> champs de type
      <code class="type">bool</code>, stockez son adresse dans
      <code class="literal">*nullFlags</code>, et positionnez les drapeaux null où ils
      doivent l'être. <code class="literal">*nullFlags</code> peut être laissé à
      <code class="symbol">NULL</code> (sa valeur initiale) si aucune clé n'est nulle.
      La valeur retournée peut être <code class="symbol">NULL</code> si l'élément ne
      contient aucune clé.
     </p></dd><dt><span class="term"><code class="function">Datum *extractQuery(Datum query, int32 *nkeys,
      StrategyNumber n, bool **pmatch, Pointer **extra_data,
      bool **nullFlags, int32 *searchMode)</code></span></dt><dd><p>
      Renvoie un tableau de clés en fonction de la valeur à rechercher ;
      c'est-à-dire que <code class="literal">query</code> est la valeur du côté droit
      d'un opérateur indexable dont le côté gauche est la colonne indexée.
      <code class="literal">n</code> est le numéro de stratégie de l'opérateur dans la
      classe d'opérateurs (voir <a class="xref" href="xindex.html#XINDEX-STRATEGIES" title="38.16.2. Stratégies des méthode d'indexation">Section 38.16.2</a>). Souvent,
      <code class="function">extractQuery</code> doit consulter <code class="literal">n</code>
      pour déterminer le type de données de <code class="literal">query</code> et la
      méthode à utiliser pour extraire les valeurs des clés. Le nombre de
      clés renvoyées doit être stocké dans <code class="literal">*nkeys</code>. Si une
      des clés peut être nulle, allouez aussi par palloc un tableau de
      <code class="literal">*nkeys</code> champs de type <code class="type">bool</code>, stockez son
      adresse dans <code class="literal">*nullFlags</code>, et positionnez les drapeaux
      <code class="symbol">NULL</code> où ils doivent l'être.
      <code class="literal">*nullFlags</code> peut être laissé à NULL (sa valeur
      initiale) si aucune clé n'est nulle. La valeur de retour peut être
      <code class="symbol">NULL</code> si <code class="literal">query</code> ne contient aucune
      clé.
     </p><p>
      <code class="literal">searchMode</code> est un argument de sortie qui permet à
      <code class="function">extractQuery</code> de spécifier des détails sur comment
      la recherche sera effectuée. Si <code class="literal">*searchMode</code> est
      positionné à <code class="literal">GIN_SEARCH_MODE_DEFAULT</code> (qui est la
      valeur à laquelle il est initialisé avant l'appel), seuls les éléments
      qui correspondent à au moins une des clés retournées sont considérés
      comme des candidats de correspondance. Si
      <code class="literal">*searchMode</code> est positionné à
      <code class="literal">GIN_SEARCH_MODE_INCLUDE_EMPTY</code>, alors en plus des
      éléments qui contiennent au moins une clé correspondante, les éléments
      qui ne contiennent aucune clé sont aussi considérées comme des
      candidats de correspondance. (Ce mode est utile pour implémenter un
      opérateur « est le sous-ensemble de », par exemple.) Si
      <code class="literal">*searchMode</code> est positionné à
      <code class="literal">GIN_SEARCH_MODE_ALL</code>, alors tous les éléments non
      nuls de l'index sont candidats de correspondance, qu'ils aient une clé
      qui corresponde à celles retournées ou non. (Ce mode est beaucoup plus
      lent que les deux autres, mais il peut être nécessaire pour implanter
      des cas exceptionnels correctement. Un opérateur qui a besoin de ce
      mode dans la plupart des cas n'est probablement pas un bon candidat
      pour une classe d'opérateurs GIN.) Les symboles à utiliser pour
      configurer ce mode sont définis dans
      <code class="filename">access/gin.h</code>.
     </p><p>
      <code class="literal">pmatch</code> est un argument de sortie à utiliser quand une
      correspondance partielle est permise. Pour l'utiliser,
      <code class="function">extractQuery</code> doit allouer un tableau de booléens
      <code class="literal">*nkeys</code> et stocker son adresse dans
      <code class="literal">*pmatch</code>. Chaque élément du tableau devrait être
      positionné à true si la clé correspondante  nécessite une
      correspondance partielle, et à false sinon. Si
      <code class="literal">*pmatch</code> est configuré à <code class="symbol">NULL</code>, alors
      GIN suppose qu'une correspondance partielle n'est pas nécessaire. La
      variable est initialisée à <code class="symbol">NULL</code> avant l'appel, et peut
      donc être simplement ignorée par les classes d'opérateurs qui ne gèrent
      pas les correspondances partielles.
     </p><p>
      <code class="literal">extra_data</code> est un argument de sortie qui autorise
      <code class="function">extractQuery</code> à passer des données supplémentaires
      aux méthodes <code class="function">consistent</code> et
      <code class="function">comparePartial</code>. Pour l'utiliser,
      <code class="function">extractQuery</code> doit allouer un tableau de pointeurs
      <code class="literal">*nkeys</code> et stocker son adresse dans
      <code class="literal">*extra_data</code>, puis stocker ce qu'il souhaite dans les
      pointeurs individuels. La variable est initialisée à
      <code class="symbol">NULL</code> avant l'appel, afin que ce paramètre soit
      simplement ignoré par une classe d'opérateurs qui n'a pas besoin de
      données supplémentaires. Si <code class="literal">*extra_data</code> est
      positionné, le tableau dans son ensemble est passé à la méthode
      <code class="function">consistent</code>, et l'élément approprié à la méthode
      <code class="function">comparePartial</code>.
     </p></dd></dl></div><p>
   Une classe d'opérateurs doit aussi fournir une fonction pour vérifier si un
   élément indexé correspond à la requête. Elle vient en deux versions, une
   fonction booléenne <code class="function">consistent</code> et une fonction
   ternaire <code class="function">triConsistent</code>. Cette dernière couvre les
   fonctionnalités des deux, donc fournir uniquement
   <code class="function">triConsistent</code> est suffisant. Cependant, si la
   variante booléenne est bien moins coûteuse à calculer, il peut être
   avantageux de fournir les deux. Si seule la variante booléenne est
   fournie, certaines optimisations dépendant de la réfutation d'éléments
   d'index avant de récupérer toutes les clés sont désactivées.
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="function">bool consistent(bool check[], StrategyNumber n, Datum query,
      int32 nkeys, Pointer extra_data[], bool *recheck,
      Datum queryKeys[], bool nullFlags[])</code></span></dt><dd><p>
      Retourne true si un élément indexé répond à l'opérateur de requête
      possédant le numéro de stratégie <code class="literal">n</code> (ou pourrait le
      satisfaire si l'indication recheck est retournée). Cette fonction n'a
      pas d'accès direct aux valeurs des éléments indexés. Au lieu de cela,
      ce qui est disponible, c'est la connaissance de quelles valeurs de clés
      extraites de la requête apparaissent dans un élément indexé donné. Le
      tableau <code class="literal">check</code> a une longueur de
      <code class="literal">nkeys</code>, qui est identique au nombre de clés retourné
      précédemment par <code class="function">extractQuery</code> pour cette donnée
      <code class="literal">query</code>. Chaque élément du tableau
      <code class="literal">check</code> est true si l'élément indexé contient la clé
      de requête correspondante, c'est à dire, si (check[i] == true), la
      i-ème clé du tableau résultat de <code class="function">extractQuery</code> est
      présente dans l'élément indexé. La donnée <code class="literal">query</code>
      originale est passée au cas où la méthode
      <code class="function">consistent</code> aurait besoin de le consulter, de même
      que les tableaux <code class="literal">queryKeys[]</code> et <code class="literal">nullFlags
      []</code> retournés précédemment par
      <code class="function">extractQuery</code>. <code class="literal">extra_data</code> est le
      tableau de données supplémentaires renvoyé par
      <code class="function">extractQuery</code>, ou <code class="symbol">NULL</code> si aucun.
     </p><p>
      Quand <code class="function">extractQuery</code> renvoie une clé nulle dans
      <code class="literal">queryKeys[]</code>, l'élément correspondant de
      <code class="literal">check[]</code> est true si l'élément indexé contient une
      clé nulle ; c'est-à-dire que la sémantique de <code class="literal">check
      []</code> est comme celle de <code class="literal">IS NOT DISTINCT
      FROM</code>. La fonction <code class="function">consistent</code> peut
      examiner l'élément correspondant de <code class="literal">nullFlags[]</code> si
      elle a besoin de faire la différence entre une correspondance de
      valeur « normale » et une correspondance nulle.
     </p><p>
      En cas de réussite, <code class="literal">*recheck</code> devrait être positionné
      à true si les enregistrements de la table doivent être revérifiées par
      rapport à l'opérateur de la requête, ou à false si le test d'index est
      exact. Autrement dit, une valeur de retour à false garantit que
      l'enregistrement de la table ne correspond pas ; une valeur de
      retour à true avec <code class="literal">*recheck</code> à false garantit que
      l'enregistrement de la table correspond à la requête ; et une
      valeur de retour à true avec <code class="literal">*recheck</code> à true
      signifie que l'enregistrement de la table pourrait correspondre à la
      requête, et qu'il doit être récupéré et re-vérifié en évaluant
      l'opérateur de la requête directement sur l'élément initialement
      indexé.
     </p></dd><dt><span class="term"><code class="function">GinTernaryValue triConsistent(GinTernaryValue check[], StrategyNumber n, Datum query,
      int32 nkeys, Pointer extra_data[],
      Datum queryKeys[], bool nullFlags[])</code></span></dt><dd><p>
      <code class="function">triConsistent</code> est similaire à
      <code class="function">consistent</code>, mais en lieu de booléens dans le
      vecteur <code class="literal">check</code>, il y a trois valeurs possibles pour
      chaque clé : <code class="literal">GIN_TRUE</code>,
      <code class="literal">GIN_FALSE</code> et <code class="literal">GIN_MAYBE</code>.
      <code class="literal">GIN_FALSE</code> et <code class="literal">GIN_TRUE</code> ont la même
      signification que des valeurs booléennes standards alors que
      <code class="literal">GIN_MAYBE</code> signifie que la présence de cette clé est
      inconnue. Quand des valeurs <code class="literal">GIN_MAYBE</code> sont
      présentes, la fonction devrait seulement renvoyer
      <code class="literal">GIN_TRUE</code> si l'élément correspond à coup sûr que
      l'élément de l'index contient ou non les clés de la requête
      correspondante. De la même façon, la fonction doit renvoyer
      <code class="literal">GIN_FALSE</code> seulement si l'élément ne correspond pas,
      qu'il contienne ou non des clés <code class="literal">GIN_MAYBE</code>. Si le
      résultat dépend des entrées <code class="literal">GIN_MAYBE</code>, autrement dit
      si la correspondance ne peut pas être confirmée ou réfutée en se basant
      sur les clés connues de la requête, la fonction doit renvoyer
      <code class="literal">GIN_MAYBE</code>.
     </p><p>
      Quand il n'y a pas de valeurs <code class="literal">GIN_MAYBE</code> dans le
      vecteur <code class="literal">check</code>, la valeur de retour
      <code class="literal">GIN_MAYBE</code> est équivalent à configurer l'indicateur
      <code class="literal">recheck</code> dans la fonction booléenne
      <code class="function">consistent</code>.
     </p></dd></dl></div><p>
   De plus, GIN doit avoir un moyen de trier les valeurs des clés stockées
   dans l'index. La classe d'opérateurs peut définir l'ordre de tri en
   spécifiant une méthode de comparaison :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="function">int compare(Datum a, Datum b)</code></span></dt><dd><p>
       Compare deux clés (pas des éléments indexés) et renvoie un entier
       inférieur à zéro, égal à zéro ou supérieur à zéro, indiquant si la
       première clé est inférieure à, égale à ou supérieure à la seconde. Les
       clés nulles ne sont jamais fournies en argument à cette fonction.
      </p></dd></dl></div><p>

   Sinon, si la classe d'opérateurs ne fournit pas de méthode
   <code class="function">compare</code>, GIN cherchera la classe d'opérateurs B-Tree
   par défaut pour le type de donnée de la clé d'index, et utilisera sa
   fonction de comparaison. Il est recommandé de spécifier la fonction de
   comparaison dans une classe d'opérateurs GIN destinée à un seul type de
   donnée, car rechercher la classe d'opérateurs B-Tree coûte quelques cycles
   CPU. Cependant, les classes d'opérateurs GIN polymorphiques (telle que
   <code class="literal">array_ops</code>) ne peuvent typiquement pas spécifier une
   seule fonction de comparaison.
  </p><p>
   Une classe d'opérateurs pour <acronym class="acronym">GIN</acronym> peut fournir en option
   les méthodes suivantes :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="function">int comparePartial(Datum partial_key, Datum key, StrategyNumber n,
      Pointer extra_data)</code></span></dt><dd><p>
      Compare une clé d'une requête de correspondance partielle à une clé
      d'index. Renvoie un entier dont le signe indique le résultat :
      inférieur à zéro signifie que la clé d'index ne correspond pas à la
      requête mais que le parcours d'index va continuer ; zéro signifie
      que la clé d'index ne correspond pas à la requête ; supérieur à
      zéro indique que le parcours d'index doit s'arrêter car il n'existe pas
      d'autres correspondances. Le numéro de stratégie <code class="literal">n</code>
      de l'opérateur qui a engendré la requête de correspondance partielle
      est fourni au cas où sa sémantique serait nécessaire pour déterminer la
      fin du parcours. De plus, <code class="literal">extra_data</code> est l'élément
      correspondant du tableau renvoyé par <code class="function">extractQuery</code>
      (<code class="symbol">NULL</code> sinon). Les clés nulles ne sont jamais passées à
      cette fonction.
     </p></dd><dt><span class="term"><code class="function">void options(local_relopts *relopts)</code></span></dt><dd><p>
      Définit un ensemble de paramètres visibles aux utilisateurs qui contrôle
      le comportement d'une classe d'opérateurs.
     </p><p>
      La fonction <code class="function">options</code> se voit donner un pointeur vers
      une structure <code class="structname">local_relopts</code> qui doit être
      remplie avec un ensemble d'options spécifiques à la classe d'opérateurs.
      Les options peuvent être accédées à partir des autres fonctions de
      support en utilisant les macros <code class="literal">PG_HAS_OPCLASS_OPTIONS
      ()</code> et <code class="literal">PG_GET_OPCLASS_OPTIONS()</code>.
     </p><p>
      Étant donné que l'extraction des clés des valeurs indexées et la
      représentation de la clé dans <acronym class="acronym">GIN</acronym> sont flexibles,
      elles peuvent dépendre de paramètres spécifiés par l'utilisateur.
     </p></dd></dl></div><p>
   Pour supporter des requêtes à <span class="quote">« <span class="quote">correspondance partielle</span> »</span>, une
   classe d'opérateurs doit fournir la méthode
   <code class="function">comparePartial</code>, et sa méthode
   <code class="function">extractQuery</code> doit positionner le paramètre
   <code class="literal">pmatch</code> quand une requête à correspondance partielle est
   rencontrée. Voir <a class="xref" href="gin-implementation.html#GIN-PARTIAL-MATCH" title="70.4.2. Algorithme de mise en correspondance partielle">Section 70.4.2</a> pour les détails.
  </p><p>
   Le type de données réel des différentes valeurs <code class="literal">Datum</code>
   mentionnées ci-dessus varient en fonction de la classe d'opérateurs. Les
   valeurs d'élément passées à <code class="function">extractValue</code> sont
   toujours du type en entrée de la classe d'opérateurs, et toutes les valeurs
   de clé doivent être du type <code class="literal">STORAGE</code> de la classe. Le
   type de l'argument <code class="literal">query</code> passé aux fonctions
   <code class="function">extractQuery</code>, <code class="function">consistent</code> et
   <code class="function">triConsistent</code> est le type de l'argument côté droit de
   l'opérateur du membre de la classe identifié par le numéro de stratégie.
   Ce n'est pas nécessairement le même que l'élément indexé, tant que des
   valeurs de clés d'un type correct peuvent en être extraites. Néanmoins, il
   est recommandé que les déclarations SQL de ces trois fonctions de support
   utilisent le type de données indexé de la classe d'opérateurs pour
   l'argument <code class="literal">query</code>, même si le type réel pourrait être
   différent suivant l'opérateur.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="gin-builtin-opclasses.html" title="70.2. Classes d&#x27;opérateur natives"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 70.2. Classes d&#x27;opérateur natives</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="gin.html" title="Chapitre 70. Index GIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/gin-extensibility.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="gin-implementation.html" title="70.4. Implantation">70.4. Implantation <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/gin-extensibility.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/gin.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
