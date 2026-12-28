---
title: "60.1. Fonctions de support d'une méthode d'échantillonnage"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="tablesample-method.html">Écrire une méthode d'échantillonnage de table</a></span> » <span class="breadcrumb-node">Fonctions de support d'une méthode d'échantillonnage</span><div class="supported-versions">Supported Versions: <a href="../18/tablesample-support-functions.html">18</a> / <a href="../17/tablesample-support-functions.html">17</a> / <a href="../16/tablesample-support-functions.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="tablesample-method.html" title="Chapitre 60. Écrire une méthode d&#x27;échantillonnage de table"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 60. Écrire une méthode d&#x27;échantillonnage de table</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tablesample-method.html" title="Chapitre 60. Écrire une méthode d&#x27;échantillonnage de table"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/tablesample-support-functions.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="custom-scan.html" title="Chapitre 61. Écrire un module de parcours personnalisé">Chapitre 61. Écrire un module de parcours personnalisé <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 60\.1\. Fonctions de support d'une méthode d'échantillonnage { id="TABLESAMPLE-SUPPORT-FUNCTIONS" }

<div class="pgContent"><p>
   La fonction du gestionnaire TSM renvoie une structure
   <code class="type">TsmRoutine</code> allouée avec palloc contenant des pointeurs
   vers les fonctions de support décrites ci-dessous. La plupart des
   fonctions sont obligatoires, mais certaines sont optionnelles, et
   leurs pointeurs peuvent être NULL.
  </p><p>
   </p><pre class="programlisting">
void
SampleScanGetSampleSize (PlannerInfo *root,
                         RelOptInfo *baserel,
                         List *paramexprs,
                         BlockNumber *pages,
                         double *tuples);
   </pre><p>
   Cette fonction est appelée durant la planification. Elle doit
   estimer le nombre de pages de la relation qui seront lues
   lors d'un simple parcours, et le nombre de lignes qui seront
   sélectionnées lors du parcours. (Par exemple, cela pourrait
   être déterminé en estimant la fraction échantillonnée,
   puis en multipliant <code class="literal">baserel-&gt;pages</code>
   et <code class="literal">baserel-&gt;tuples</code> par ce chiffre,
   après s'être assuré d'avoir arrondi ces chiffres à des
   valeurs entières.) La liste <code class="literal">paramexprs</code>
   contient les expressions qui sont les paramètres de la clause
   <code class="literal">TABLESAMPLE</code>. Il est recommandé d'utiliser
   la fonction <code class="function">estimate_expression_value</code> pour
   essayer de réduire ces expressions à des constantes, si leurs
   valeurs sont nécessaires pour les besoins de l'estimation ; mais la
   fonction doit renvoyer les estimations des tailles même si elles
   ne peuvent être réduites, et elle ne devrait pas échouer même
   si les valeurs apparaissent invalides (rappelez-vous qu'il s'agit
   uniquement d'une estimation de valeurs futures à l'exécution). Les
   paramètres <code class="literal">pages</code> et <code class="literal">tuples</code>
   sont les valeurs de sortie.
  </p><p>
   </p><pre class="programlisting">
