---
title: "59.1. Créer des parcours de chemin personnalisés"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="custom-scan.html">Écrire un module de parcours personnalisé</a></span> » <span class="breadcrumb-node">Créer des parcours de chemin personnalisés</span><div class="supported-versions">Supported Versions: <a href="../18/custom-scan-path.html">18</a> / <strong>17</strong> / <a href="../16/custom-scan-path.html">16</a> / <a href="../15/custom-scan-path.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="custom-scan.html" title="Chapitre 59. Écrire un module de parcours personnalisé">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="custom-scan.html" title="Chapitre 59. Écrire un module de parcours personnalisé">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="custom-scan-plan.html" title="59.2. Créer des parcours de plans personnalisés">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 59. Écrire un module de parcours personnalisé </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 59.2. Créer des parcours de plans personnalisés</td></tr></table></div></div>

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
   </p></div>
