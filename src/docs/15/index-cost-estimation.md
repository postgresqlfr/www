---
title: "64.6. Fonctions d'estimation des coûts d'index"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="indexam.html">Définition de l'interface des méthodes d'accès aux index</a></span> » <span class="breadcrumb-node">Fonctions d'estimation des coûts d'index</span><div class="supported-versions">Supported Versions: <a href="../18/index-cost-estimation.html">18</a> / <a href="../17/index-cost-estimation.html">17</a> / <a href="../16/index-cost-estimation.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="index-unique-checks.html" title="64.5. Vérification de l&#x27;unicité par les index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 64.5. Vérification de l&#x27;unicité par les index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexam.html" title="Chapitre 64. Définition de l&#x27;interface des méthodes d&#x27;accès aux index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/index-cost-estimation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="generic-wal.html" title="Chapitre 65. Enregistrements génériques des journaux de transactions">Chapitre 65. Enregistrements génériques des journaux de transactions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 64\.6\. Fonctions d'estimation des coûts d'index { id="INDEX-COST-ESTIMATION" }

<div class="pgContent"><p>
   La fonction <code class="function">amcostestimate</code> reçoit des
   informations décrivant un parcours d'index possible, incluant des listes
   de clauses WHERE et ORDER BY considérées comme utilisables
   avec l'index. Elle doit renvoyer une
   estimation du coût de l'accès à l'index et de la sélectivité des clauses
   WHERE (c'est-à-dire la fraction des lignes de la table parente qui seront
   récupérées lors du parcours de l'index). Dans les cas simples, pratiquement
   tout le travail de l'estimateur de coût peut être effectué en appelant des
   routines standard dans l'optimiseur ; la justification d'une fonction
   <code class="function">amcostestimate</code> est de permettre aux méthodes d'accès de fournir
   des connaissances spécifiques liées au type d'index, au cas où il serait possible
   d'améliorer les estimations standards.
  </p><p>
   Chaque fonction <code class="function">amcostestimate</code> doit avoir la signature :

   </p><pre class="programlisting">void
amcostestimate (PlannerInfo *root,
                IndexPath *path,
                double loop_count,
                Cost *indexStartupCost,
                Cost *indexTotalCost,
                Selectivity *indexSelectivity,
                double *indexCorrelation,
                double *indexPages);
   </pre><p>

   Les trois premiers paramètres sont des entrées :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>root</code></em></span></dt><dd><p>
       Information du planificateur sur la requête en cours de traitement.
      </p></dd><dt><span class="term"><em class="parameter"><code>path</code></em></span></dt><dd><p>
       Le chemin d'accès considéré pour l'index. Tous les champs, en dehors
       du coût et de la sélectivité, sont valides.
      </p></dd><dt><span class="term"><em class="parameter"><code>loop_count</code></em></span></dt><dd><p>
       Le nombre de répétitions du parcours d'index à
       prendre en compte dans les estimations de coût. Il sera généralement
       supérieur à 1 lors d'un parcours avec paramètres à utiliser à
       l'intérieur d'une jointure de boucle imbriquée. Notez que l'estimation
       de coût doit toujours être pour un seul parcours ; une valeur plus
       importante de <em class="parameter"><code>loop_count</code></em> signifie qu'on pourrait
       constater l'effet du cache avec plusieurs parcours.
      </p></dd></dl></div><p>
  </p><p>
   Les cinq derniers paramètres sont les sorties, passées par référence :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>*indexStartupCost</code></em></span></dt><dd><p>
       Renvoie le coût du lancement du traitement de l'index.
      </p></dd><dt><span class="term"><em class="parameter"><code>*indexTotalCost</code></em></span></dt><dd><p>
       Renvoie le coût du traitement total de l'index.
      </p></dd><dt><span class="term"><em class="parameter"><code>*indexSelectivity</code></em></span></dt><dd><p>
       Renvoie la sélectivité de l'index.
      </p></dd><dt><span class="term"><em class="parameter"><code>*indexCorrelation</code></em></span></dt><dd><p>
       Renvoie le coefficient de corrélation entre l'ordre de parcours de
       l'index et l'ordre sous-jacent de la table.
      </p></dd><dt><span class="term"><em class="parameter"><code>*indexPages</code></em></span></dt><dd><p>
       Configuré au nombre de pages feuilles de l'index.
      </p></dd></dl></div><p>
  </p><p>
   Les fonctions d'estimation de coûts doivent être écrites en C, pas
   en SQL ou dans tout autre langage procédural, parce qu'elles doivent accéder
   aux structures de données internes du planificateur/optimiseur.
  </p><p>
   Les coûts d'accès aux index doivent être calculés avec les paramètres
   utilisés par <code class="filename">src/backend/optimizer/path/costsize.c</code> : la
   récupération d'un bloc disque séquentiel a un coût de <code class="varname">seq_page_cost</code>,
   une récupération non séquentielle a un coût de <code class="varname">random_page_cost</code>, et le coût de
   traitement d'une ligne d'index doit habituellement être considéré comme
   <code class="varname">cpu_index_tuple_cost</code>. De plus, un multiple approprié de
   <code class="varname">cpu_operator_cost</code> doit être ajouté pour tous les opérateurs
   de comparaison impliqués lors du traitement de l'index (spécialement
   l'évaluation des <code class="literal">indexQuals</code>).
  </p><p>
   Les coûts d'accès doivent inclure tous les coûts dus aux disques et aux CPU
   associés au parcours d'index proprement dit, mais <span class="emphasis"><em>pas</em></span> les coûts de
   récupération ou de traitement des lignes de la table parente
   identifiées par l'index.
  </p><p>
   Le <span class="quote">« <span class="quote">coût de lancement</span> »</span> est la partie du coût total de parcours
   à dépenser avant de commencer à récupérer la première ligne.
   Pour la plupart des index, on peut prendre zéro, mais un type
   d'index avec un grand coût au démarrage peut nécessiter une valeur supérieure à zéro.
  </p><p>
   <em class="parameter"><code>indexSelectivity</code></em> doit être la fraction estimée des lignes
   de la table parente qui sera récupérée lors du parcours d'index. Dans le cas
   d'une requête à perte, ce sera typiquement plus élevé que la
   fraction des lignes qui satisfont les conditions de qualification données.
  </p><p>
   <em class="parameter"><code>indexCorrelation</code></em> doit être initialisé à la corrélation (valeur entre
   -1.0 et 1.0) entre l'ordre de l'index et celui de la table. Cela permet
   d'ajuster l'estimation du coût de récupération des lignes de la table
   parente.
  </p><p>
   <em class="parameter"><code>indexPages</code></em> doit être configuré au nombre de pages
   feuilles. Ceci est utilisé pour estimer le nombre de workers pour les
   parcours d'index parallélisés.
  </p><p>
   Quand <em class="parameter"><code>loop_count</code></em> est supérieur à 1, les nombres
   renvoyés doivent être des moyennes attendues pour tout parcours de l'index.
  </p><div class="procedure" id="id-1.10.15.12.13"><p class="title"><strong>Estimation du coût</strong></p><p>
    Un estimateur typique de coût exécute le traitement ainsi :
   </p><ol class="procedure" type="1"><li class="step"><p>
     Estime et renvoie la fraction des lignes de la table parente
     visitées d'après les conditions de qualification données. En l'absence de toute
     connaissance spécifique sur le type d'index, on utilise la fonction standard
     de l'optimiseur <code class="function">clauselist_selectivity()</code> :

     </p><pre class="programlisting">+*indexSelectivity = clauselist_selectivity(root, path-&gt;indexquals,
                                           path-&gt;indexinfo-&gt;rel-&gt;relid,
                                           JOIN_INNER, NULL);
     </pre><p>
    </p></li><li class="step"><p>
     Estime le nombre de lignes d'index visitées lors du parcours. Pour
     de nombreux types d'index, il s'agit de
     <em class="parameter"><code>indexSelectivity</code></em> multiplié par le nombre de
     lignes dans l'index, mais cela peut valoir plus (la taille
     de l'index en pages et lignes est disponible à partir de la structure
     <code class="literal">path-&gt;indexinfo</code>).
    </p></li><li class="step"><p>
     Estime le nombre de pages d'index récupérées pendant le parcours.
     Ceci peut être simplement <em class="parameter"><code>indexSelectivity</code></em>
     multiplié par la taille en pages de l'index.
    </p></li><li class="step"><p>
     Calcule le coût d'accès à l'index. Un estimateur générique peut le
     faire ainsi :

     </p><pre class="programlisting">    /*
     * On suppose généralement que les pages d'index sont lues
     * séquentiellement, elles coûtent donc seq_page_cost each, et pas random_page_cost.
     * Nous ajoutons l'évaluation des qualificateurs pour chaque ligne d'index.
     * Tous les coûts sont supposés être payés de manière incrémentale pendant le parcours.
     */
    cost_qual_eval(&amp;index_qual_cost, path-&gt;indexquals, root);
    *indexStartupCost = index_qual_cost.startup;
    *indexTotalCost = seq_page_cost * numIndexPages +
        (cpu_index_tuple_cost + index_qual_cost.per_tuple) * numIndexTuples;
     </pre><p>

     Néanmoins, le calcul ci-dessus ne prend pas en compte l'amortissement des
     lectures des index à travers des parcours répétés.
    </p></li><li class="step"><p>
     Estime la corrélation de l'index. Pour un index ordonné sur un seul champ,
     cela peut se trouver dans pg_statistic. Si la corrélation est inconnue,
     l'estimation conservatrice est zéro (pas de corrélation).
    </p></li></ol></div><p>
   Des exemples de fonctions d'estimation du coût sont disponibles dans
   <code class="filename">src/backend/utils/adt/selfuncs.c</code>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="index-unique-checks.html" title="64.5. Vérification de l&#x27;unicité par les index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 64.5. Vérification de l&#x27;unicité par les index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexam.html" title="Chapitre 64. Définition de l&#x27;interface des méthodes d&#x27;accès aux index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/index-cost-estimation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="generic-wal.html" title="Chapitre 65. Enregistrements génériques des journaux de transactions">Chapitre 65. Enregistrements génériques des journaux de transactions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/index-cost-estimation.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/indexam.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
