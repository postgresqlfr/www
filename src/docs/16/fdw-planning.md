<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>59.4. Planification de la requête avec un wrapper de données distantes</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="fdw-helpers.html" title="59.3. Fonctions d'aide pour les wrapper de données distantes" /><link rel="next" href="fdw-row-locking.html" title="59.5. Le verrouillage de ligne dans les wrappers de données distantes" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="fdwhandler.html">Écrire un wrapper de données distantes</a></span> » <span class="breadcrumb-node">Planification de la requête avec un wrapper de données distantes</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="fdw-helpers.html" title="59.3. Fonctions d'aide pour les wrapper de données distantes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="fdwhandler.html" title="Chapitre 59. Écrire un wrapper de données distantes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="fdw-row-locking.html" title="59.5. Le verrouillage de ligne dans les wrappers de données distantes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">59.3. Fonctions d'aide pour les wrapper de données distantes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 59.5. Le verrouillage de ligne dans les wrappers de données distantes</td></tr></table></div><div class="sect1" id="FDW-PLANNING"><div class="titlepage"><div><div><h2 class="title" style="clear: both">59.4. Planification de la requête avec un wrapper de données distantes <a href="#FDW-PLANNING" class="id_link">#</a></h2></div></div></div><p>
   Les fonctions d'appels d'un wrapper de données distantes, <code class="function">GetForeignRelSize</code>,
   <code class="function">GetForeignPaths</code>, <code class="function">GetForeignPlan</code>,
   <code class="function">PlanForeignModify</code>, <code class="function">GetForeignJoinPaths</code>,
   <code class="function">GetForeignUpperPaths</code> et <code class="function">PlanDirectModify</code>
   doivent s'intégrer au fonctionnement du planificateur de
   <span class="productname">PostgreSQL</span>. Voici quelques notes sur ce qu'elles
   doivent faire.
  </p><p>
   Les informations dans <code class="literal">root</code> et <code class="literal">baserel</code>
   peuvent être utilisées pour réduire la quantité d'informations qui doivent
   être récupérées sur la table distante (et donc réduire le coût)
   <code class="literal">baserel-&gt;baserestrictinfo</code> est tout particulièrement
   intéressant car il contient les qualificatifs de restriction (clauses
   <code class="literal">WHERE</code>) qui doivent être utilisées pour filtrer les lignes
   à récupérer. (Le wrapper lui-même n'est pas requis de respecter ces clauses
   car l'exécuteur du moteur peut les vérifier à sa place.)
   <code class="literal">baserel-&gt;reltargetlist</code> peut être utilisé pour
   déterminer les colonnes à récupérer ; mais notez qu'il liste seulement
   les colonnes qui doivent être émises par le nœud
   <code class="structname">ForeignScan</code>, et non pas les colonnes qui sont
   utilisées pour satisfaire l'évaluation des qualificatifs et non renvoyées
   par la requête.
  </p><p>
   Divers champs privés sont disponibles pour que les fonctions de planification
   du wrapper de données distantes conservent les informations. Habituellement,
   tout ce que vous stockez dans les champs privées doit avoir été alloué avec
   la fonction palloc, pour que l'espace soit récupéré à la fin de la
   planification.
  </p><p>
   <code class="literal">baserel-&gt;fdw_private</code> est un pointeur <code class="type">void</code>
   disponible pour que les fonctions de planification du wrapper y stockent
   des informations correspondant à la table distante spécifique. Le planificateur
   du moteur n'y touche pas sauf lors de son initialisation à NULL quand le
   nœud <code class="literal">RelOptInfo</code> est créé. Il est utile de passer des
   informations de <code class="function">GetForeignRelSize</code> à
   <code class="function">GetForeignPaths</code> et/ou <code class="function">GetForeignPaths</code>
   à <code class="function">GetForeignPlan</code>, évitant du coup un recalcul.
  </p><p>
   <code class="function">GetForeignPaths</code> peut identifier la signification de
   chemins d'accès différents pour enregistrer des informations privées dans
   le champ <code class="structfield">fdw_private</code> des nœuds
   <code class="structname">ForeignPath</code>. <code class="structfield">fdw_private</code>
   est déclaré comme un pointeur <code class="type">List</code> mais peut contenir réellement
   n'importe quoi car le planificateur du moteur n'y touche pas. Néanmoins, une
   bonne pratique est d'utiliser une représentation qui est affichable par
   <code class="function">nodeToString</code>, pour son utilisation avec le support du
   débogage disponible dans le processus.
  </p><p>
   <code class="function">GetForeignPlan</code> peut examiner le champ
   <code class="structfield">fdw_private</code> du nœud
   <code class="structname">ForeignPath</code>, et peut générer les listes
   <code class="structfield">fdw_exprs</code> et <code class="structfield">fdw_private</code>
   à placer dans le nœud de plan <code class="structname">ForeignScan</code>, où
   elles seront disponibles au moment de l'exécution. Les deux listes doivent
   être représentées sous une forme que <code class="function">copyObject</code> sait
   copier. La liste <code class="structfield">fdw_private</code> n'a pas d'autres
   restrictions et n'est pas interprétée par le processus moteur. La liste
   <code class="structfield">fdw_exprs</code>, si non NULL, devrait contenir
   les arbres d'expressions qui devront être exécutées. Ces arbres passeront
   par un post-traitement par le planificateur qui les rend complètement
   exécutables.
  </p><p>
   Dans <code class="function">GetForeignPlan</code>, habituellement, la liste cible
   fournie peut être copiée dans le nœud du plan tel quel. La liste
   <code class="literal">scan_clauses</code> fournie contient les mêmes clauses que
   <code class="literal">baserel-&gt;baserestrictinfo</code> mais ces clauses pourraient
   être ré-ordonnées pour une meilleure efficacité à l'exécution. Dans les cas
   simples, le wrapper peut seulement supprimer les nœuds
   <code class="structname">RestrictInfo</code> de la liste <code class="literal">scan_clauses</code> (en utilisant
   <code class="function">extract_actual_clauses</code>) et placer toutes les clauses
   dans la liste des qualificatifs du nœud. Cela signifie que toutes les clauses
   seront vérifiées par l'exécuteur au moment de l'exécution. Les wrappers les
   plus complexes peuvent être capables de vérifier certaines clauses en interne,
   auquel cas ces clauses peuvent être supprimées de la liste de qualificatifs
   du nœud du plan pour que le planificateur ne perde pas de temps à les
   vérifier de nouveau.
  </p><p>
   Comme exemple, le wrapper peut identifier certaines clauses de restriction
   de la forme <em class="replaceable"><code>variable_distante</code></em> <code class="literal">=</code>
   <em class="replaceable"><code>sous_expression</code></em>, qui, d'après lui, peut être
   exécuté sir le serveur distant en donnant la valeur évaluée localement de
   la <em class="replaceable"><code>sous_expression</code></em>. L'identification réelle d'une
   telle clause doit survenir lors de l'exécution de
   <code class="function">GetForeignPaths</code> car cela va affecter l'estimation ddu
   coût pour le chemin. Le champ <code class="structfield">fdw_private</code> du
   chemin pourrait probablement inclure un pointeur vers le nœud
   <code class="structname">RestrictInfo</code> de la clause identifiée. Puis,
   <code class="function">GetForeignPlan</code> pourrait supprimer cette clause de
   scan_clauses et ajouter la <em class="replaceable"><code>sous_expression</code></em> à
   <code class="structfield">fdw_exprs</code> pour s'assurer qu'elle soit convertie
   en une forme exécutable. Il pourrait aussi placer des informations de contrôle
   dans le champ <code class="structfield">fdw_private</code> du nœud pour dire aux
   fonctions d'exécution ce qu'il faudra faire au moment de l'exécution. La
   requête transmise au serveur distant va impliquer quelque chose comme
   <code class="literal">WHERE <em class="replaceable"><code>variable_distante</code></em> =
    $1</code>, avec la valeur du paramètre obtenu à l'exécution à partir de
   l'évaluation de l'arbre d'expression <code class="structfield">fdw_exprs</code>.
  </p><p>
   Toutes les clauses enlevées de la liste des qualificatifs
   du nœud du plan doivent être à la place ajoutées à
   <code class="literal">fdw_recheck_quals</code> ou vérifiées à nouveau par
   <code class="literal">RecheckForeignScan</code> pour permettre un
   fonctionnement correct au niveau d'isolation <code class="literal">READ
    COMMITED</code>. Lorsqu'une mise à jour concurrente survient
   pour une autre table concernée par la requête, l'exécuteur peut
   avoir besoin de vérifier que tous les qualificatifs originaux
   sont encore satisfaits pour la ligne, éventuellement avec un
   ensemble différent de valeurs pour les paramètres. L'utilisation
   de <code class="literal">fdw_recheck_quals</code> est typiquement plus
   facile que de mettre en place les vérifications à l'intérieur
   de <code class="literal">RecheckForeignScan</code>, mais cette méthode sera
   insuffisante lorsque des jointures externes ont été poussées, dans
   la mesure où les lignes jointes dans ce cas peuvent avoir certaines
   colonnes à NULL sans rejeter la ligne entièrement.
  </p><p>
   Un autre champ <code class="structname">ForeignScan</code> qui peut être
   rempli par les FDW est <code class="structfield">fdw_scan_tlist</code>,
   qui décrit les lignes renvoyées par le FDW pour ce nœud du
   plan. Pour les parcours simples de tables distantes, il peut être
   positionné à <code class="literal">NIL</code>, impliquant que les lignes
   renvoyées ont le type de ligne déclaré pour la table distante. Une
   valeur différente de <code class="symbol">NIL</code> doit être une liste cible (liste
   de <code class="structname">TargetEntry</code>) contenant des variables
   et/ou expressions représentant les colonnes renvoyées. Ceci peut
   être utilisé, par exemple, pour montrer que le FDW a omis certaines
   colonnes qu'il a noté comme non nécessaire à la requête. Aussi,
   si le FDW peut calculer des expressions utilisées par la requête
   de manière moins coûteuse que localement, il pourrait ajouter ces
   expressions à <code class="structfield">fdw_scan_tlist</code>. Notez que
   les plans de jointure (créés à partir des chemins construits par
   <code class="function">GetForeignJoinPaths</code>) doivent toujours fournir
   <code class="structfield">fdw_scand_tlist</code> pour décrire l'ensemble
   des colonnes qu'ils retourneront.
  </p><p>
   Le wrapper de données distantes devrait toujours construire au moins un
   chemin qui dépend seulement des clauses de restriction de la table. Dans
   les requêtes de jointure, il pourrait aussi choisir de construire des
   chemins qui dépendent des clauses de jointures. Par exemple,
   <em class="replaceable"><code>variable_distante</code></em> <code class="literal">=</code>
   <em class="replaceable"><code>variable_local</code></em>. De telles clauses ne se trouveront
   pas dans <code class="literal">baserel-&gt;baserestrictinfo</code> mais doivent être
   dans les listes de jointures des relations. Un chemin utilisant une telle
   clause est appelé un <span class="quote">« <span class="quote">parameterized path</span> »</span>. Il doit identifier
   les autres relations utilisées dans le(s) clause(s) de jointure
   sélectionnée(s) avec une valeur convenable pour
   <code class="literal">param_info</code> ; utilisez
   <code class="function">get_baserel_parampathinfo</code> pour calculer cette valeur.
   Dans <code class="function">GetForeignPlan</code>, la portion
   <em class="replaceable"><code>local_variable</code></em> de la clause de jointure pourra être
   ajoutée à <code class="structfield">fdw_exprs</code>, et ensuite à l'exécution, cela
   fonctionne de la même façon que pour une clause de restriction standard.
  </p><p>
   Si un FDW supporte les jointures distantes,
   <code class="function">GetForeignJoinPaths</code> devrait produire
   <code class="structname">ForeignPath</code> pour les jointures
   distantes potentielles essentiellement de la même manière que
   <code class="function">GetForeignPaths</code> le fait pour les tables
   de base. L'information à propos de la jointure envisagée
   peut être passée à <code class="function">GetForeignPlan</code>
   de la même manière que décrit ci-dessus. Cependant,
   <code class="structfield">baserestrictinfo</code> n'est pas applicable
   pour les tables d'une jointure ; à la place, les clauses de jointure
   applicables pour une jointure particulière sont passées à
   <code class="function">GetForeignJoinPaths</code> comme un paramètre séparé
   (<code class="literal">extra-&gt;restrictlist</code>).
  </p><p>
   Un FDW pourrait supporter en plus l'exécution direct de certaines actions
   d'un plan, qui sont au-dessus du niveau d'un parcours ou d'une jointure,
   comme par exemple un regroupement ou un agrégat. Pour proposer ce genre
   d'options, le FDW doit générer des chemins et les insérer dans la
   <em class="firstterm">relation de niveau supérieur</em> appropriée. Par
   exemple, un chemin représentant un agrégat distant doit être inséré dans
   la relation <code class="literal">UPPERREL_GROUP_AGG</code>, en utilisant
   <code class="function">add_path</code>. Ce chemin sera comparé suivant son coût et
   celui d'un agrégat local réalisé en lisant un chemin de parcours simple
   de la relation externe (notez qu'un tel chemin doit aussi être fourni...
   dans le cas contraire, une erreur est renvoyée lors de l'optimisation).
   Si le chemin de l'agrégat distant gagne (ce qui sera généralement le
   cas), il sera converti en un plan standard en appelant
   <code class="function">GetForeignPlan</code>. L'endroit recommendé pour générer de
   tels chemins est dans la fonction callback
   <code class="function">GetForeignUpperPaths</code>, qui est appelée pour chaque
   relation supérieure (autrement dit, chaque étape de traitement
   post-parcours/jointure) si toutes les relations de base de la requête
   viennent du même FDW.
  </p><p>
   <code class="function">PlanForeignModify</code> et les autres callbacks décrits
   dans <a class="xref" href="fdw-callbacks.html#FDW-CALLBACKS-UPDATE" title="59.2.4. Routines FDW pour la mise à jour des tables distantes">Section 59.2.4</a> sont conçus autour de la
   supposition que la relation externe sera parcourue de la façon standard
   et qu'ensuite, les mises à jour individuelles de lignes seront réalisées
   par un nœud local <code class="literal">ModifyTable</code>. Cette approche est
   nécessaire dans le cas général où une mise à jour nécessite de lire des
   tables locales ainsi que des tables externes. Néanmoins, si l'opération
   pouvoit être exécutée entièrement par le serveur distant, le FDW pourrait
   générer un plan représentant cela et l'insérer dans la relation de niveau
   supérieur <code class="literal">UPPERREL_FINAL</code>, où il serait comparé avec
   l'approche <code class="literal">ModifyTable</code>. Cette approche pourrait être
   utilisé pour implémenter un <code class="literal">SELECT FOR UPDATE</code> distant,
   plutôt que d'utiliser les callbacks de verrouillage de ligne décrits dans
   <a class="xref" href="fdw-callbacks.html#FDW-CALLBACKS-ROW-LOCKING" title="59.2.6. Routines FDW pour le verrouillage des lignes">Section 59.2.6</a>. Gardez à l'exprit qu'un
   chemin inséré dans <code class="literal">UPPERREL_FINAL</code> est responsable de
   l'implémentation de <span class="emphasis"><em>tout</em></span> le comportement de cette
   requête.
  </p><p>
   Lors de la planification d'un <code class="command">UPDATE</code> ou d'un
   <code class="command">DELETE</code>, <code class="function">PlanForeignModify</code>
   et <code class="function">PlanDirectModify</code> peuvent
   rechercher la structure <code class="structname">RelOptInfo</code> pour la table
   distante et utiliser la donnée
   <code class="literal">baserel-&gt;fdw_private</code> créée précédemment par les
   fonctions de planification de parcours. Néanmoins, pour un
   <code class="command">INSERT</code>, la table cible n'est pas parcourue, donc il
   n'existe aucun <code class="structname">RelOptInfo</code> pour elle.
   La structure <code class="structname">List</code> renvoyée par
   <code class="function">PlanForeignModify</code> a les mêmes restrictions que la liste
   <code class="structfield">fdw_private</code> d'un nœud de plan
   <code class="structname">ForeignScan</code>, c'est-à-dire qu'elle doit contenir
   seulement les structures que <code class="function">copyObject</code> sait copier.
  </p><p>
   Une commande <code class="command">INSERT</code> avec une clause <code class="literal">ON
    CONFLICT</code> ne supporte pas la spécification d'une
   cible de conflit, dans la mesure où les contraintes uniques
   ou les contraintes d'exclusion sur les tables distantes ne
   sont pas localement connues. Ceci entraîne également que
   <code class="literal">ON CONFLICT DO UPDATE</code> n'est pas supporté
   car la spécification est obligatoire ici.
  </p></div></div></body></html>