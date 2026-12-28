---
title: "61.3. Exécution de parcours personnalisés"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="custom-scan.html">Écrire un module de parcours personnalisé</a></span> » <span class="breadcrumb-node">Exécution de parcours personnalisés</span><div class="supported-versions">Supported Versions: <a href="../18/custom-scan-execution.html">18</a> / <a href="../17/custom-scan-execution.html">17</a> / <strong>16</strong> / <a href="../15/custom-scan-execution.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="custom-scan-plan.html" title="61.2. Créer des parcours de plans personnalisés"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 61.2. Créer des parcours de plans personnalisés</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="custom-scan.html" title="Chapitre 61. Écrire un module de parcours personnalisé"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/custom-scan-execution.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="geqo.html" title="Chapitre 62. Optimiseur génétique de requêtes
  (Genetic Query Optimizer)">Chapitre 62. Optimiseur génétique de requêtes
  (Genetic Query Optimizer) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 61\.3\. Exécution de parcours personnalisés { id="CUSTOM-SCAN-EXECUTION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="custom-scan-execution.html#CUSTOM-SCAN-EXECUTION-CALLBACKS">61.3.1. Fonction callbacks d'exécution d'un parcours personnalisé</a></span></dt></dl></div><p>
   Lorsqu'un <code class="structfield">CustomScan</code> est
   exécuté, l'état de son exécution est représenté par un
   <code class="structfield">CustomScanState</code>, qui est déclaré comme
   suit :
   </p><pre class="programlisting">
typedef struct CustomScanState
{
    ScanState ss;
    uint32    flags;
    const CustomExecMethods *methods;
} CustomScanState;
   </pre><p>
  </p><p>
   <code class="structfield">ss</code> est initialisé comme
   tous les autres états de parcours, sauf que si le
   parcours est pour une jointure plutôt qu'une relation,
   <code class="literal">ss.ss_currentRelation</code> est laissé à
   NULL. <code class="structfield">flags</code> est un masque de bits avec la
   même signification que dans <code class="structname">CustomPath</code> et
   <code class="structname">CustomScan</code>. <code class="structfield">methods</code>
   doit pointer vers un objet (généralement alloué statiquement)
   implémentant les méthodes requises d'un état de parcours
   personnalisé, qui sont détaillées ci-dessous. Typiquement, une
   structure <code class="structname">CustomScanState</code>, qui n'a pas
   besoin de supporter la fonction <code class="function">copyObject</code>,
   sera actuellement une structure plus grande incorporant la structure
   ci-dessus comme premier membre.
  </p></div>

### 61\.3\.1\. Fonction callbacks d'exécution d'un parcours personnalisé { id="CUSTOM-SCAN-EXECUTION-CALLBACKS" }

<div class="pgContent"><p>
    </p><pre class="programlisting">
void (*BeginCustomScan) (CustomScanState *node,
                         EState *estate,
                         int eflags);
    </pre><p>
    Complète l'initialisation de la structure
    <code class="structname">CustomScanState</code>. Les champs standards ont été
    initialisés par la fonction <code class="function">ExecInitCustomScan</code>,
    mais tous les champs privés devraient être initialisés ici.
   </p><p>
    </p><pre class="programlisting">
TupleTableSlot *(*ExecCustomScan) (CustomScanState *node);
    </pre><p>
    Récupère la ligne suivante du parcours. Si il
    existe des lignes restantes, la fonction devrait remplir
    <code class="literal">pg_ResultTupleSlot</code> avec la ligne suivante dans
    le sens actuel du parcours, puis renvoyer le slot de la ligne. Dans
    le cas contraire, <code class="literal">NULL</code> ou un slot vide devrait
    être renvoyé.
   </p><p>
    </p><pre class="programlisting">
void (*EndCustomScan) (CustomScanState *node);
    </pre><p>
    Nettoie les données privées associées avec le
    <code class="literal">CustomScanState</code>. Cette méthode est obligatoire,
    mais elle n'a pas besoin de faire quoi que ce soit si il n'y a
    pas de données associées ou des données qui seront nettoyées
    automatiquement.
   </p><p>
    </p><pre class="programlisting">
void (*ReScanCustomScan) (CustomScanState *node);
    </pre><p>
    Repositionne au début le parcours en cours et prépare à parcourir
    de nouveau la relation.
   </p><p>
    </p><pre class="programlisting">
void (*MarkPosCustomScan) (CustomScanState *node);
    </pre><p>
    Enregistre la position du parcours courant de telle manière
    qu'elle puisse être restaurée par la fonction callback
    <code class="function">RestrPosCustomScan</code>. Cette fonction callback
    est facultative, et n'a besoin d'être fournie que si le drapeau
    <code class="literal">CUSTOMPATH_SUPPORT_MARK_RESTORE</code> est positionné.
   </p><p>
    </p><pre class="programlisting">
void (*RestrPosCustomScan) (CustomScanState *node);
    </pre><p>
    Restaure la position précédente du parcours telle que sauvegardée
    par la fonction <code class="function">MarkPosCustomScan</code>. Cette
    fonction callback est facultative, et n'a besoin d'être fournie
    que si le drapeau <code class="literal">CUSTOMPATH_SUPPORT_MARK_RESTORE</code>
    est positionné.
   </p><p>
    </p><pre class="programlisting">
Size (*EstimateDSMCustomScan) (CustomScanState *node,
                               ParallelContext *pcxt);
    </pre><p>
    Estime la quantité de mémoire partagée dynamique qui sera requise pour
    l'opération parallèlisée. Elle pourrait être plus importante que la
    quantité réellement utilisée, mais elle ne doit pas être moindre. La
    valeur en retour est en octets. Cette fonction est optionnelle. Elle
    n'est nécessaire que si ce type de parcours supporte une exécution
    parallélisée.
   </p><p>
    </p><pre class="programlisting">
void (*InitializeDSMCustomScan) (CustomScanState *node,
                                 ParallelContext *pcxt,
                                 void *coordinate);
    </pre><p>
    Initialise la mémoire partagée dynamique requise pour une opération
    parallélisée. L'argument <code class="literal">coordinate</code> pointe vers une
    partie de la mémoire partagée de taille identique à la valeur en retour de
    <code class="function">EstimateDSMCustomScan</code>. Cette fonction est
    optionnelle. Elle n'est nécessaire que si ce type de parcours supporte une
    exécution parallélisée.
   </p><p>
    </p><pre class="programlisting">
void (*ReInitializeDSMCustomScan) (CustomScanState *node,
                                   ParallelContext *pcxt,
                                   void *coordinate);
    </pre><p>
    Ré-initialise la mémoire partagée dynamique requise pour des opérations
    parallélisées lorsque le nœud du plan pour le parcours personnalisé doit
    être réalisé de nouveau. Cette fonction est optionnelle et doit seulement
    être fournie si le fournisseur de ce parcours personnalisé supporte les
    exécutions parallélisées. La pratique recommandée est que cette fonction
    réinitialise seulement l'état partagé alors que la fonction
    <code class="function">ReScanCustomScan</code> réinitialise seulement l'état local.
    Actuellement, cette fonction sera appelée avant
    <code class="function">ReScanCustomScan</code> mais il est préférable de ne pas se
    fier à l'ordre des opérations.
   </p><p>
    </p><pre class="programlisting">
void (*InitializeWorkerCustomScan) (CustomScanState *node,
                                    shm_toc *toc,
                                    void *coordinate);
    </pre><p>
    Initialise un état local d'un processus en parallèle basé sur la
    configuration de l'état partagée dans le processus principal par
    <code class="literal">InitializeDSMCustomScan</code>. Cette fonction est
    optionnelle. Elle n'est nécessaire que si le fournisseur de ce parcours
    personnalisé supporte une exécution parallélisée.
   </p><p>
    </p><pre class="programlisting">
void (*ShutdownCustomScan) (CustomScanState *node);
    </pre><p>
    Libère les ressources quand il est anticipé que le nœud ne sera pas exécuté
    entièrement.  Cette fonction ne sera pas appelée dans tous les cas;
    parfois, <code class="literal">EndCustomScan</code> peut être appelée sans que cette
    ait été appelée avant.  Puisque le segment DSM utilisé par les requêtes
    parallèles est détruit juste après que ce callback soit appelé, les modules
    de parcours personnalisés qui désirent effectuer des actions avant que le
    segment DSM disparaissent devraient implémenter cette méthode.
   </p><p>
    </p><pre class="programlisting">
void (*ExplainCustomScan) (CustomScanState *node,
                           List *ancestors,
                           ExplainState *es);
    </pre><p>
    Envoie sur la sortie des informations additionnelles pour la commande
    <code class="command">EXPLAIN</code> d'un nœud du plan d'un parcours
    personnalisé. Cette fonction est facultative. Les données communes
    enregistrées dans la structure <code class="structname">ScanState</code>,
    tel que la liste des cibles et la relation parcourue, seront
    montrées même sans cette fonction callback, mais la fonction permet
    l'affichage d'états additionnels, privés.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="custom-scan-plan.html" title="61.2. Créer des parcours de plans personnalisés"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 61.2. Créer des parcours de plans personnalisés</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="custom-scan.html" title="Chapitre 61. Écrire un module de parcours personnalisé"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/custom-scan-execution.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="geqo.html" title="Chapitre 62. Optimiseur génétique de requêtes
  (Genetic Query Optimizer)">Chapitre 62. Optimiseur génétique de requêtes
  (Genetic Query Optimizer) <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/custom-scan-execution.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/custom-scan.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
