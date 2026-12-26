<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>69.4. Implémentation</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spgist-extensibility.html" title="69.3. Extensibilité" /><link rel="next" href="spgist-examples.html" title="69.5. Exemples" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="spgist.html">Index SP-GiST</a></span> » <span class="breadcrumb-node">Implémentation</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spgist-extensibility.html" title="69.3. Extensibilité">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spgist.html" title="Chapitre 69. Index SP-GiST">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spgist-examples.html" title="69.5. Exemples">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">69.3. Extensibilité </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 69.5. Exemples</td></tr></table></div><div class="sect1" id="SPGIST-IMPLEMENTATION"><div class="titlepage"><div><div><h2 class="title" style="clear: both">69.4. Implémentation <a href="#SPGIST-IMPLEMENTATION" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="spgist-implementation.html#SPGIST-LIMITS">69.4.1. Limites de SP-GiST</a></span></dt><dt><span class="sect2"><a href="spgist-implementation.html#SPGIST-NULL-LABELS">69.4.2. SP-GiST sans label de nœud</a></span></dt><dt><span class="sect2"><a href="spgist-implementation.html#SPGIST-ALL-THE-SAME">69.4.3. Lignes intermédiaires <span class="quote">« <span class="quote">All-the-same</span> »</span></a></span></dt></dl></div><p>
   Cette section traite des détails d'implémentation et d'autres astuces qui sont
   utiles à connaître pour implémenter des opérateurs de classe <acronym class="acronym">SP-GiST</acronym>.
  </p><div class="sect2" id="SPGIST-LIMITS"><div class="titlepage"><div><div><h3 class="title">69.4.1. Limites de SP-GiST <a href="#SPGIST-LIMITS" class="id_link">#</a></h3></div></div></div><p>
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
   </p></div><div class="sect2" id="SPGIST-NULL-LABELS"><div class="titlepage"><div><div><h3 class="title">69.4.2. SP-GiST sans label de nœud <a href="#SPGIST-NULL-LABELS" class="id_link">#</a></h3></div></div></div><p>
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
   </p></div><div class="sect2" id="SPGIST-ALL-THE-SAME"><div class="titlepage"><div><div><h3 class="title">69.4.3. Lignes intermédiaires <span class="quote">« <span class="quote">All-the-same</span> »</span> <a href="#SPGIST-ALL-THE-SAME" class="id_link">#</a></h3></div></div></div><p>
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
   </p></div></div></div></body></html>