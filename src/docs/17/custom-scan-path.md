---
title: "59.1. Créer des parcours de chemin personnalisés"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="custom-scan.html">Écrire un module de parcours personnalisé</a></span> » <span class="breadcrumb-node">Créer des parcours de chemin personnalisés</span><div class="supported-versions">Supported Versions: <a href="../18/custom-scan-path.html">18</a> / <strong>17</strong> / <a href="../16/custom-scan-path.html">16</a> / <a href="../15/custom-scan-path.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="custom-scan.html" title="Chapitre 59. Écrire un module de parcours personnalisé"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 59. Écrire un module de parcours personnalisé</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="custom-scan.html" title="Chapitre 59. Écrire un module de parcours personnalisé"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/custom-scan-path.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="custom-scan-plan.html" title="59.2. Créer des parcours de plans personnalisés">59.2. Créer des parcours de plans personnalisés <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 59\.1\. Créer des parcours de chemin personnalisés { id="CUSTOM-SCAN-PATH" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="custom-scan-path.html#CUSTOM-SCAN-PATH-CALLBACKS">59.1.1. Fonctions callbacks d'un parcours de chemin personnalisé</a></span></dt></dl></div><p>
   Un module de parcours personnalisé ajoutera habituellement des chemins pour
   une relation de base en mettant en place le hook suivant, qui est appelé
   après que le code de base ait généré tous les chemins d'accès possibles
   pour la relation (sauf les chemins Gather et Gather Merge, qui sont réalisés après cet
   appel pour qu'ils puissent utiliser les chemins partiels ajoutés par le
   hook :

   </p><pre class="programlisting">
typedef void (*set_rel_pathlist_hook_type) (PlannerInfo *root,
                                            RelOptInfo *rel,
                                            Index rti,
                                            RangeTblEntry *rte);
extern PGDLLIMPORT set_rel_pathlist_hook_type set_rel_pathlist_hook;
   </pre><p>
  </p><p>
   Bien que cette fonction puisse être utilisée pour examiner, modifier
   ou supprimer des chemins générés par le système de base, un
   module de parcours personnalisé se limitera généralement
   lui-même à générer des objets <code class="structname">CustomPath</code>
   et à les ajouter à <code class="literal">rel</code> en utilisant la fonction
   <code class="function">add_path</code> ou la fonction <code class="function">add_partial_path</code>
   si ce sont des chemins partiels. Le module de parcours personnalisé a
   la charge d'initialiser l'objet <code class="structname">CustomPath</code>,
   qui est déclaré comme suit :
   </p><pre class="programlisting">
typedef struct CustomPath
{
    Path      path;
    uint32    flags;
    List     *custom_paths;
    List     *custom_restrictinfo;
    List     *custom_private;
    const CustomPathMethods *methods;
} CustomPath;
   </pre><p>
  </p><p>
   <code class="structfield">path</code> doit être initialisé comme pour tous les
   autres chemins, y compris l'estimation du nombre de lignes, le coût de départ
   et le coût total, et l'ordre de tri fourni par ce chemin.
   <code class="structfield">flags</code> est un masque de bits, qui indique si le
   fournisseur de parcours peut accepter certaines fonctionnalités optionnelles.
   <code class="structfield">flags</code> devrait inclure
   <code class="literal">CUSTOMPATH_SUPPORT_BACKWARD_SCAN</code> si le chemin personnalisé
   supporte le parcours inverse et
   <code class="literal">CUSTOM_SUPPORT_MARK_RESTORE</code> si il peut supporter le
   marquage et la restauration, et
   <code class="literal">CUSTOMPATH_SUPPORT_PROJECTION</code> s'il peut réaliser
   projections. (Si <code class="literal">CUSTOMPATH_SUPPORT_PROJECTION</code> n'est pas
   configuré, le nœud de parcours se verra seulement demandé de produire
   le Vars de la relation parcourue ; alors que s'il est configuré, le
   nœud du parcours doit être capable d'évaluer les expressions scalaires
   sur ces Vars.) Une liste optionnelle <code class="structfield">custom_paths</code>
   est une liste de nœuds <code class="structname">Path</code> utilisés par ce nœud de
   chemin personnalisé ; ils seront transformés en nœuds
   <code class="structname">Plan</code> par le planificateur.
   Comme décrit ci-dessous, les chemins personnalisés peuvent aussi être créés
   pour les relations de jointure. Dans un tel cas,
   <code class="structfield">custom_restrictinfo</code> doit être utilisé pour
   enregistrer l'ensemble des clauses de jointure à appliquer à la jointure
   que le chemin personnalisé remplace. Sinon, il vaudra NULL.
   <code class="structfield">custom_private</code> peut être utilisé pour stocker les
   données privées du chemin personnalisé. Les données privées devraient être
   stockées dans une forme qui puisse être traitée par
   <code class="literal">nodeToString</code>, de telle manière que les routines de
   débogage qui essaient d'imprimer le chemin personnalisé fonctionnent comme
   prévu. <code class="structfield">methods</code> doit pointer vers un objet
   (généralement alloué statiquement) implémentant les méthodes obligatoires
   d'un chemin personnalisé, qui sont détaillées plus bas.
  </p><p>
   Un module de parcours personnalisé peut également fournir des
   chemins de jointure. De la même manière que pour les relations
   de base, un tel chemin doit produire la même sortie qui serait
   normalement produite par la jointure qu'il remplace. Pour réaliser
   ceci, le module de jointure devrait mettre en place le hook suivant,
   puis, à l'intérieur de cette fonction, créer un ou des chemins
   <code class="structname">CustomPath</code> pour la relation de jointure.
   </p><pre class="programlisting">
typedef void (*set_join_pathlist_hook_type) (PlannerInfo *root,
                                             RelOptInfo *joinrel,
                                             RelOptInfo *outerrel,
                                             RelOptInfo *innerrel,
                                             JoinType jointype,
                                             JoinPathExtraData *extra);
extern PGDLLIMPORT set_join_pathlist_hook_type set_join_pathlist_hook;
   </pre><p>

   Cette fonction sera appelée de manière répétée pour la même
   relation de jointure, avec différentes combinaisons de relations
   internes ou externes ; la fonction a la charge de minimiser la
   duplication des travaux.
  </p><p>
   Notez aussi que l'ensemble des clauses de jointure à appliquer à la
   jointure, passée en tant que <code class="literal">extra-&gt;restrictlist</code>,
   varie suivant la combinaison de relations interne et externe. Un
   chemin <code class="structname">CustomPath</code> généré pour
   <code class="literal">joinrel</code> doit contenir l'ensemble des clauses de jointure
   qu'il utiliser, qui sera utilisé par l'optimiseur pour convertir le
   chemin <code class="structname">CustomPath</code> en un plan, s'il est sélectionné
   par l'optimiseur comme meilleur plan pour <code class="literal">joinrel</code>.
  </p></div>

### 59\.1\.1\. Fonctions callbacks d'un parcours de chemin personnalisé { id="CUSTOM-SCAN-PATH-CALLBACKS" }

<div class="pgContent"><p>
    </p><pre class="programlisting">
Plan *(*PlanCustomPath) (PlannerInfo *root,
                         RelOptInfo *rel,
                         CustomPath *best_path,
                         List *tlist,
                         List *clauses,
                         List *custom_plans);
    </pre><p>
    Convertit un chemin personnalisé en un plan finalisé. La valeur de
    retour sera généralement un objet <code class="literal">CustomScan</code>,
    que la fonction callback doit allouer et initialiser. Voir <a class="xref" href="custom-scan-plan.html" title="59.2. Créer des parcours de plans personnalisés">Section 59.2</a> pour plus de détails.
   </p><p>
</p><pre class="programlisting">
List *(*ReparameterizeCustomPathByChild) (PlannerInfo *root,
                                          List *custom_private,
                                          RelOptInfo *child_rel);
</pre><p>
    Cette fonction callback est appelée lors de la conversion d'un chemin
    avec paramètres par le parent le plus haut de la relation enfant
    indiquée par <code class="literal">child_rel</code> pour qu'elle soit paramétrée
    par la relation enfant. La fonction callback est utilisée pour
    reparamétrer tout chemin ou traduire tout nœud d'expression
    sauvegardé dans le membre <code class="literal">custom_private</code> donné d'un
    <code class="structname">CustomPath</code>. La fonction callback pourrait
    utiliser <code class="literal">reparameterize_path_by_child</code>,
    <code class="literal">adjust_appendrel_attrs</code> ou
    <code class="literal">adjust_appendrel_attrs_multilevel</code> comme requis.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="custom-scan.html" title="Chapitre 59. Écrire un module de parcours personnalisé"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 59. Écrire un module de parcours personnalisé</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="custom-scan.html" title="Chapitre 59. Écrire un module de parcours personnalisé"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/custom-scan-path.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="custom-scan-plan.html" title="59.2. Créer des parcours de plans personnalisés">59.2. Créer des parcours de plans personnalisés <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/custom-scan-path.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/custom-scan.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
