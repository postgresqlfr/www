---
title: "62.3. Parcours d'index"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="indexam.html">Définition de l'interface des méthodes d'accès aux index</a></span> » <span class="breadcrumb-node">Parcours d'index</span><div class="supported-versions">Supported Versions: <a href="../18/index-scanning.html">18</a> / <strong>17</strong> / <a href="../16/index-scanning.html">16</a> / <a href="../15/index-scanning.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="index-functions.html" title="62.2. Fonctions des méthodes d&#x27;accès aux index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 62.2. Fonctions des méthodes d&#x27;accès aux index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexam.html" title="Chapitre 62. Définition de l&#x27;interface des méthodes d&#x27;accès aux index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/index-scanning.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="index-locking.html" title="62.4. Considérations sur le verrouillage d&#x27;index">62.4. Considérations sur le verrouillage d&#x27;index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 62\.3\. Parcours d'index { id="INDEX-SCANNING" }

<div class="pgContent"><p>
   Dans un parcours d'index, la responsabilité de la méthode d'accès
   est de recracher tous les TID de toutes les lignes qu'on lui a dit correspondre
   aux <em class="firstterm">clés de parcours</em>. La méthode d'accès n'est
   impliquée <span class="emphasis"><em>ni</em></span> dans la récupération de ces lignes dans la
   table parente de l'index, <span class="emphasis"><em>ni</em></span> dans les tests de
   qualification ou autre condition.
  </p><p>
   Une clé de parcours est une représentation interne d'une clause
   <code class="literal">WHERE</code> de la forme <em class="replaceable"><code>clé_index</code></em>
   <em class="replaceable"><code>opérateur</code></em> <em class="replaceable"><code>constante</code></em>,
   où la clé est une des colonnes de l'index et l'opérateur un des
   membres de la famille d'opérateurs associée à cette colonne. Un
   parcours d'index a entre zéro et plusieurs clés de parcours assemblées
   implicitement avec des AND  --  les lignes renvoyées doivent satisfaire
   toutes les conditions indiquées.
  </p><p>
   La méthode d'accès peut indiquer que l'index est <em class="firstterm">à
    perte</em> ou nécessite une vérification pour une requête
   particulière ; ceci implique que le parcours d'index renvoie toutes les
   entrées qui correspondent à la clé de parcours, plus éventuellement des
   entrées supplémentaires qui ne correspondent pas. La machinerie du parcours
   d'index du système principal applique alors les conditions de l'index à
   la ligne pour vérifier si elle doit effectivement être retenue. Si l'option
   de vérification n'est pas indiquée, le parcours d'index doit renvoyer
   exactement l'ensemble d'entrées correspondantes.
  </p><p>
   La méthode d'accès doit s'assurer
   qu'elle trouve correctement toutes les entrées correspondantes aux clés de
   parcours données, et seulement celles-ci. De plus, le système principal
   se contente de transférer toutes les clauses <code class="literal">WHERE</code>
   qui correspondent aux clés d'index
   et aux familles d'opérateurs, sans analyse sémantique permettant de
   déterminer si elles sont redondantes ou contradictoires. Par exemple, avec
   <code class="literal">WHERE x &gt; 4 AND x &gt; 14</code>, où <code class="literal">x</code>
   est une colonne
   indexée par B-tree, c'est à la fonction B-tree <code class="function">amrescan</code>
   de déterminer que la première clé de parcours est redondante et peut être
   annulée. Le supplément de pré-traitement nécessaire lors de
   <code class="function">amrescan</code> dépend du niveau de réduction des clés de
   parcours en une forme <span class="quote">« <span class="quote">normalisée</span> »</span> nécessaire à la
   méthode d'accès à l'index.
  </p><p>
   Certaines méthodes d'accès renvoient des entrées d'index dans un ordre bien
   défini, d'autres non. Il existe en fait deux façons différentes permettant
   à une méthode d'accès de fournir une sortie triée :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Les méthodes d'accès qui renvoient toujours les entrées dans l'ordre
      naturel des données (comme les B-tree) doivent configurer
      <code class="structfield">amcanorder</code> à
      true. Actuellement, ces méthodes d'accès doivent utiliser des nombres
      de stratégie compatibles avec les B-tree pour les opérateurs d'égalité
      et de tri.
     </p></li><li class="listitem"><p>
      Les méthodes d'accès qui supportent les opérateurs de tri doivent
      configurer <code class="structfield">amcanorderbyop</code>
      à true. Ceci indique que l'index est capable de renvoyer les entrées
      dans un ordre satisfaisant <code class="literal">ORDER BY</code>
      <em class="replaceable"><code>clé_index</code></em> <em class="replaceable"><code>opérateur</code></em>
      <em class="replaceable"><code>constante</code></em>. Les modificateurs de parcours de
      cette forme peuvent être passés à <code class="function">amrescan</code> comme
      décrit précédemment.
     </p></li></ul></div><p>
  </p><p>
   La fonction <code class="function">amgettuple</code> dispose d'un argument
   <code class="literal">direction</code>,
   qui peut être soit <code class="literal">ForwardScanDirection</code> (le cas normal), soit
   <code class="literal">BackwardScanDirection</code>. Si le premier appel après
   <code class="function">amrescan</code> précise <code class="literal">BackwardScanDirection</code>, alors
   l'ensemble des entrées d'index correspondantes est à parcourir de l'arrière
   vers l'avant plutôt que dans la direction normale (d'avant en arrière).
   <code class="function">amgettuple</code> doit donc renvoyer la dernière ligne correspondante dans
   l'index, plutôt que la première, comme cela se fait normalement. (Cela ne
   survient que pour les méthodes
   d'accès qui initialise <code class="structfield">amcanorder</code> à true.) Après
   le premier appel, <code class="function">amgettuple</code>
   doit être préparé pour continuer le parcours dans la direction adaptée à partir de
   l'entrée la plus récemment renvoyée. (Mais si
   <code class="structfield">amcanbackward</code> vaut
   false, tous les appels suivants auront la même direction que le premier.)
  </p><p>
   Les méthodes d'accès qui supportent les parcours ordonnés doivent supporter
   le <span class="quote">« <span class="quote">marquage</span> »</span> d'une position dans un parcours pour retourner
   plus tard à la position marquée. La même position peut être restaurée
   plusieurs fois. Néanmoins, seule une position par parcours a besoin d'être
   conservée en mémoire ; un nouvel appel à <code class="function">ammarkpos</code>
   surcharge la position anciennement marquée. Une méthode d'accès qui ne
   supporte pas les parcours ordonnés n'a pas besoin de fournir les fonctions
   <code class="function">ammarkpos</code> et <code class="function">amrestrpos</code> dans sa
   structure <code class="structname">IndexAmRoutine</code> ; configurez ces
   pointeurs à NULL dans ce cas.
  </p><p>
   Les positions du parcours et du marquage doivent être conservées de façon
   cohérente dans le cas d'insertions et de suppressions concurrentes dans
   l'index. Il est acceptable qu'une entrée tout juste insérée ne soit
   pas retournée par un parcours qui l'aurait trouvée
   si l'entrée avait existé au démarrage du
   parcours. De même est-il correct qu'un parcours
   retourne une telle entrée lors d'un re-parcours ou d'un retour arrière,
   alors même qu'il ne l'a pas retournée lors du parcours initial.
   De même, une suppression concurrente peut être, ou non, visible dans
   les résultats d'un parcours. Il est primordial qu'insertions et suppressions
   ne conduisent pas le parcours à oublier ou dupliquer des entrées qui ne sont
   pas insérées ou supprimées.
  </p><p>
   Si l'index stocke les valeurs originales des données indexées (et pas une
   représentation à perte), il est utile de supporter les <a class="link" href="indexes-index-only-scans.html" title="11.9. Parcours d'index seul et index couvrants">parcours d'index seul</a>, pour
   lesquels l'index renvoie la donnée réelle et non pas
   juste le TID de la ligne dans la table. Ceci n'évitera des I/O que
   si la carte de visibilité montre que le TID est sur une page dont toutes
   les lignes sont visibles par toutes les transactions en cours. Sinon, la
   ligne de la table doit être visitée de toute façon pour s'assurer de
   sa visibilité pour la transaction en cours. Mais cela ne concerne pas la
   méthode d'accès.
  </p><p>
   Un parcours d'index peut utiliser <code class="function">amgetbitmap</code> à la place de
   <code class="function">amgettuple</code> pour
   récupérer toutes les lignes en un unique appel. Cette méthode peut s'avérer
   nettement plus efficace que <code class="function">amgettuple</code> parce qu'elle
   permet d'éviter les cycles de verrouillage/déverrouillage à l'intérieur de la
   méthode d'accès. En principe, <code class="function">amgetbitmap</code> a les mêmes
   effets que des appels répétés à <code class="function">amgettuple</code>, mais
   plusieurs restrictions ont été imposées pour simplifier la procédure. En
   premier lieu, <code class="function">amgetbitmap</code> renvoie toutes les lignes
   en une fois et le marquage ou la restauration des positions de parcours n'est
   pas supporté. Ensuite, les lignes sont renvoyées dans un bitmap qui n'a pas
   d'ordre spécifique, ce qui explique pourquoi <code class="function">amgetbitmap</code>
   ne prend pas de <code class="literal">direction</code> en argument. (Les opérateurs
   de tri ne seront jamais fournis non plus pour un tel parcours.)
   De plus, il n'existe aucune disposition pour les parcours d'index seul avec
   <code class="function">amgetbitmap</code> car il n'y a aucun moyen de renvoyer le
   contenu des lignes d'index.
   Enfin, <code class="function">amgetbitmap</code> ne garantit pas le verrouillage
   des lignes renvoyées, avec les implications précisées dans <a class="xref" href="index-locking.html" title="62.4. Considérations sur le verrouillage d'index">Section 62.4</a>.
  </p><p>
   Notez qu'il est permis à une méthode d'accès d'implémenter seulement
   <code class="function">amgetbitmap</code> et pas <code class="function">amgettuple</code>, ou
   vice versa, si son fonctionnement interne ne convient qu'à une seule des API.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="index-functions.html" title="62.2. Fonctions des méthodes d&#x27;accès aux index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 62.2. Fonctions des méthodes d&#x27;accès aux index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexam.html" title="Chapitre 62. Définition de l&#x27;interface des méthodes d&#x27;accès aux index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/index-scanning.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="index-locking.html" title="62.4. Considérations sur le verrouillage d&#x27;index">62.4. Considérations sur le verrouillage d&#x27;index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/index-scanning.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/indexam.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
