---
title: "F.29. pg_overexplain -- permet à EXPLAIN d'afficher encore plus de détails"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">pg_overexplain  --  permet à EXPLAIN d'afficher encore plus de détails</span><div class="supported-versions">Supported Versions: <strong>18</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="pglogicalinspect.html" title="F.28. pg_logicalinspect  --  inspection des composants de décodage logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.28. pg_logicalinspect  --  inspection des composants de décodage logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/pgoverexplain.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgprewarm.html" title="F.30. pg_prewarm  --  précharger les données des relations dans le cache
  disque de PostgreSQL">F.30. pg_prewarm  --  précharger les données des relations dans le cache
  disque de PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.29\. pg\_overexplain \-\- permet à EXPLAIN d'afficher encore plus de détails { id="PGOVEREXPLAIN" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="pgoverexplain.html#PGOVEREXPLAIN-DEBUG">F.29.1. EXPLAIN (DEBUG)</a></span></dt><dt><span class="sect2"><a href="pgoverexplain.html#PGOVEREXPLAIN-RANGE-TABLE">F.29.2. EXPLAIN (RANGE_TABLE)</a></span></dt><dt><span class="sect2"><a href="pgoverexplain.html#PGOVEREXPLAIN-AUTHOR">F.29.3. Auteur</a></span></dt></dl></div><a id="id-1.11.7.40.2" class="indexterm"></a><p>
  Le module <code class="filename">pg_overexplain</code> étend la commande <code class="command">EXPLAIN</code>
  avec de nouvelles options fournissant des sorties supplémentaires. Il est principalement destiné
  à aider au débogage et au développement du planificateur, plutôt qu'à une utilisation générale.
  Étant donné que ce module affiche des détails internes des structures de données du planificateur,
  il peut être nécessaire de se référer au code source pour en comprendre la sortie. De plus,
  cette sortie est susceptible d'évoluer aussi souvent que les structures de données qu'elle expose.
 </p><p>
  Pour l'utiliser, chargez-la dans le serveur. Vous pouvez la charger dans une
  session individuelle :

</p><pre class="programlisting">
LOAD 'pg_overexplain';
</pre><p>

  Vous pouvez aussi la précharger dans certaines ou toutes les sessions en
  incluant
  <code class="literal">pg_overexplain</code> dans
  <a class="xref" href="runtime-config-client.html#GUC-SESSION-PRELOAD-LIBRARIES">session_preload_libraries</a> ou
  <a class="xref" href="runtime-config-client.html#GUC-SHARED-PRELOAD-LIBRARIES">shared_preload_libraries</a> dans
  <code class="filename">postgresql.conf</code>.
 </p></div>

### F\.29\.1\. EXPLAIN (DEBUG) { id="PGOVEREXPLAIN-DEBUG" }

