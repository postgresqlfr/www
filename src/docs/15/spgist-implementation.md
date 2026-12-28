---
title: "69.4. Implémentation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="spgist.html">Index SP-GiST</a></span> » <span class="breadcrumb-node">Implémentation</span><div class="supported-versions">Supported Versions: <a href="../16/spgist-implementation.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="spgist-extensibility.html" title="69.3. Extensibilité"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 69.3. Extensibilité</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="spgist.html" title="Chapitre 69. Index SP-GiST"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/spgist-implementation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="spgist-examples.html" title="69.5. Exemples">69.5. Exemples <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 69\.4\. Implémentation { id="SPGIST-IMPLEMENTATION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="spgist-implementation.html#SPGIST-LIMITS">69.4.1. Limites de SP-GiST</a></span></dt><dt><span class="sect2"><a href="spgist-implementation.html#SPGIST-NULL-LABELS">69.4.2. SP-GiST sans label de nœud</a></span></dt><dt><span class="sect2"><a href="spgist-implementation.html#SPGIST-ALL-THE-SAME">69.4.3. Lignes intermédiaires <span class="quote">« <span class="quote">All-the-same</span> »</span></a></span></dt></dl></div><p>
   Cette section traite des détails d'implémentation et d'autres astuces qui sont
   utiles à connaître pour implémenter des opérateurs de classe <acronym class="acronym">SP-GiST</acronym>.
  </p></div>

### 69\.4\.1\. Limites de SP\-GiST { id="SPGIST-LIMITS" }

<div class="pgContent"><p>
    Les lignes de feuille individuelles et les lignes intermédiaires doivent tenir dans une
    unique page d'index (8 ko par défaut). Cependant, lorsque des données de taille variable
    sont indexées, les longues valeurs ne sont uniquement supportées que par les arbres suffixés,
    dans lesquels chaque niveau de l'arbre contient un préfixe qui est suffisamment petit
    pour tenir dans une page. La classe d'opérateurs doit uniquement définir <code class="structfield">longValuesOK</code>
    à TRUE si elle supporte ce cas de figure. Dans le cas contraire, le cœur de <acronym class="acronym">SP-GiST</acronym>
    rejettera l'indexation d'une valeur plus large qu'une page.
   </p><p>
    De la même manière, il est de la responsabilité de l'opérateur de classe
    de s'assurer que la taille des lignes intermédiaires soit plus petite
    qu'une page ; cela limite le nombre de nœuds enfants qui peuvent être utilisés
    dans une ligne intermédiaire, ainsi que la taille maximum d'un préfixe.
   </p><p>
    Une autre limite est que lorsqu'un nœud de ligne intermédiaire pointe vers
    un ensemble de lignes de feuille, ces lignes doivent toutes être dans la même
    page d'index (il s'agit d'une décision d'architecture pour réduire le temps de recherche
    et utiliser moins de mémoire dans les liens qui lient de telles lignes ensemble).
    Si l'ensemble de lignes de feuille grandit plus qu'une page, un découpage est réalisé
    et un nœud intermédiaire est inséré. Pour que ce mécanisme résolve le problème,
    le nouveau nœud intermédiaire <span class="emphasis"><em>doit</em></span> diviser l'ensemble de valeurs
    de feuilles en plus d'un groupe de nœuds. Si la fonction <code class="function">picksplit</code>
    de la classe d'opérateurs n'y parvient pas, le cœur de <acronym class="acronym">SP-GiST</acronym> met en œuvre
    des mesures extraordinaires telles que décrites dans <a class="xref" href="spgist-implementation.html#SPGIST-ALL-THE-SAME" title="69.4.3. Lignes intermédiaires « All-the-same »">Section 69.4.3</a>.
   </p><p>
    Quand <code class="structfield">longValuesOK</code> vaut true, il est attendu
    que les niveaux successifs de l'arbre <acronym class="acronym">SP-GiST</acronym>
    absorbera de plus en plus d'informations dans les prefixes et labels de
    noeuds des enregistrements internes, rendant la donnée feuille de plus en
    plus petite, pour qu'à la fin, elle tienne sur un bloc. Pour empêcher les
    bugs dans les classes d'opérateurs, du style boucle d'insertions infinies,
    le code principal de  <acronym class="acronym">SP-GiST</acronym> lèvera une erreur si la
    donnée feuille ne devient pas plus petite au bout de dix cycles d'appel à
    la méthode <code class="function">choose</code>.
   </p><p>
    Quand <code class="structfield">longValuesOK</code> vaut true, il est attendu
    que les niveaux successifs de l'arbre <acronym class="acronym">SP-GiST</acronym>
    absorberont de plus en plus d'informations dans les préfixes et labels de
    nœuds des lignes internes, rendant la donnée requise pour la feuille de
    plus en plus petite, jusqu'à ce qu'elle tienne sur un bloc. Pour empêcher
    que des bugs dans les classes d'opérateurs causent des boucles d'insertion
    infinies, le noyau de <acronym class="acronym">SP-GiST</acronym> lèvera une erreur si la
    donnée de la feuille ne devient pas plus petite dans les dix cycles
    d'appel à la méthode <code class="function">choose</code>.
   </p></div>

