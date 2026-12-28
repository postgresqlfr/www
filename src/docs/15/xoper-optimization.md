---
title: "38.15. Informations sur l'optimisation d'un opérateur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Informations sur l'optimisation d'un opérateur</span><div class="supported-versions">Supported Versions: <a href="../18/xoper-optimization.html">18</a> / <a href="../17/xoper-optimization.html">17</a> / <a href="../16/xoper-optimization.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="xoper.html" title="38.14. Opérateurs définis par l&#x27;utilisateur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 38.14. Opérateurs définis par l&#x27;utilisateur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="extend.html" title="Chapitre 38. Étendre SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/xoper-optimization.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xindex.html" title="38.16. Interfacer des extensions d&#x27;index">38.16. Interfacer des extensions d&#x27;index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 38\.15\. Informations sur l'optimisation d'un opérateur { id="XOPER-OPTIMIZATION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="xoper-optimization.html#id-1.8.3.18.6">38.15.1. <code class="literal">COMMUTATOR</code></a></span></dt><dt><span class="sect2"><a href="xoper-optimization.html#id-1.8.3.18.7">38.15.2. <code class="literal">NEGATOR</code></a></span></dt><dt><span class="sect2"><a href="xoper-optimization.html#id-1.8.3.18.8">38.15.3. <code class="literal">RESTRICT</code></a></span></dt><dt><span class="sect2"><a href="xoper-optimization.html#id-1.8.3.18.9">38.15.4. <code class="literal">JOIN</code></a></span></dt><dt><span class="sect2"><a href="xoper-optimization.html#id-1.8.3.18.10">38.15.5. <code class="literal">HASHES</code></a></span></dt><dt><span class="sect2"><a href="xoper-optimization.html#id-1.8.3.18.11">38.15.6. <code class="literal">MERGES</code></a></span></dt></dl></div><a id="id-1.8.3.18.2" class="indexterm"></a><p>
  Une définition d'opérateur <span class="productname">PostgreSQL</span> peut
  inclure plusieurs clauses optionnelles qui donnent au système des
  informations utiles sur le comportement de l'opérateur. Ces clauses
  devraient être fournies chaque fois que c'est utile car elles peuvent
  considérablement accélérer l'exécution des requêtes utilisant cet opérateur.
  Mais si vous le faites, vous devez être sûr de leur justesse ! L'usage
  incorrect d'une clause d'optimisation peut être la cause de requêtes
  lentes, des sorties subtilement fausses ou d'autres effets
  pervers. Vous pouvez toujours abandonner une clause d'optimisation si vous
  n'êtes pas sûr d'elle ; la seule conséquence est un possible
  ralentissement des requêtes.
 </p><p>
  Des clauses additionnelles d'optimisation pourront être ajoutées dans les
  futures versions de <span class="productname">postgresql</span>. celles décrites
  ici sont toutes celles que cette version comprend.
 </p><p>
  Il est aussi possible d'attacher une fonction de support pour l'optimiseur
  à la fonction sous-jacente d'un opérateur, fournissant une autre façon de
  dire au système la façon dont se comporte l'opérateur.
  Voir <a class="xref" href="xfunc-optimization.html" title="38.11. Informations d'optimisation de fonction">Section 38.11</a> pour plus d'informations.
 </p></div>

### 38\.15\.1\. <code class="literal">COMMUTATOR</code> { id="id-1.8.3.18.6" }

