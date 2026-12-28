---
title: "71.3. Extensibilité"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="brin.html">Index BRIN</a></span> » <span class="breadcrumb-node">Extensibilité</span><div class="supported-versions">Supported Versions: <a href="../16/brin-extensibility.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="brin-builtin-opclasses.html" title="71.2. Classes d&#x27;opérateur intégrées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 71.2. Classes d&#x27;opérateur intégrées</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="brin.html" title="Chapitre 71. Index BRIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/brin-extensibility.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="hash-index.html" title="Chapitre 72. Index Hash">Chapitre 72. Index Hash <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 71\.3\. Extensibilité { id="BRIN-EXTENSIBILITY" }

<div class="pgContent"><p>
   L'interface <acronym class="acronym">BRIN</acronym> possède un niveau élevé d'abstraction,
   qui nécessite l'implémentation de la méthode d'accès rien que pour
   l'implémentation de la sémantique des types de données accédées. La couche
   <acronym class="acronym">BRIN</acronym> s'occupera par contre elle-même de la concurrence,
   l'accès et la recherche dans la structure de l'index.
  </p><p>
   Tout ce qu'il faut pour faire fonctionner la méthode d'accès
   <acronym class="acronym">BRIN</acronym> est d'implémenter quelques méthodes utilisateurs,
   déterminant pour l'index les genre de valeurs stockées dans le résumé et la
   manière dont elles interagissent avec les nœuds du parcours. En bref,
   <acronym class="acronym">BRIN</acronym> combine l'extensibilité avec la généralité, la
   réutilisation du code et une interface claire.
  </p><p>
   Il y a quatre méthodes qu'un opérateur de classe pour
   <acronym class="acronym">BRIN</acronym> doit fournir :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="function">BrinOpcInfo *opcInfo(Oid type_oid)</code></span></dt><dd><p>
       Retourne les informations internes au sujet du résumé de données de la
       colonne indexée. Cette valeur doit pointer vers une structure
       <code class="structname">BrinOpcInfo</code> (allouée avec la fonction palloc),
       qui a cette définition :
       </p><pre class="programlisting">