### 69\.4\.2\. SP\-GiST sans label de nœud { id="SPGIST-NULL-LABELS" }

<div class="pgContent"><p>
    Certains algorithmes d'arbres utilisent un ensemble de nœuds figé pour chaque ligne intermédiaire ;
    par exemple, l'arbre quad-tree impose exactement quatre nœuds correspondant aux quatre coins autour du
    centroïde de la ligne intermédiaire. Dans ce cas, le code travaille généralement avec les nœuds
    au moyen de leur identifiant, et le besoin de label de nœud ne se fait pas ressentir.
    Pour supprimer les labels de nœud (et ainsi gagner de l'espace), la fonction <code class="function">picksplit</code>
    peut retourner NULL pour le tableau <code class="structfield">nodeLabels</code>, et de même, la fonction
    <code class="function">choose</code> peut retourner NULL pour le tableau <code class="structfield">prefixNodeLabels</code>
    lors de l'action <code class="literal">spgSplitTuple</code>
    Cela aura pour effet d'obtenir une valeur NULL pour <code class="structfield">nodeLabels</code> lors des appels
    aux fonctions <code class="function">choose</code> et <code class="function">inner_consistent</code>.
    En principe, les labels de nœuds peuvent être utilisés par certaines lignes intermédiaires, et ignorés
    pour les autres de même index.
   </p><p>
    Lorsqu'une ligne intermédaire sans label est concerné, la fonction <code class="function">choose</code>
    ne peut pas retourner <code class="literal">spgAddNode</code> car l'ensemble
    des nœuds est supposé être fixé dans de tels cas.
   </p></div>

### 69\.4\.3\. Lignes intermédiaires <span class="quote">« <span class="quote">All\-the\-same</span> »</span> { id="SPGIST-ALL-THE-SAME" }

<div class="pgContent"><p>
    Le cœur de <acronym class="acronym">SP-GiST</acronym> peut surcharger les résultats de
    la fonction <code class="function">picksplit</code> de l'opérateur de classe lorsque
    <code class="function">picksplit</code> ne réussit pas à diviser la valeur de la feuille fournie en
    au moins un nœud. Dans ce cas, la nouvelle ligne intermédiaire
    est créée avec de multiples nœuds qui ont tous le même label (si un label est défini)
    qui est celui attribué au nœud utilisé par <code class="function">picksplit</code> et les valeurs
    des feuilles sont divisées aléatoirement entre les nœuds équivalents.
    Le drapeau <code class="literal">allTheSame</code> est activé sur la ligne intermédiaire pour signifier aux fonctions
    <code class="function">choose</code> et <code class="function">inner_consistent</code> que la
    ligne n'a pas l'ensemble de nœud attendu.
   </p><p>
    Lorsque le cas d'une ligne <code class="literal">allTheSame</code> est rencontré, le résultat de la fonction <code class="function">choose</code>
    sous la forme <code class="literal">spgMatchNode</code> est interprété de manière à ce que la nouvelle valeur
    puisse être assignée à chacun des nœuds équivalents ; le code du cœur de <acronym class="acronym">SP-GiST</acronym> ignorera
    la valeur <code class="structfield">nodeN</code> fournie et descendra dans l'un des nœuds enfants
    au hasard (pour conserver l'équilibre de l'arbre). Il s'agirait d'une erreur si
    la fonction <code class="function">choose</code> retournait <code class="literal">spgAddNode</code> car tous
    les nœuds ne seraient pas équivalent ; l'action <code class="literal">spgSplitTuple</code> doit être utilisée
    si la valeur à insérer ne correspond pas aux nœuds existants.
   </p><p>
    Lorsque le cas d'une ligne <code class="literal">allTheSame</code> est rencontré, la fonction
    <code class="function">inner_consistent</code> peut tout autant retourner tous les nœuds ou aucun des nœuds ciblés
    pour continuer la recherche indexée car ils sont tous équivalents.
    Cela peut éventuellement nécessiter du code spécifique, suivant le support
    réalisé par la fonction <code class="function">inner_consistent</code> concernant
    la signification des nœuds.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="spgist-extensibility.html" title="69.3. Extensibilité"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 69.3. Extensibilité</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="spgist.html" title="Chapitre 69. Index SP-GiST"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/spgist-implementation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="spgist-examples.html" title="69.5. Exemples">69.5. Exemples <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/spgist-implementation.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/spgist.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