<div class="pgContent"><p>
   Si elle est fournie, la clause <code class="literal">commutator</code> désigne un opérateur
   qui est le commutateur de l'opérateur en cours de définition. Nous disons
   qu'un opérateur A est le commutateur de l'opérateur B si (x A y) est égal à
   (y B x) pour toute valeur possible de x, y. Notez que B est aussi le
   commutateur de A. Par exemple, les opérateurs <code class="literal">&lt;</code> et
   <code class="literal">&gt;</code> pour un type particulier de données sont habituellement des
   commutateurs l'un pour l'autre, et l'opérateur <code class="literal">+</code> est
   habituellement commutatif avec lui-même. Mais l'opérateur <code class="literal">-</code>
   n'est habituellement commutatif avec rien.
  </p><p>
   Le type de l'opérande gauche d'un opérateur commuté est le même que
   l'opérande droit de son commutateur, et vice versa. Aussi
   <span class="productname">postgresql</span> n'a besoin que du nom de l'opérateur
   commutateur pour consulter le commutateur, et c'est tout ce qui doit être
   fourni à la clause <code class="literal">commutator</code> .
  </p><p>
   Vous avez juste à définir un opérateur auto-commutateur. Mais les choses
   sont un peu plus compliquées quand vous définissez une paire de
   commutateurs : comment peut-on définir la référence du premier au
   second alors que ce dernier n'est pas encore défini ? Il y a deux
   solutions à ce problème :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Une façon d'opérer est d'omettre la clause <code class="literal">commutator</code> dans
      le premier opérateur que vous définissez et ensuite d'en insérer une
      dans la définition du second opérateur. Puisque
      <span class="productname">postgresql</span> sait que les opérateurs
      commutatifs vont par paire, quand il voit la seconde définition, il
      retourne instantanément remplir la clause <code class="literal">commutator</code>
      manquante dans la première définition.
     </p></li><li class="listitem"><p>
      L'autre façon, plus directe, est de simplement inclure les clauses
      <code class="literal">commutator</code> dans les deux définitions. quand
      <span class="productname">postgresql</span> traite la première définition et
      réalise que la clause <code class="literal">commutator</code> se réfère à un opérateur
      inexistant, le système va créer une entrée provisoire pour cet opérateur
      dans le catalogue système. Cette entrée sera pourvue seulement de
      données valides pour le nom de l'opérateur, les types d'opérande droit
      et gauche et le type du résultat, puisque c'est tout ce que
      <span class="productname">postgresql</span> peut déduire à ce point. la
      première entrée du catalogue pour l'opérateur sera liée à cette entrée
      provisoire. Plus tard, quand vous définirez le second opérateur, le
      système mettra à jour l'entrée provisoire avec les informations
      additionnelles fournies par la seconde définition. Si vous essayez
      d'utiliser l'opérateur provisoire avant qu'il ne soit complété, vous
      aurez juste un message d'erreur.
     </p></li></ul></div><p>
  </p></div>

### 38\.15\.2\. <code class="literal">NEGATOR</code> { id="id-1.8.3.18.7" }

<div class="pgContent"><p>
   La clause <code class="literal">negator</code> dénomme un opérateur qui est l'opérateur de
   négation de l'opérateur en cours de définition. Nous disons qu'un opérateur
   A est l'opérateur de négation de l'opérateur B si tous les deux renvoient
   des résultats booléens et si (x A y) est égal à NOT (x B y) pour toutes les
   entrées possible x, y. Notez que B est aussi l'opérateur de négation de A.
   Par exemple, <code class="literal">&lt;</code> et <code class="literal">&gt;=</code> forment une paire
   d'opérateurs de négation pour la plupart des types de données. Un opérateur
   ne peut jamais être validé comme son propre opérateur de négation .
  </p><p>
   Au contraire des commutateurs, une paire d'opérateurs unaires peut être
   validée comme une paire d'opérateurs de négation réciproques ; ce qui
   signifie que (A x) est égal à NOT (B x) pour tout x.
  </p><p>
   L'opérateur de négation d'un opérateur doit avoir les mêmes types
   d'opérandes gauche et/ou droit que l'opérateur à définir comme
   avec <code class="literal">commutator</code>. seul le nom de l'opérateur doit être donné
   dans la clause <code class="literal">negator</code>.
  </p><p>
   Définir un opérateur de négation est très utile pour l'optimiseur de
   requêtes car il permet de simplifier des expressions telles que <code class="literal">not
    (x = y)</code> en <code class="literal">x &lt;&gt; y</code>. ceci arrive souvent parce que les
   opérations <code class="literal">not</code> peuvent être insérées à la suite d'autres
   réarrangements.
  </p><p>
   Des paires d'opérateurs de négation peuvent être définies en utilisant la
   même méthode que pour les commutateurs.
  </p></div>