typedef struct BrinOpcInfo
{
    /* Nombre de colonnes stockées dans une colonne indexée de cette classe d'opérateurs */
    uint16      oi_nstored;

    /* Pointeur opaque pour l'utilisation privée de la classe d'opérateurs */
    void       *oi_opaque;

    /* Type des entrées cachées de la colonne stockées */
    TypeCacheEntry *oi_typcache[FLEXIBLE_ARRAY_MEMBER];
} BrinOpcInfo;
       </pre><p>
       <code class="structname">BrinOpcInfo</code>.<code class="structfield">oi_opaque</code>
       peut être utilisé par les routines d'opérateur de classe pour
       transmettre des informations entre les procédures de support pendant le
       parcours de l'index.
      </p></dd><dt><span class="term"><code class="function">bool consistent(BrinDesc *bdesc, BrinValues *column,
        ScanKey *keys, int nkeys)</code></span></dt><dd><p>
       Retourne si toutes les entrées ScanKey sont cohérentes avec les valeurs
       indexées données pour cet intervalle. Le nombre d'attributs à utiliser
       est passé en tant que partie de la clé de parcours. De multiples clés
       de parcours pour un même attribut peuvent être passées en une
       fois ; le nombre d'entrées est déterminé par le paramètre
       <code class="literal">nkeys</code>.
      </p></dd><dt><span class="term"><code class="function">bool consistent(BrinDesc *bdesc, BrinValues *column,
       ScanKey key)</code></span></dt><dd><p>
       Retourne la clé de parcours si elle est cohérente avec les valeurs
       indexées données pour cet intervalle. Le nombre attribué à utiliser
       est passé en tant que partie de la clé de parcours. Cette version est
       une variante pour compatibilité descendante plus ancienne de la
       fonction de cohérence.
      </p></dd><dt><span class="term"><code class="function">bool addValue(BrinDesc *bdesc, BrinValues *column,
       Datum newval, bool isnull)</code></span></dt><dd><p>
       Renvoie à une ligne indexée et une valeur indexée, modifie les
       attributs indiqués de cette ligne, de manière à ce que le cumul
       représente la nouvelle valeur. Si une modification a été apportée à la
       ligne, la valeur <code class="literal">true</code> est retournée.
      </p></dd><dt><span class="term"><code class="function">bool unionTuples(BrinDesc *bdesc, BrinValues *a,
       BrinValues *b)</code></span></dt><dd><p>
       Consolidation de deux lignes d'index. Ceci en prenant deux lignes
       d'index et en modifiant l'attribut indiqué de la première des deux, de
       manière à ce qu'elle représente les deux lignes. La seconde ligne n'est
       pas modifiée.
      </p></dd></dl></div><p>

   Une classe d'opérateurs pour <acronym class="acronym">BRIN</acronym> peut indiquer en option
   la méthode suivante :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="function">void options(local_relopts *relopts)</code></span></dt><dd><p>
       Définit un ensemble de paramètres visibles aux utilisateurs qui
       contrôlent le comportement d'une classe d'opérateurs.
      </p><p>
       La fonction <code class="function">options</code> se voit donnée un pointeur
       vers une structure <code class="structname">local_relopts</code> qui doit
       être remplie avec un ensemble d'options spécifiques à la classe
       d'opérateur. Les options peuvent être accédées à partir des autres
       fonctions de support en utilisant les macros
       <code class="literal">PG_HAS_OPCLASS_OPTIONS()</code> et
       <code class="literal">PG_GET_OPCLASS_OPTIONS()</code>.
      </p><p>
       Étant donné que l'extraction des clés des valeurs indexées et la
       représentation de la clé dans <acronym class="acronym">BRIN</acronym> sont flexibles,
       elles peuvent dépendre de paramètres spécifiés par l'utilisateur.
      </p></dd></dl></div><p>

   La distribution du noyau inclut du support pour les quatre types de classe
   d'opérateur : minmax, minmax-multi, inclusion et bloom. Les définitions de classes
   d'opérateur qui les utilisent sont envoyées en types de données basiques
   appropriées. Des classes d'opérateurs appropriées peuvent être définies par
   l'utilisateur pour d'autres types de données utilisant des définitions
   équivalentes, et ceci sans avoir besoin d'écrire du code source. La
   déclaration des entrées appropriées dans le catalogue est suffisante. Notez
   que les hypothèses sur les sémantiques de stratégie d'opérateurs sont
   embarquées dans les fonctions de support du code source.
  </p><p>
   Les classes d'opérateurs qui implémentent des sémantiques complètement
   différentes sont utilisables. Les implémentations fournies par les quatre
   principales fonctions de support présentées ci-dessous sont écrites. Notez
   que la compatibilité ascendante entre les versions majeures n'est pas
   garantie : par exemple, les fonctions de support additionnelles peuvent
   être requises dans des versions ultérieures.
  </p><p>
   Pour écrire une classe d'opérateurs pour un type de données qui implémente
   un résultat complètement ordonné, il est possible d'utiliser les fonctions
   de support "minmax" avec les opérateurs correspondant tel que décrit dans
   <a class="xref" href="brin-extensibility.html#BRIN-EXTENSIBILITY-MINMAX-TABLE" title="Tableau 71.2. Fonctions et numéros de support pour les classes d'opérateurs Minmax">Tableau 71.2</a>. Tous les membres de
   classe d'opérateurs (fonctions et opérateurs) sont obligatoires.
  </p><div class="table" id="BRIN-EXTENSIBILITY-MINMAX-TABLE"><p class="title"><strong>Tableau 71.2. Fonctions et numéros de support pour les classes d'opérateurs Minmax</strong></p><div class="table-contents"><table class="table" summary="Fonctions et numéros de support pour les classes d'opérateurs Minmax" border="1"><colgroup><col /><col /></colgroup><thead><tr><th>Membre de classe d'opérateurs</th><th>Objet</th></tr></thead><tbody><tr><td>Fonction de support 1</td><td>Fonction interne <code class="function">brin_minmax_opcinfo()</code></td></tr><tr><td>Fonction de support 2</td><td>Fonction interne <code class="function">brin_minmax_add_value()</code></td></tr><tr><td>Fonction de support 3</td><td>Fonction interne <code class="function">brin_minmax_consistent()</code></td></tr><tr><td>Fonction de support 4</td><td>Fonction interne <code class="function">brin_minmax_union()</code></td></tr><tr><td>Stratégie d'opérateur 1</td><td>Opérateur strictement inférieur</td></tr><tr><td>Stratégie d'opérateur 2</td><td>Opérateur inférieur</td></tr><tr><td>Stratégie d'opérateur 3</td><td>Opérateur d'égalité</td></tr><tr><td>Stratégie d'opérateur 4</td><td>Opérateur supérieur</td></tr><tr><td>Stratégie d'opérateur 5</td><td>Opérateur strictement supérieur</td></tr></tbody></table></div></div><br class="table-break" /><p>
   Pour écrire un opérateur de classe pour un type de données complexe, qui
   aurait des valeurs incluses dans un autre type, il est possible d'utiliser
   la fonction de support d'inclusion avec l'opérateur correspondant, tel que
   décrit dans <a class="xref" href="brin-extensibility.html#BRIN-EXTENSIBILITY-INCLUSION-TABLE" title="Tableau 71.3. Fonctions et numéros de support pour les classes d'opérateurs d'inclusion">Tableau 71.3</a>. Cela
   nécessite uniquement une simple fonction d'addition, qui peut être écrite
   dans n'importe quel langage. Des fonctions supplémentaires peuvent être
   définies pour obtenir des fonctionnalités additionnelles. Tous les
   opérateurs sont optionnels. Certains opérateurs requièrent d'autres
   opérateurs, affichés en tant que dépendances de la table.
  </p><div class="table" id="BRIN-EXTENSIBILITY-INCLUSION-TABLE"><p class="title"><strong>Tableau 71.3. Fonctions et numéros de support pour les classes d'opérateurs
    d'inclusion</strong></p><div class="table-contents"><table class="table" summary="Fonctions et numéros de support pour les classes d'opérateurs&#10;    d'inclusion" border="1"><colgroup><col /><col /><col /></colgroup><thead><tr><th>Membre de classe d'opérateurs</th><th>Objet</th><th>Dépendance</th></tr></thead><tbody><tr><td>Fonction de support 1</td><td>Fonction interne <code class="function">brin_inclusion_opcinfo()</code></td><td> </td></tr><tr><td>Fonction de support 2</td><td>Fonction interne <code class="function">brin_inclusion_add_value()</code></td><td> </td></tr><tr><td>Fonction de support 3</td><td>Fonction interne <code class="function">brin_inclusion_consistent()</code></td><td> </td></tr><tr><td>Fonction de support 4</td><td>Fonction interne <code class="function">brin_inclusion_union()</code></td><td> </td></tr><tr><td>Fonction de support 11</td><td>Fonction de fusion de deux élements</td><td> </td></tr><tr><td>Fonction de support 12</td><td>Fonction optionnelle de vérification si les deux éléments peuvent être fusionnés
      </td><td> </td></tr><tr><td>Fonction de support 13</td><td>Fonction optionnelle de vérification si un élément est contenu dans un autre</td><td> </td></tr><tr><td>Fonction de support 14</td><td>Fonction optionnelle de vérification si un élement est vide</td><td> </td></tr><tr><td>Stratégie d'opérateur 1</td><td>Opérateur A-gauche-de </td><td>Stratégie d'opérateur 4</td></tr><tr><td>Stratégie d'opérateur 2</td><td>Opérateur Ne-s-etend-pas-à-la-droite-de</td><td>Stratégie d'opérateur 5</td></tr><tr><td>Stratégie d'opérateur 3</td><td>Opérateur chevauchement</td><td> </td></tr><tr><td>Stratégie d'opérateur 4</td><td>Opérateur Ne-s-etend-pas-à-la-gauche-de</td><td>Stratégie d'opérateur 1</td></tr><tr><td>Stratégie d'opérateur 5</td><td>Opérateur A-droite-de</td><td>Stratégie d'opérateur 2</td></tr><tr><td>Stratégie d'opérateur 6, 18</td><td>Opérateur Equivalent-ou-identique-à</td><td>Stratégie d'opérateur 7</td></tr><tr><td>Stratégie d'opérateur 7, 16, 24, 25</td><td>Opérateur Contient-ou-identique-à</td><td> </td></tr><tr><td>Stratégie d'opérateur 8, 26, 27</td><td>Opérateur Contient-ou-identique-à</td><td>Stratégie d'opérateur 3</td></tr><tr><td>Stratégie d'opérateur 9</td><td>Opérateur Ne-s-étend-pas-plus-loin</td><td>Stratégie d'opérateur 11</td></tr><tr><td>Stratégie d'opérateur 10</td><td>Opérateur Est-le-suivant</td><td>Stratégie d'opérateur 12</td></tr><tr><td>Stratégie d'opérateur 11</td><td>Opérateur Est-le-précédent</td><td>Stratégie d'opérateur 9</td></tr><tr><td>Stratégie d'opérateur 12</td><td>Opérateur Ne-s-étend-pas-plus-loin</td><td>Stratégie d'opérateur 10</td></tr><tr><td>Stratégie d'opérateur 20</td><td>Opérateur Strictement-inférieur-à</td><td>Stratégie d'opérateur 5</td></tr><tr><td>Stratégie d'opérateur 21</td><td>Opérateur Inférieur-à</td><td>Stratégie d'opérateur 5</td></tr><tr><td>Stratégie d'opérateur 22</td><td>Opérateur Strictement-supérieur-à</td><td>Stratégie d'opérateur 1</td></tr><tr><td>Stratégie d'opérateur 23</td><td>Opérateur supérieur-à</td><td>Stratégie d'opérateur 1</td></tr></tbody></table></div></div><br class="table-break" /><p>
   Les numéros 1 à 10 des fonctions support sont reservés pour les fonctions
   internes BRIN, de ce fait le niveau des fonctions SQL commence à 11. La
   fonction de support 11 est la principale fonction utilisée pour construire
   l'index. Elle doit accepter deux arguments, avec le même type de données que
   la la classe d'opérateurs, et renvoyer l'union des deux. La classe
   d'opérateur inclusion peut stocker des valeurs unies de types différents si
   elles sont définies avec le paramètre <code class="literal">STORAGE</code> La valeur
   renvoyée par la fonction union doit correspondre au type de données
   <code class="literal">STORAGE</code>
  </p><p>
   Les numéros 12 et 14 des fonctions de support sont fournies pour supporter
   les irrégularités des types de données internes. La fonction 12 est
   utilisée pour supporter les adresses réseaux de différentes familles qui ne
   sont pas fusionnables. La fonction 14 est utilisée pour supporter les
   intervalles vides. La fonction 13 est une fonction optionnelle mais
   recommandée. Elle permet à une nouvelle valeur d'être vérifiée avant d'être
   passée à la fonction d'union. Puisque BRIN peut raccourcir certaines
   opérations lorsque l'union n'est pas modifiée, utiliser cette fonction peut
   améliorer les performances de l'index.
  </p><p>
   Pour écrire une classe d'opérateurs pour un type de données qui implémente
   seulement l'opérateur égalité et supporte le hachage, il est possible
   d'utiliser les procédures d'appui bloom aux côtés des opérateurs
   correspondants, comme montré dans <a class="xref" href="brin-extensibility.html#BRIN-EXTENSIBILITY-BLOOM-TABLE" title="Tableau 71.4. Procédures et numéros de support pour les classes d'opérateurs Bloom">Tableau 71.4</a>. Tout membre de classe
   d'opérateur (procédures et opérateurs) sont obligatoires.
  </p><div class="table" id="BRIN-EXTENSIBILITY-BLOOM-TABLE"><p class="title"><strong>Tableau 71.4. Procédures et numéros de support pour les classes d'opérateurs Bloom</strong></p><div class="table-contents"><table class="table" summary="Procédures et numéros de support pour les classes d'opérateurs Bloom" border="1"><colgroup><col /><col /></colgroup><thead><tr><th>Membre de la classe d'opérateurs</th><th>Objet</th></tr></thead><tbody><tr><td>Procédure support 1</td><td>Fonction interne <code class="function">brin_bloom_opcinfo()</code></td></tr><tr><td>Procédure support 2</td><td>Fonction interne <code class="function">brin_bloom_add_value()</code></td></tr><tr><td>Procédure support 3</td><td>Fonction interne <code class="function">brin_bloom_consistent()</code></td></tr><tr><td>Procédure support 4</td><td>Fonction interne <code class="function">brin_bloom_union()</code></td></tr><tr><td>Fonction de support 5</td><td>fonction interne <code class="function">brin_bloom_options()</code></td></tr><tr><td>Procédure support 11</td><td>Fonction pour calculer le hachage d'un élément</td></tr><tr><td>Stratégie d'opérateur 1</td><td>Opérateur égal-à</td></tr></tbody></table></div></div><br class="table-break" /><p>
   Les procédures support numéros 1-10 sont réservées pour les fonctions
   internes BRIN, ainsi les fonctions au niveau SQL débutent avec le numéro
   11. La fonction support numéro 11 est la principale fonction requise pour
   construire un index. Elle doit accepter un argument avec le même type de
   données que la classe d'opérateurs et retourner un hachage de la valeur.
  </p><p>
   La classe d'opérateurs minmax-multi est aussi prévue pour les types de
   données implémentant un ensemble totalement ordonné, et peut être vue
   comme une simple extension de la classe d'opérateurs minmax. Tandis que la
   classe d'opérateurs minmax résume les valeurs pour chaque intervalle de
   bloc dans un intervalle unique et contigu, minmax-multi permet de résumer
   dans de multiples intervalles plus petits pour améliorer la gestion des
   valeurs aberrantes. Il est possible d'utiliser les procédures support
   minmax-multi aux côtés des opérateurs correspondant, comme indiqué dans
   <a class="xref" href="brin-extensibility.html#BRIN-EXTENSIBILITY-MINMAX-MULTI-TABLE" title="Tableau 71.5. Procédure et numéros de support pour les classes d'opérateurs minmax-multi">Tableau 71.5</a>. Tous les membres
   de classe d'opérateurs (procédures et opérateurs) sont obligatoires.
  </p><div class="table" id="BRIN-EXTENSIBILITY-MINMAX-MULTI-TABLE"><p class="title"><strong>Tableau 71.5. Procédure et numéros de support pour les classes d'opérateurs minmax-multi</strong></p><div class="table-contents"><table class="table" summary="Procédure et numéros de support pour les classes d'opérateurs minmax-multi" border="1"><colgroup><col /><col /></colgroup><thead><tr><th>Membre de classe d'opérateurs</th><th>Objet</th></tr></thead><tbody><tr><td>Procédure support 1</td><td>Fonction interne <code class="function">brin_minmax_multi_opcinfo()</code></td></tr><tr><td>Procédure support 2</td><td>Fonction interne <code class="function">brin_minmax_multi_add_value()</code></td></tr><tr><td>Procédure support 3</td><td>Fonction interne <code class="function">brin_minmax_multi_consistent()</code></td></tr><tr><td>Procédure support 4</td><td>Fonction interne <code class="function">brin_minmax_multi_union()</code></td></tr><tr><td>Fonction de support 5</td><td>Fonction interne <code class="function">brin_minmax_multi_options()</code></td></tr><tr><td>Procédure support 11</td><td>Fonction de calcul de distance entre deux valeurs (longueur d'un intervalle)</td></tr><tr><td>Stratégie d'opérateur 1</td><td>Opérateur inférieur-à</td></tr><tr><td>Stratégie d'opérateur 2</td><td>Opérateur inférieur-ou-égal-à</td></tr><tr><td>Stratégie d'opérateur 3</td><td>Opérateur égal-à</td></tr><tr><td>Stratégie d'opérateur 4</td><td>Opérateur supérieur-ou-égal-à</td></tr><tr><td>Stratégie d'opérateur 5</td><td>Opérateur supérieur-à</td></tr></tbody></table></div></div><br class="table-break" /><p>
   Les classes d'opérateurs minmax et inclusion supportent les opérateurs
   utilisables sur des types de données croisés, même si cela complexifie la
   gestion des dépendances. La classe d'opérateurs minmax a besoin d'un
   ensemble complet d'opérateurs pour être définie avec deux arguments qui
   auraient le même type de données. Cela permet aux types de données
   additionnels d'être supportés en définissant un ensemble d'opérateurs
   supplémentaires. Les opérateurs de la classe d'opérateurs inclusion sont
   dépendants d'autres stratégies d'opérateur tel que décrit dans le <a class="xref" href="brin-extensibility.html#BRIN-EXTENSIBILITY-INCLUSION-TABLE" title="Tableau 71.3. Fonctions et numéros de support pour les classes d'opérateurs d'inclusion">Tableau 71.3</a>, ou des même stratégie
   d'opérateur qu'eux-mêmes. Cela nécessite que l'opérateur dépendant soit
   défini avec le type de données <code class="literal">STORAGE</code> pour l'argument
   du côté gauche, et que l'autre type de données supporté se trouve du côté
   droit de l'opérateur de support. Vous pouvez consulter
   <code class="literal">float4_minmax_ops</code> comme exemple pour minmax et
   <code class="literal">box_inclusion_ops</code> comme exemple pour inclusion.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="brin-builtin-opclasses.html" title="71.2. Classes d&#x27;opérateur intégrées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 71.2. Classes d&#x27;opérateur intégrées</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="brin.html" title="Chapitre 71. Index BRIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/brin-extensibility.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="hash-index.html" title="Chapitre 72. Index Hash">Chapitre 72. Index Hash <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/brin-extensibility.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/brin.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