void
InitSampleScan (SampleScanState *node,
                int eflags);
   </pre><p>

   Initialise pour l'exécution d'un nœud du plan SampleScan.
   La fonction est appelée au démarrage de l'exécuteur.  Elle
   devrait effectuer toutes les initialisations nécessaires
   avant que le traitement ne puisse commencer. Le nœud
   <code class="structname">SampleScanState</code> a déjà été
   créé, mais son champ <code class="structfield">tsm_state</code>
   est NULL. La fonction peut allouer via palloc les
   données internes d'état nécessaires à la fonction
   d'échantillonnage, et enregistrer un pointeur dans
   <code class="literal">node-&gt;tsm_state</code>. Des informations à
   propos de la table à parcourir sont accessibles via d'autres
   champs du nœud <code class="structname">SampleScanState</code>
   (mais veuillez noter que le descripteur du parcours
   <code class="literal">node-&gt;ss.ss_currentScanDesc</code> n'est pas
   encore positionné à ce stade). <code class="literal">eflags</code>
   contient un ensemble de bits décrivant le mode opératoire de
   l'exécuteur pour ce nœud du plan.
  </p><p>
   Lorsque <code class="literal">(eflags &amp; EXEC_FLAG_EXPLAIN_ONLY)</code> est
   true, le parcours ne sera pas encore effectué. Dans ce cas, cette
   fonction devrait effectuer uniquement le minimum requis pour mettre dans
   un état valide le nœud pour la commande <code class="command">EXPLAIN</code>
   et la fonction <code class="function">EndSampleScan</code>.
  </p><p>
   Cette fonction est optionnelle (positionnez alors le pointeur sur
   NULL), auquel cas la fonction <code class="function">BeginSampleScan</code>
   doit effectuer toutes les initialisations nécessaires à la méthode
   d'échantillonnage.
  </p><p>
   </p><pre class="programlisting">
void
BeginSampleScan (SampleScanState *node,
                 Datum *params,
                 int nparams,
                 uint32 seed);
   </pre><p>

   Débute l'exécution d'un parcours d'échantillonnage.  Cette
   fonction est appelée juste avant la première tentative de
   récupération d'une ligne, et peut être appelée à nouveau si le
   parcours a besoin d'être relancé. Des informations sur la table à
   parcourir sont accessibles via les champs de la structure du nœud
   <code class="structname">SampleScanState</code> (mais notez que le descripteur
   du parcours <code class="literal">node-&gt;ss.ss_currentScanDesc</code> n'est pas
   encore positionné à ce stade). Le tableau <code class="literal">params</code>,
   de longueur <code class="literal">nparams</code>, contient les valeurs des
   paramètres indiqués dans la clause <code class="literal">TABLESAMPLE</code>. Ces
   paramètres seront en nombre et de types spécifiés par la méthode
   d'échantillonnage dans la liste <code class="literal">parameterTypes</code>, et
   ont été vérifiés comme n'étant pas null. <code class="literal">seed</code>&gt;
   contient une graine à usage de la méthode d'échantillonnage pour
   générer des nombres aléatoires ; il s'agit d'un hash dérivé
   de la valeur de la clause <code class="literal">REPEATABLE</code> si fournie,
   ou du résultat de la fonction <code class="literal">random()</code> dans le cas
   contraire.
  </p><p>
   Cette fonction peut ajuster les champs
   <code class="literal">node-&gt;use_bulkread</code>
   et <code class="literal">node-&gt;use_pagemode</code>. Si
   <code class="literal">node-&gt;use_bulkread</code> est true, ce qui est le cas
   par défaut, le parcours utilisera une stratégie d'accès aux tampons
   mémoires qui encourage le recyclage des tampons après usage. Il peut être
   raisonnable de mettre cette valeur à <code class="literal">false</code>
   si le parcours doit visiter seulement une petite fraction des pages
   de la table. Si <code class="literal">node-&gt;use_pagemode</code> est
   <code class="literal">true</code>, ce qui est la valeur par défaut, le parcours
   effectuera une vérification de la visibilité avec un unique passage
   pour l'ensemble des lignes composant chaque page visitée. Il peut
   être raisonnable de mettre cette valeur à <code class="literal">false</code>
   si le parcours doit sélectionner seulement une petite fraction des lignes de
   chaque page visitée. Ceci aura pour conséquence un nombre moindre
   de vérifications de visibilité effectuées, mais chacune sera plus
   coûteuse car elle demandera plus de verrouillages.
  </p><p>
   Si la méthode d'échantillonnage est marquée comme
   <code class="literal">repeatable_across_scans</code>, elle doit être capable de
   sélectionner le même ensemble de lignes lors d'un parcours relancé
   à nouveau comme elle l'a fait à l'origine, c'est-à-dire qu'un
   nouvel appel à la fonction <code class="function">BeginSampleScan</code> doit
   engendrer la sélection des mêmes lignes que précédemment (dans la
   mesure où les paramètres de la clause <code class="literal">TABLESAMPLE</code>
   et la graine ne changent pas).
  </p><p>
   </p><pre class="programlisting">
