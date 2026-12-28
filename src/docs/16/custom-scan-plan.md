---
title: "61.2. Créer des parcours de plans personnalisés"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="custom-scan.html">Écrire un module de parcours personnalisé</a></span> » <span class="breadcrumb-node">Créer des parcours de plans personnalisés</span><div class="supported-versions">Supported Versions: <a href="../18/custom-scan-plan.html">18</a> / <a href="../17/custom-scan-plan.html">17</a> / <strong>16</strong> / <a href="../15/custom-scan-plan.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="custom-scan-path.html" title="61.1. Créer des parcours de chemin personnalisés"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 61.1. Créer des parcours de chemin personnalisés</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="custom-scan.html" title="Chapitre 61. Écrire un module de parcours personnalisé"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/custom-scan-plan.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="custom-scan-execution.html" title="61.3. Exécution de parcours personnalisés">61.3. Exécution de parcours personnalisés <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 61\.2\. Créer des parcours de plans personnalisés { id="CUSTOM-SCAN-PLAN" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="custom-scan-plan.html#CUSTOM-SCAN-PLAN-CALLBACKS">61.2.1. Fonctions callbacks d'un plan de parcours personnalisé</a></span></dt></dl></div><p>
   Un parcours personnalisé est représenté dans un arbre de plans
   finalisé en utilisant la structure suivante :
   </p><pre class="programlisting">
typedef struct CustomScan
{
    Scan      scan;
    uint32    flags;
    List     *custom_plans;
    List     *custom_exprs;
    List     *custom_private;
    List     *custom_scan_tlist;
    Bitmapset *custom_relids;
    const CustomScanMethods *methods;
} CustomScan;
   </pre><p>
  </p><p>
   <code class="structfield">scan</code> doit être initialisé
   comme pour tous les autres parcours, y compris le coût
   estimé, les listes cibles, les qualifications, et ainsi de
   suite. <code class="structfield">flags</code> est un masque de bits avec la
   même signification que dans <code class="structname">CustomPath</code>.
   <code class="structfield">custom_plans</code> peut
   être utilisé pour stocker des nœuds enfants de type
   <code class="structname">Plan</code>. <code class="structfield">custom_exprs</code>
   devrait être utilisé pour stocker des arbres d'expressions
   qui devront être corrigés par <code class="filename">setrefs.c</code>
   et <code class="filename">subselect.c</code>, tandis que
   <code class="structfield">custom_private</code> devrait être
   utilisé pour stocker d'autres données privées qui sont
   seulement utilisées par le module de parcours personnalisé
   lui-même. <code class="structfield">custom_scan_tlist</code> peut être
   à NIL lors du parcours d'une relation de base, indiquant que le
   parcours personnalisé renvoie des lignes parcourues qui correspondent
   au type des lignes de la relation de base. Dans le cas contraire,
   il s'agit d'une liste de cibles décrivant les lignes actuellement
   parcourues. <code class="structfield">custom_scan_tlist</code> devrait être
   fourni pour les jointures, et peut être fourni pour les parcours
   dont le module de parcours personnalisé peut calculer certaines
   expressions non variables. <code class="structfield">custom_relids</code>
   est positionné par le code du serveur sur l'ensemble des relations
   (index de l'ensemble des tables) que ce nœud de parcours gère ; sauf
   lorsque ce parcours remplace une jointure, il aura alors un seul
   membre. <code class="structfield">methods</code> doit pointer sur un objet
   (généralement alloué statiquement) implémentant les méthodes
   requises d'un parcours personnalisé, lesquelles sont détaillées
   ci-dessous.
  </p><p>
   Lorsqu'un <code class="structname">CustomScan</code> parcourt une simple
   relation, <code class="structfield">scan.scanrelid</code> doit être l'index
   dans l'ensemble des tables de la table à parcourir. Lorsqu'il
   remplace une jointure, <code class="structfield">scan.scanrelid</code>
   devrait être à zéro.
  </p><p>
   Les arbres de plan doivent pouvoir être dupliqués en utilisant
   la fonction <code class="function">copyObject</code>, aussi les données
   stockées dans les champs <span class="quote">« <span class="quote">custom</span> »</span> doivent consister
   en des nœuds que cette fonction peut gérer. De plus, les
   modules de parcours personnalisés ne peuvent pas substituer une
   structure plus large qui incorporerait une structure de type
   <code class="structname">CustomScan</code>, comme il est possible
   pour les structures <code class="structname">CustomPath</code> ou
   <code class="structname">CustomScanState</code>.
  </p></div>

### 61\.2\.1\. Fonctions callbacks d'un plan de parcours personnalisé { id="CUSTOM-SCAN-PLAN-CALLBACKS" }

<div class="pgContent"><p>
    </p><pre class="programlisting">
Node *(*CreateCustomScanState) (CustomScan *cscan);
    </pre><p>
    Alloue une structure <code class="structname">CustomScanState</code>
    pour ce <code class="structname">CustomScan</code>. L'allocation actuelle
    sera souvent plus grande que requis pour une structure ordinaire
    <code class="structname">CustomScanState</code> car beaucoup de modules
    voudront incorporer celui-ci comme le premier champ d'une structure
    plus large. La valeur renvoyée doit avoir la marque du nœud et le
    champ <code class="structfield">methods</code> positionnés correctement, les
    autres champs devraient être laissés à zéro à ce stade ; après que
    la fonction <code class="function">ExecInitCustomScan</code> ait effectué une
    initialisation basique, la fonction <code class="function">BeginCustomScan</code>
    sera appelée pour permettre au module de parcours personnalisé
    d'effectuer ce qu'il a besoin de faire.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="custom-scan-path.html" title="61.1. Créer des parcours de chemin personnalisés"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 61.1. Créer des parcours de chemin personnalisés</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="custom-scan.html" title="Chapitre 61. Écrire un module de parcours personnalisé"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/custom-scan-plan.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="custom-scan-execution.html" title="61.3. Exécution de parcours personnalisés">61.3. Exécution de parcours personnalisés <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/custom-scan-plan.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/custom-scan.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