<div class="pgContent"><p>
   L'option <code class="literal">DEBUG</code> affiche des informations diverses issues
   de l'arbre de planification qui ne sont normalement pas affichées, car elles ne sont
   pas censées être d'intérêt général. Pour chaque nœud de plan individuel, les champs suivants
   seront affichés. Voir <code class="structname">Plan</code> dans <code class="filename">nodes/plannodes.h</code>
   pour une documentation plus détaillée de ces champs.
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     <code class="literal">Disabled Nodes</code>. La commande  <code class="command">EXPLAIN</code>
     classique détermine si un nœud est désactivé en comparant le nombre de nœuds désactivés
     à la somme de ceux des nœuds sous-jacents. Cette option affiche la valeur brute du compteur.
    </p></li><li class="listitem"><p>
     <code class="literal">Parallel Safe</code>. Indique si un nœud de l'arbre de planification
     peut apparaître en toute sécurité sous un nœud <code class="literal">Gather</code> ou
     <code class="literal">Gather Merge</code>, indépendamment du fait qu'il y figure
     réellement ou non.
    </p></li><li class="listitem"><p>
     <code class="literal">Plan Node ID</code>. Un identifiant interne unique pour chaque nœud
     de planification. Il est utilisé pour coordonner l'activité des requêtes parallèles.
    </p></li><li class="listitem"><p>
     <code class="literal">extParam</code> et <code class="literal">allParam</code>. Informations sur les paramètres numérotés
     affectant ce nœud du plan ou ses enfants. En mode texte, ces champs ne sont affichés que s'ils
     ne sont pas vides.
    </p></li></ul></div><p>
   Une fois par requête, l'option <code class="literal">DEBUG</code> affichera également les champs suivants.
   Voir <code class="structname">PlannedStmt</code> dans <code class="filename">nodes/plannodes.h</code> pour plus de détails.
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     <code class="literal">Command Type</code>. Par exemple, <code class="literal">select</code>
     ou <code class="literal">update</code>.
    </p></li><li class="listitem"><p>
     <code class="literal">Flags</code>. Une liste séparée par des virgules des membres
     booléens de la structure <code class="structname">PlannedStmt</code> ayant la valeur
     <code class="literal">true</code>. Cela inclut :
     <code class="literal">hasReturning</code>, <code class="literal">hasModifyingCTE</code>,
     <code class="literal">canSetTag</code>, <code class="literal">transientPlan</code>,
     <code class="literal">dependsOnRole</code>, <code class="literal">parallelModeNeeded</code>.
    </p></li><li class="listitem"><p>
     <code class="literal">Subplans Needing Rewind</code>. Identifiants entiers des sous-plans
     susceptibles de devoir être relus par l'exécuteur.
    </p></li><li class="listitem"><p>
     <code class="literal">Relation OIDs</code>. OID des relations dont dépend ce plan.
    </p></li><li class="listitem"><p>
     <code class="literal">Executor Parameter Types</code>. OID de type pour chaque paramètre d'exécuteur
     (par exemple, lorsqu'une boucle imbriquée est choisie et qu'un paramètre est utilisé pour
     transmettre une valeur à une recherche d'index interne). Cela n'inclut pas les paramètres
     fournis par l'utilisateur à une instruction préparée.
    </p></li><li class="listitem"><p>
     <code class="literal">Parse Location</code>. Indique l'emplacement dans la chaîne de requête
     transmise au planificateur où le texte de la requête peut être trouvé.
     Peut valoir <code class="literal">Unknown</code> dans certains contextes.
     Sinon, cela peut être
     <code class="literal">NNN to end</code> (<code class="literal">NNN</code> étant un entier) ou
     <code class="literal">NNN for MMM bytes</code> (<code class="literal">NNN</code> et <code class="literal">MMM</code>
     étant des entiers).
    </p></li></ul></div></div>

### F\.29\.2\. EXPLAIN (RANGE\_TABLE) { id="PGOVEREXPLAIN-RANGE-TABLE" }

<div class="pgContent"><p>
   L'option <code class="literal">RANGE_TABLE</code> affiche les informations de l'arbre de plan
   concernant spécifiquement la table de portée (range table) de la requête. Les entrées
   de la table de portée correspondent grossièrement aux éléments figurant dans la clause
   <code class="literal">FROM</code> de la requête, mais il existe de nombreuses exceptions. Par exemple,
   les sous-requêtes jugées inutiles peuvent être supprimées entièrement de la table de portée,
   tandis que l'expansion des héritages ajoute des entrées pour les tables filles non nommées
   directement dans la requête.
  </p><p>
   Les entrées de la table de portée sont généralement référencées dans le plan de requête
   par un indice de table de portée (RTI). Les nœuds de plan qui référencent un ou
   plusieurs RTI seront annotés à l'aide de l'un des champs suivants :
   <code class="literal">Scan RTI</code>, <code class="literal">Nominal RTI</code>,
   <code class="literal">Exclude Relation RTI</code>, <code class="literal">Append RTIs</code>.
  </p><p>
   De plus, la requête dans son ensemble peut maintenir des listes d'indices de table de portée
   nécessaires à divers traitements. Ces listes seront affichées une fois par requête
   et étiquetées comme <code class="literal">Unprunable RTIs</code> ou <code class="literal">Result RTIs</code>.
   En mode texte, ces champs ne sont affichés que s'ils ne sont pas vides.
  </p><p>
   Enfin, et surtout, l'option <code class="literal">RANGE_TABLE</code> affichera un
   vidage complet de la table de portée de la requête. Chaque entrée est annotée
   avec son indice, son type (par exemple, <code class="literal">relation</code>,
    <code class="literal">subquery</code>, ou <code class="literal">join</code>), suivi du contenu de
   divers champs supplémentaires. Certains de ces champs ne sont affichés que
   pour certains types d'entrés. Par exemple, <code class="literal">Eref</code> est affiché
   pour tous les types d'entrées, mais <code class="literal">CTE Name</code> l'est uniquement
   pour les entrées de type <code class="literal">cte</code>.
  </p><p>
   Pour plus d'informations sur les entrées de la table de portée, se référer à la définition
   de <code class="structname">RangeTblEntry</code> dans <code class="filename">nodes/plannodes.h</code>.
  </p></div>

### F\.29\.3\. Auteur { id="PGOVEREXPLAIN-AUTHOR" }

<div class="pgContent"><p>
   Robert Haas <code class="email">&lt;<a class="email" href="mailto:rhaas@postgresql.org">rhaas@postgresql.org</a>&gt;</code>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="pglogicalinspect.html" title="F.28. pg_logicalinspect  --  inspection des composants de décodage logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.28. pg_logicalinspect  --  inspection des composants de décodage logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/pgoverexplain.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="pgprewarm.html" title="F.30. pg_prewarm  --  précharger les données des relations dans le cache
  disque de PostgreSQL">F.30. pg_prewarm  --  précharger les données des relations dans le cache
  disque de PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/pgoverexplain.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/pgoverexplain.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