### 38\.15\.3\. <code class="literal">RESTRICT</code> { id="id-1.8.3.18.8" }

<div class="pgContent"><p>
   La clause <code class="literal">restrict</code>, si elle est invoquée, nomme une fonction
   d'estimation de sélectivité de restriction pour cet opérateur (notez que
   c'est un nom de fonction, et non pas un nom d'opérateur). Les clauses
   <code class="literal">restrict</code> n'ont de sens que pour les opérateurs binaires qui
   renvoient un type <code class="type">boolean</code>. un estimateur de sélectivité de
   restriction repose sur l'idée de prévoir quelle fraction des lignes dans une
   table satisfera une condition de clause <code class="literal">where</code> de la forme :
   </p><pre class="programlisting">colonne OP constante
   </pre><p>
   pour l'opérateur courant et une valeur constante particulière. Ceci aide
   l'optimiseur en lui donnant une idée du nombre de lignes qui sera éliminé
   par les clauses <code class="literal">where</code> qui ont cette forme (vous pouvez vous
   demander, qu'arrivera-t-il si la constante est à gauche ? hé bien,
   c'est une des choses à laquelle sert le <code class="literal">commutator</code>...).
  </p><p>
   L'écriture de nouvelles fonctions d'estimation de restriction de sélectivité
   est éloignée des objectifs de ce chapitre mais, heureusement, vous pouvez
   habituellement utiliser un des estimateurs standards du système pour
   beaucoup de vos propres opérateurs. Voici les estimateurs standards de
   restriction :
   </p><table border="0" summary="Simple list" class="simplelist"><tr><td><code class="function">eqsel</code> pour <code class="literal">=</code></td></tr><tr><td><code class="function">neqsel</code> pour <code class="literal">&lt;&gt;</code></td></tr><tr><td><code class="function">scalarltsel</code> pour <code class="literal">&lt;</code></td></tr><tr><td><code class="function">scalarlesel</code> pour <code class="literal">&lt;=</code></td></tr><tr><td><code class="function">scalargtsel</code> pour <code class="literal">&gt;</code></td></tr><tr><td><code class="function">scalargesel</code> pour <code class="literal">&gt;=</code></td></tr></table><p>
  </p><p>
   Vous pouvez fréquemment vous en sortir à bon compte en utilisant soit
   <code class="function">eqsel</code> ou <code class="function">neqsel</code> pour des
   opérateurs qui ont une très grande ou une très faible sélectivité, même
   s'ils ne sont pas réellement égalité ou inégalité. Par exemple, les
   opérateurs géométriques d'égalité approchée utilisent
   <code class="function">eqsel</code> en supposant habituellement qu'ils ne
   correspondent qu'à une petite fraction des entrées dans une table.
  </p><p>
   Vous pouvez utiliser <code class="function">scalarltsel</code>, <code class="function">scalarlesel</code>,
   <code class="function">scalargtsel</code> et <code class="function">scalargesel</code>
   pour des comparaisons de types de données qui possèdent un moyen de
   conversion en scalaires numériques pour les comparaisons de rang. Si
   possible, ajoutez le type de données à ceux acceptés par la fonction
   <code class="function">convert_to_scalar()</code> dans
   <code class="filename">src/backend/utils/adt/selfuncs.c</code> (finalement, cette
   fonction devrait être remplacée par des fonctions pour chaque type de
   données identifié grâce à une colonne du catalogue système
   <code class="classname">pg_type</code> ; mais cela n'a pas encore été fait). si vous
   ne faites pas ceci, les choses fonctionneront mais les estimations de
   l'optimiseur ne seront pas aussi bonnes qu'elles pourraient l'être.
  </p><p>
   Une autre fonction native d'estimation de sélectivité est
   <code class="function">matchingsel</code>, qui fonctionnera pour pratiquement tous
   les opérateurs binaires, si les statistiques MCV ou histogramme sont
   calculées pour ce type de données en entrée. Son estimation par défaut est
   configurée à deux fois l'estimation par défaut utilisé dans
   <code class="function">eqsel</code>, le rendant convenable pour les opérateurs de
   comparaison qui sont un peu moins strictque l'égalité. (Vous pouvez appeler
   la fonction sous-jacente
   <code class="function">generic_restriction_selectivity</code> en fournissant une
   estimation par défaut différente.)
  </p><p>
   D'autres fonctions d'estimation de sélectivité conçues pour les opérateurs
   géométriques sont placées dans
   <code class="filename">src/backend/utils/adt/geo_selfuncs.c</code> :
   <code class="function">areasel</code>, <code class="function">positionsel</code> et
   <code class="function">contsel</code>. lors de cette rédaction, ce sont seulement
   des fragments mais vous pouvez vouloir les utiliser (ou mieux les
   améliorer).
  </p></div>

### 38\.15\.4\. <code class="literal">JOIN</code> { id="id-1.8.3.18.9" }

<div class="pgContent"><p>
   La clause <code class="literal">join</code>, si elle est invoquée, nomme une fonction
   d'estimation de sélectivité de jointure pour l'opérateur (notez que c'est
   un nom de fonction, et non pas un nom d'opérateur). Les clauses
   <code class="literal">join</code> n'ont de sens que pour les opérateurs binaires qui
   renvoient un type <code class="type">boolean</code>. un estimateur de sélectivité de
   jointure repose sur l'idée de prévoir quelle fraction des lignes dans une
   paire de tables satisfera une condition de clause
   <code class="literal">where</code> de la forme :
   </p><pre class="programlisting">table1.colonne1 OP table2.colonne2
   </pre><p>
   pour l'opérateur courant. Comme pour la clause <code class="literal">restrict</code>,
   ceci aide considérablement l'optimiseur en lui indiquant parmi plusieurs
   séquences de jointure possibles laquelle prendra vraisemblablement le moins
   de travail.
  </p><p>
   Comme précédemment, ce chapitre n'essaiera pas d'expliquer comment écrire
   une fonction d'estimation de sélectivité de jointure mais suggérera
   simplement d'utiliser un des estimateurs standard s'il est
   applicable :
   </p><table border="0" summary="Simple list" class="simplelist"><tr><td><code class="function">eqjoinsel</code> pour <code class="literal">=</code></td></tr><tr><td><code class="function">neqjoinsel</code> pour <code class="literal">&lt;&gt;</code></td></tr><tr><td><code class="function">scalarltjoinsel</code> pour <code class="literal">&lt;</code></td></tr><tr><td><code class="function">scalarlejoinsel</code> pour <code class="literal">&lt;=</code></td></tr><tr><td><code class="function">scalargtjoinsel</code> pour <code class="literal">&gt;</code></td></tr><tr><td><code class="function">scalargejoinsel</code> pour <code class="literal">&gt;=</code></td></tr><tr><td><code class="function">matchingjoinsel</code> for generic matching operators</td></tr><tr><td><code class="function">areajoinsel</code> pour des comparaisons basées sur une aire 2D</td></tr><tr><td><code class="function">positionjoinsel</code> pour des comparaisons basées sur des positions 2D</td></tr><tr><td><code class="function">contjoinsel</code> pour des comparaisons basées sur un appartenance 2D</td></tr></table><p>
  </p></div>

### 38\.15\.5\. <code class="literal">HASHES</code> { id="id-1.8.3.18.10" }

<div class="pgContent"><p>
   La clause <code class="literal">hashes</code> indique au système qu'il est permis
   d'utiliser la méthode de jointure-découpage pour une jointure basée sur cet
   opérateur. <code class="literal">hashes</code> n'a de sens que pour un opérateur binaire qui
   renvoie un <code class="literal">boolean</code> et en pratique l'opérateur égalité doit
   représenter l'égalité pour certains types de données ou paire de type de données.
  </p><p>
   La jointure-découpage repose sur l'hypothèse que l'opérateur de jointure
   peut seulement renvoyer la valeur vrai pour des paires de valeurs droite et
   gauche qui correspondent au même code de découpage. Si deux valeurs sont
   placées dans deux différents paquets (<span class="quote">« <span class="quote">buckets</span> »</span>), la jointure
   ne pourra jamais les comparer avec la supposition implicite que le
   résultat de l'opérateur de jointure doit être faux. Ainsi, il n'y a aucun
   sens à spécifier <code class="literal">hashes</code> pour des opérateurs qui ne
   représentent pas une certaine forme d'égalité. Dans la plupart des cas, il
   est seulement pratique de supporter le hachage pour les opérateurs qui
   prennent le même type de données sur chaque côté. Néanmoins, quelque
   fois, il est possible de concevoir des fonctions de hachage compatibles
   pour deux type de données, voire plus ; c'est-à-dire pour les
   fonctions qui généreront les mêmes codes de hachage pour des valeurs
   égales même si elles ont des représentations différentes. Par exemple,
   il est assez simple d'arranger cette propriété lors du hachage d'entiers
   de largeurs différentes.
  </p><p>
   Pour être marqué <code class="literal">hashes</code>, l'opérateur de jointure doit
   apparaître dans une famille d'opérateurs d'index de découpage. Ceci n'est
   pas rendu obligatoire quand vous créez l'opérateur, puisque évidemment la
   classe référençant l'opérateur peut ne pas encore exister. Mais les
   tentatives d'utilisation de l'opérateur dans les jointure-découpage
   échoueront à l'exécution si une telle famille d'opérateur n'existe pas. Le
   système a besoin de la famille d'opérateur pour définir la fonction de
   découpage spécifique au type de données d'entrée de l'opérateur. Bien sûr,
   vous devez également créer des fonctions de découpage appropriées avant de
   pouvoir créer la famille d'opérateur.
  </p><p>
   On doit apporter une grande attention à la préparation des fonctions de
   découpage parce qu'il y a des processus dépendants de la machine qui
   peuvent ne pas faire les choses correctement. Par exemple, si votre type de
   données est une structure dans laquelle peuvent se trouver des bits de
   remplissage sans intérêt, vous ne pouvez pas simplement passer la structure
   complète à la fonction <code class="function">hash_any</code> (à moins d'écrire vos autres
   opérateurs et fonctions de façon à s'assurer que les bits inutilisés sont
   toujours zéro, ce qui est la stratégie recommandée). Un autre exemple est
   fourni sur les machines qui respectent le standard de virgule-flottante
   <acronym class="acronym">ieee</acronym>, le zéro négatif et le zéro positif sont des valeurs
   différentes (les motifs de bit sont différents) mais ils sont définis pour
   être égaux. Si une valeur flottante peut contenir un zéro négatif, alors
   une étape supplémentaire est nécessaire pour s'assurer qu'elle génère la
   même valeur de découpage qu'un zéro positif.
  </p><p>
   Un opérateur joignable par hachage doit avoir un commutateur (lui-même
   si les types de données des deux opérandes sont identiques, ou un
   opérateur d'égalité relatif dans le cas contraire) qui apparaît dans la
   même famille d'opérateur. Si ce n'est pas le cas, des erreurs du
   planificateur pourraient apparaître quand l'opérateur est utilisé. De plus,
   une bonne idée (mais pas obligatoire) est qu'une famille d'opérateur de
   hachage supporte les tupes de données multiples pour fournir des
   opérateurs d'égalité pour chaque combinaison des types de données ;
   cela permet une meilleure optimisation.
  </p><div class="note"><h3 class="title">Note</h3><p>
    La fonction sous-jacente à un opérateur de jointure-découpage doit être
    marquée immuable ou stable. Si elle est volatile, le système n'essaiera
    jamais d'utiliser l'opérateur pour une jointure hachage.
   </p></div><div class="note"><h3 class="title">Note</h3><p>
    Si un opérateur de jointure-hachage a une fonction sous-jacente marquée
    stricte, la fonction doit également être complète : cela signifie
    qu'elle doit renvoyer TRUE ou FALSE, jamais NULL, pour n'importe quelle
    double entrée non NULL. Si cette règle n'est pas respectée, l'optimisation
    de découpage des opérations <code class="literal">in</code> peut générer des résultats
    faux (spécifiquement, <code class="literal">in</code> devrait renvoyer false quand la
    réponse correcte devrait être NULL ; ou bien il devrait renvoyer une
    erreur indiquant qu'il ne s'attendait pas à un résultat NULL).
   </p></div></div>

### 38\.15\.6\. <code class="literal">MERGES</code> { id="id-1.8.3.18.11" }

<div class="pgContent"><p> La clause <code class="literal">merges</code>, si elle est présente, indique au
   système qu'il est permis d'utiliser la méthode de jointure-union pour une
   jointure basée sur cet opérateur. <code class="literal">merges</code> n'a de sens que pour un
   opérateur binaire qui renvoie un <code class="literal">boolean</code> et, en pratique, cet
   opérateur doit représenter l'égalité pour des types de données ou des paires
   de types de données. </p><p> La jointure-union est fondée sur le principe d'ordonner les tables
   gauche et droite et ensuite de les comparer en parallèle. Ainsi, les deux
   types de données doivent être capable d'être pleinement ordonnées, et
   l'opérateur de jointure doit pouvoir réussir seulement pour des paires de
   valeurs tombant à la <span class="quote">« <span class="quote">même place</span> »</span> dans l'ordre de tri. En pratique,
   cela signifie que l'opérateur de jointure doit se comporter comme
   l'opérateur égalité. Mais il est possible de faire une jointure-union sur
   deux types de données distincts tant qu'ils sont logiquement compatibles.
   Par exemple, l'opérateur d'égalité
   <code class="type">smallint</code>-contre-<code class="type">integer</code> est susceptible d'opérer
   une jointure-union. Nous avons seulement besoin d'opérateurs de tri qui
   organisent les deux types de données en séquences logiquement comparables.
  </p><p>
   Pour être marqué <code class="literal">MERGES</code>, l'opérateur de jointure doit
   apparaître en tant que membre d'égalité d'une famille opérateur d'index
   <code class="literal">btree</code>. Ceci n'est pas forcé quand vous créez l'opérateur puisque, bien
   sûr, la famille d'opérateur référente n'existe pas encore. Mais
   l'opérateur ne sera pas utilisé pour les jointures de fusion sauf si
   une famille d'opérateur correspondante est trouvée. L'option
   <code class="literal">MERGES</code> agit en fait comme une aide pour le planificateur
   lui indiquant qu'il est intéressant de chercher une famille d'opérateur
   correspondant.
  </p><p>
   Un opérateur joignable par fusion doit avoir un commutateur
   (lui-même si les types de données des deux opérateurs sont identiques,
   ou un opérateur d'égalité en relation dans le cas contraire) qui
   apparaît dans la même famille d'opérateur.  Si ce n'est pas le cas, des
   erreurs du
   planificateur pourraient apparaître quand l'opérateur est utilisé. De plus,
   une bonne idée (mais pas obligatoire) est qu'une famille d'opérateur de
   hachage supporte les tupes de données multiples pour fournir des
   opérateurs d'égalité pour chaque combinaison des types de données ;
   cela permet une meilleure optimisation.
  </p><div class="note"><h3 class="title">Note</h3><p>
    La fonction sous-jacente à un opérateur de jointure-union doit être marquée
    immuable ou stable. Si elle est volatile, le système n'essaiera jamais
    d'utiliser l'opérateur pour une jointure union.
   </p></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="xoper.html" title="38.14. Opérateurs définis par l&#x27;utilisateur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 38.14. Opérateurs définis par l&#x27;utilisateur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="extend.html" title="Chapitre 38. Étendre SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/xoper-optimization.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xindex.html" title="38.16. Interfacer des extensions d&#x27;index">38.16. Interfacer des extensions d&#x27;index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/xoper-optimization.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/xoper.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
