---
title: "11.12. Examiner l'utilisation des index"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="indexes.html">Index</a></span> » <span class="breadcrumb-node">Examiner l'utilisation des index</span><div class="supported-versions">Supported Versions: <a href="../18/indexes-examine.html">18</a> / <strong>17</strong> / <a href="../16/indexes-examine.html">16</a> / <a href="../15/indexes-examine.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="indexes-collations.html" title="11.11. Index et collationnements"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 11.11. Index et collationnements</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/indexes-examine.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12. Recherche plein texte <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 11\.12\. Examiner l'utilisation des index { id="INDEXES-EXAMINE" }

<div class="pgContent"><a id="id-1.5.10.15.2" class="indexterm"></a><p>
  Bien que les index de <span class="productname">PostgreSQL</span> n'aient pas besoin
  de maintenance ou d'optimisation, il est important de s'assurer que les
  index sont effectivement utilisés sur un système en production.
  On vérifie l'utilisation d'un index pour une requête particulière avec
  la commande <a class="xref" href="sql-explain.html" title="EXPLAIN"><span class="refentrytitle">EXPLAIN</span></a>.
  Son utilisation dans notre cas est expliquée dans la
  <a class="xref" href="using-explain.html" title="14.1. Utiliser EXPLAIN">Section 14.1</a>.
  Il est aussi possible de rassembler des statistiques globales
  sur l'utilisation des index sur un serveur en cours de fonctionnement,
  comme décrit dans la <a class="xref" href="monitoring-stats.html" title="27.2. Le système de statistiques cumulatives">Section 27.2</a>.
 </p><p>
  Il est difficile de donner une procédure générale pour déterminer
  les index à créer. Plusieurs cas typiques ont été
  cités dans les exemples précédents.
  Une bonne dose d'expérimentation est souvent nécessaire dans de nombreux cas.
  Le reste de cette section donne quelques pistes.
 </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
    La première chose à faire est de lancer
    <a class="xref" href="sql-analyze.html" title="ANALYZE"><span class="refentrytitle" id="SQL-ANALYZE-TITLE">ANALYZE</span></a>.
    Cette commande collecte les informations sur la distribution des
    valeurs dans la table. Cette information est nécessaire pour estimer
    le nombre de lignes retournées par une requête. L'optimiseur
    de requêtes en a besoin pour donner des coûts réalistes aux différents
    plans de requêtes possibles. En l'absence de statistiques réelles,
    le système utilise quelques valeurs par défaut, qui ont toutes les chances
    d'être inadaptées. Examiner l'utilisation des index par une application
    sans avoir lancé <code class="command">ANALYZE</code> au préalable est, de ce fait,
    peine perdue. Voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-STATISTICS" title="24.1.3. Maintenir les statistiques de l'optimiseur">Section 24.1.3</a> et <a class="xref" href="routine-vacuuming.html#AUTOVACUUM" title="24.1.6. Le démon auto-vacuum">Section 24.1.6</a> pour plus d'informations.
   </p></li><li class="listitem"><p>
    Utiliser des données réelles pour l'expérimentation. Utiliser des
    données de test pour mettre en place des index permet
    de trouver les index utiles pour les données de test,
    mais c'est tout.
   </p><p>
    Il est particulièrement néfaste d'utiliser des jeux de données
    très réduits.
    Alors qu'une requête sélectionnant 1000 lignes parmi 100000 peut
    utiliser un index, il est peu probable qu'une requête sélectionnant 1 ligne
    dans une table de 100 le fasse, parce que les 100 lignes
    tiennent probablement dans une seule page sur le disque, et qu'il n'y a
    aucun plan d'exécution qui puisse aller plus vite que la lecture
    d'une seule page.
   </p><p>
    Être vigilant en créant des données de test. C'est souvent
    inévitable quand l'application n'est pas encore en production.
    Des valeurs très similaires, complètement aléatoires, ou
    insérées déjà triées peuvent modifier la distribution des données et
    fausser les statistiques.
   </p></li><li class="listitem"><p>
    Quand les index ne sont pas utilisés, il peut être utile pour
    les tests de forcer leur utilisation. Certains paramètres d'exécution
    du serveur peuvent interdire certains types de plans (voir
    la <a class="xref" href="runtime-config-query.html#RUNTIME-CONFIG-QUERY-ENABLE" title="19.7.1. Configuration de la méthode du planificateur">Section 19.7.1</a>).
    Par exemple, en interdisant les lectures séquentielles de tables
    <code class="varname">enable_seqscan</code>) et les jointures à boucles imbriquées
    (<code class="varname">enable_nestloop</code>), qui sont les deux plans les plus
    basiques, on force le système à utiliser un plan différent.
    Si le système continue néanmoins à choisir une lecture séquentielle
    ou une jointure à boucles imbriquées, alors il y a probablement
    une raison plus fondamentale qui empêche l'utilisation de l'index ;
    la condition peut, par exemple, ne pas correspondre à l'index.
    (Les sections précédentes expliquent quelles sortes de requêtes peuvent
    utiliser quelles sortes d'index.)
   </p></li><li class="listitem"><p>
    Si l'index est effectivement utilisé en forçant son utilisation,
    alors il y a deux possibilités : soit le système a raison et
    l'utilisation de l'index est effectivement inappropriée, soit les
    coûts estimés des plans de requêtes ne reflètent pas la réalité.
    Il faut alors comparer la durée de la requête avec et sans
    index. La commande <code class="command">EXPLAIN ANALYZE</code> peut être
    utile pour cela.
   </p></li><li class="listitem"><p>
    S'il apparaît que les estimations de coûts sont fausses, il y a
    de nouveau deux possibilités. Le coût total est calculé à partir du
    coût par ligne de chaque nœud du plan, multiplié par l'estimation de
    sélectivité du nœud de plan.
    Le coût estimé des nœuds de plan peut être ajusté avec
    des paramètres d'exécution (décrits dans la <a class="xref" href="runtime-config-query.html#RUNTIME-CONFIG-QUERY-CONSTANTS" title="19.7.2. Constantes de coût du planificateur">Section 19.7.2</a>).
    Une estimation de sélectivité inadaptée est due à des statistiques
    insuffisantes. Il peut être possible de les améliorer en
    optimisant les paramètres de collecte de statistiques.
    Voir <a class="xref" href="sql-altertable.html" title="ALTER TABLE"><span class="refentrytitle">ALTER TABLE</span></a>.
   </p><p>
    Si les coûts ne peuvent pas être ajustés à une meilleure représentation de la
    réalité, alors il faut peut-être forcer l'utilisation de l'index
    explicitement.
    Il peut aussi s'avérer utile de contacter les développeurs de
    <span class="productname">PostgreSQL</span> afin qu'ils examinent le problème.
   </p></li></ul></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="indexes-collations.html" title="11.11. Index et collationnements"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 11.11. Index et collationnements</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexes.html" title="Chapitre 11. Index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/indexes-examine.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12. Recherche plein texte <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/indexes-examine.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/indices.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