BlockNumber
NextSampleBlock (SampleScanState *node, BlockNumber nblocks);
   </pre><p>

   Renvoie le numéro du bloc de la page suivante à parcourir, ou
   <code class="literal">InvalidBlockNumber</code> si il n'y a plus de pages
   à parcourir.
  </p><p>
   Cette fonction peut être omise (mettez le pointeur à la valeur NULL),
   auquel cas le code du serveur effectuera un parcours séquentiel de
   l'ensemble de la relation. Un tel parcours peut utiliser un parcours
   synchronisé, aussi la méthode d'échantillonnage ne peut pas supposer
   que les pages de la relation sont visitées dans le même ordre à
   chaque parcours.
  </p><p>
   </p><pre class="programlisting">
OffsetNumber
NextSampleTuple (SampleScanState *node,
                 BlockNumber blockno,
                 OffsetNumber maxoffset);
   </pre><p>

   Renvoie le décalage de la ligne suivante à echantillonner sur la
   page spécifiée, ou <code class="literal">InvalidOffsetNumber</code> si il
   n'y a plus de lignes à échantillonner. <code class="literal">maxoffset</code>
   est le décalage le plus grand utilisé sur la page.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Il n'est pas explicitement indiqué à la fonction
    <code class="function">NextSampleTuple</code> les décalages dans l'intervalle
    <code class="literal">1 .. maxoffset</code> qui contiennent des lignes valides. Ce
    n'est normalement pas un problème dans la mesure où le code du serveur
    ignore les requêtes pour échantillonner des lignes manquantes ou non
    visibles ; ceci ne devrait pas entraîner de biais dans l'échantillon.
    Cependant, si nécessaire, la fonction peut utiliser
    <code class="literal">node-&gt;donetuples</code> pour examiner le nombre de lignes
    renvoyées valides et visibles.
   </p></div><div class="note"><h3 class="title">Note</h3><p>
    La fonction <code class="function">NextSampleTuple</code> ne doit
    <span class="emphasis"><em>pas</em></span> assumer que <code class="literal">blockno</code>
    est le même numéro de page que celui renvoyé par le plus récent
    appel à la fonction <code class="function">NextSampleBlock</code>. Le
    numéro a été renvoyé par un précédent appel à la fonction
    <code class="function">NextSampleBlock</code>, mais le code du serveur
    est autorisé à appeler <code class="function">NextSampleBlock</code>
    en amont du parcours des pages, pour rendre possible la
    récupération en avance. Il est acceptable d'assumer qu'une fois le
    parcours d'une page débuté, les appels successifs à la fonction
    <code class="function">NextSampleTuple</code> se réfèrent tous à la
    même page jusqu'à ce que <code class="literal">InvalidOffsetNumber</code>
    soit retourné.
   </p></div><p>
   </p><pre class="programlisting">
void
EndSampleScan (SampleScanState *node);
   </pre><p>

   Termine le parcours et libère les ressources. Il n'est normalement pas
   important de libérer la mémoire allouée via palloc, mais toutes les
   ressources visibles à l'extérieur doivent être nettoyées. Cette
   fonction peut être omise (positionnez le pointeur sur la valeur NULL)
   dans la plupart des cas où de telles ressources n'existent pas.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="tablesample-method.html" title="Chapitre 60. Écrire une méthode d&#x27;échantillonnage de table"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 60. Écrire une méthode d&#x27;échantillonnage de table</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tablesample-method.html" title="Chapitre 60. Écrire une méthode d&#x27;échantillonnage de table"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/tablesample-support-functions.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="custom-scan.html" title="Chapitre 61. Écrire un module de parcours personnalisé">Chapitre 61. Écrire un module de parcours personnalisé <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/tablesample-support-functions.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/tablesample-method.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
