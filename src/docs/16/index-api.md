<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>64.1. Structure basique de l'API pour les index</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="indexam.html" title="Chapitre 64. Définition de l'interface des méthodes d'accès aux index" /><link rel="next" href="index-functions.html" title="64.2. Fonctions des méthodes d'accès aux index" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="indexam.html">Définition de l'interface des méthodes d'accès aux index</a></span> » <span class="breadcrumb-node">Structure basique de l'API pour les index</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="indexam.html" title="Chapitre 64. Définition de l'interface des méthodes d'accès aux index">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="indexam.html" title="Chapitre 64. Définition de l'interface des méthodes d'accès aux index">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="index-functions.html" title="64.2. Fonctions des méthodes d'accès aux index">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 64. Définition de l'interface des méthodes d'accès aux index </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 64.2. Fonctions des méthodes d'accès aux index</td></tr></table></div><div class="sect1" id="INDEX-API"><div class="titlepage"><div><div><h2 class="title" style="clear: both">64.1. Structure basique de l'API pour les index <a href="#INDEX-API" class="id_link">#</a></h2></div></div></div><p>
   Chaque méthode d'accès à un index est décrite par une ligne dans le
   catalogue système <a class="link" href="catalog-pg-am.html" title="53.3. pg_am"><code class="structname">pg_am</code></a>. Elle
   indique un nom et une <em class="firstterm">fonction gestionnaire</em>
   pour la méthode d'accès à l'index. Ces entrées peuvent être
   créées et supprimées en utilisant les commandes SQL <a class="xref" href="sql-create-access-method.html" title="CREATE ACCESS METHOD"><span class="refentrytitle">CREATE ACCESS METHOD</span></a> et <a class="xref" href="sql-drop-access-method.html" title="DROP ACCESS METHOD"><span class="refentrytitle">DROP ACCESS METHOD</span></a> respectivement.
  </p><p>
   Une fonction gestionnaire de méthode d'accès aux index doit être déclarée
   avec un seul argument de type <code class="type">internal</code> et en retour
   le pseudo-type <code class="type">index_am_handler</code>. L'argument est une
   valeur sans utilité sinon pour empêcher les fonctions
   gestionnaires d'être appelées directement à partir d'une commande SQL. Le
   résultat de la fonction doit être une structure, allouée avec palloc, de
   type <code class="structname">IndexAmRoutine</code>, et contenant tout ce que le code
   interne a besoin de savoir pour utiliser la méthode d'accès à l'index. La
   structure <code class="structname">IndexAmRoutine</code>, aussi appelée
   <em class="firstterm">API struct</em> de la méthode, inclut les champs spécifiant
   les propriétés fixes de la méthode d'accès, comme le support
   des index multi-colonnes. Plus important, elle contient les pointeurs vers
   les fonctions de la méthode d'accès, qui se chargent de tout le travail
   d'accès aux index. Ces fonctions de support sont de simples fonctions
   en C et ne sont ni visibles ni appelables au niveau SQL. Elles sont
   décrites dans <a class="xref" href="index-functions.html" title="64.2. Fonctions des méthodes d'accès aux index">Section 64.2</a>.
  </p><p>
   La structure <code class="structname">IndexAmRoutine</code> est définie ainsi :
   </p><pre class="programlisting">
typedef struct IndexAmRoutine
{
    NodeTag     type;

    /*
     * Nombre total de stratégies (opérateurs) par lesquels nous pouvons
     * traverser la méthode d'accès ou chercher dedans. Zéro si la méthode
     * n'a pas de jeu de stratégies fixé.
     */
    uint16      amstrategies;
    /* nombre total de fonctions support utilisées par cette méthode d'accès */
    uint16      amsupport;
    /* opclass options support function number or 0 */
    uint16      amoptsprocnum;
    /* la méthode supporte-t-elle un ORDER BY sur la colonne indexée ? */
    bool        amcanorder;
    /* la méthode supporte-t-elle un ORDER BY sur le résultat d'un opérateur appliqué à une colonne indexée ? */
    bool        amcanorderbyop;
    /* la méthode supporte-t-elle le parcours à rebours ? */
    bool        amcanbackward;
    /* la méthode supporte-t-elle les index UNIQUE ? */
    bool        amcanunique;
    /* la méthode supporte-t-elle les index multi-colonnes ? */
    bool        amcanmulticol;
    /* la méthode exige-t-elle un parcours pour une contrainte sur la première colonne de l'index ? */
    bool        amoptionalkey;
    /* la méthode gère-t-elle les qualificatifs ScalarArrayOpExpr ? */
    bool        amsearcharray;
    /* la méthode gère-elle les qualificatifs IS NULL/IS NOT NULL ? */
    bool        amsearchnulls;
    /* le type de la valeur dans l'index peut-elle différer du type de la colonne ? */
    bool        amstorage;
    /* un index de ce type peut-il être la cible de la commande CLUSTER ? */
    bool        amclusterable;
    /* la méthode gère-t-elle les verrous sur prédicat ? */
    bool        ampredlocks;
    /* la méthode gère-t-elle les parcours parallélisés ? */
    bool        amcanparallel;
    /* la méthode gère-t-elle les colonnes incluses avec la clause INCLUDE ? */
    bool        amcaninclude;
    /* does AM use maintenance_work_mem? */
    bool        amusemaintenanceworkmem;
    /* does AM summarize tuples, with at least all tuples in the block
     * summarized in one summary */
    bool        amsummarizing;
    /* OR of parallel vacuum flags */
    uint8       amparallelvacuumoptions;
    /* type de données stocké dans l'index, ou InvalidOid si variable */
    Oid         amkeytype;

    /* fonctions d'interfaçage */
    ambuild_function ambuild;
    ambuildempty_function ambuildempty;
    aminsert_function aminsert;
    ambulkdelete_function ambulkdelete;
    amvacuumcleanup_function amvacuumcleanup;
    amcanreturn_function amcanreturn;   /* peut être NULL */
    amcostestimate_function amcostestimate;
    amoptions_function amoptions;
    amproperty_function amproperty;     /* peut être NULL */
    ambuildphasename_function ambuildphasename;   /* peut être NULL */
    amvalidate_function amvalidate;
    amadjustmembers_function amadjustmembers; /* peut être NULL */
    ambeginscan_function ambeginscan;
    amrescan_function amrescan;
    amgettuple_function amgettuple;     /* peut être NULL */
    amgetbitmap_function amgetbitmap;   /* peut être NULL */
    amendscan_function amendscan;
    ammarkpos_function ammarkpos;       /* peut être NULL */
    amrestrpos_function amrestrpos;     /* peut être NULL */

    /* interface functions to support parallel index scans */
    amestimateparallelscan_function amestimateparallelscan;    /* can be NULL */
    aminitparallelscan_function aminitparallelscan;    /* can be NULL */
    amparallelrescan_function amparallelrescan;    /* can be NULL */
} IndexAmRoutine;
   </pre><p>
  </p><p>
   Pour être utile, une méthode d'accès à l'index doit aussi avoir une ou
   plusieurs <em class="firstterm">familles d'opérateurs</em> et <em class="firstterm">classes
    d'opérateurs</em> définies dans
   <a class="link" href="catalog-pg-opfamily.html" title="53.35. pg_opfamily"><code class="structname">pg_opfamily</code></a>,
   <a class="link" href="catalog-pg-opclass.html" title="53.33. pg_opclass"><code class="structname">pg_opclass</code></a>,
   <a class="link" href="catalog-pg-amop.html" title="53.4. pg_amop"><code class="structname">pg_amop</code></a> et
   <a class="link" href="catalog-pg-amproc.html" title="53.5. pg_amproc"><code class="structname">pg_amproc</code></a>.
   Ces entrées permettent au planificateur de déterminer les types
   de requêtes qui peuvent être utilisés avec les index de cette méthode d'accès.
   Les familles et classes d'opérateurs sont décrites dans <a class="xref" href="xindex.html" title="38.16. Interfacer des extensions d'index">Section 38.16</a>, qui est un élément requis pour comprendre ce chapitre.
  </p><p>
   Un index individuel est défini par une entrée dans
   <a class="link" href="catalog-pg-class.html" title="53.11. pg_class"><code class="structname">pg_class</code></a>
   en tant que relation physique, et une entrée dans
   <a class="link" href="catalog-pg-index.html" title="53.26. pg_index"><code class="structname">pg_index</code></a>
   affichant son contenu logique  --  c'est-à-dire ses colonnes
   et leur sémantique, telles que
   récupérées par les classes d'opérateurs associées. Les colonnes de
   l'index (valeurs clés) peuvent être de simples colonnes de la table
   sous-jacente ou des expressions des lignes. Habituellement,
   la méthode d'accès ne s'intéresse pas à la provenance
   des valeurs clés (elles lui arrivent toujours
   pré-calculées), mais plutôt aux informations de la classe
   d'opérateurs dans <code class="structname">pg_index</code>.
   On peut accéder aux entrées de ces deux
   catalogues via la structure de données
   <code class="structname">Relation</code> passée à toute opération sur l'index.
  </p><p>
   Certains champs de <code class="structname">IndexAmRoutine</code> ont des
   implications peu évidentes. Les besoins de <code class="structfield">amcanunique</code>
   sont discutés dans <a class="xref" href="index-unique-checks.html" title="64.5. Vérification de l'unicité par les index">Section 64.5</a>.
   L'option <code class="structfield">amcanmulticol</code> indique que la méthode
   d'accès supporte les index à clés multi-colonnes alors que
   <code class="structfield">amoptionalkey</code> autorise des parcours
   lorsqu'aucune restriction indexable n'est fournie pour la première colonne
   de l'index. Quand <code class="structfield">amcanmulticol</code> est faux,
   <code class="structfield">amoptionalkey</code> indique essentiellement que la méthode
   d'accès autorise les parcours complets de l'index sans clause de restriction.
   Les méthodes d'accès supportant les colonnes multiples
   <span class="emphasis"><em>doivent</em></span> supporter les parcours sans
   restriction sur une ou toutes les colonnes après la première ;
   néanmoins, elles peuvent imposer une restriction sur la
   première colonne de l'index, ce qui est signalé par
   <code class="structfield">amoptionalkey</code> à false .
   Une raison pour une méthode d'accès d'index d'initialiser
   <code class="structfield">amoptionalkey</code> à false est de ne pas indexer
   les valeurs NULL. Comme la plupart des opérateurs indexables
   sont stricts et ne peuvent donc pas renvoyer true pour des entrées NULL,
   à première vue on ne voudra pas stocker d'entrées pour les
   valeurs NULL : un parcours d'index ne peut de toute façon pas les
   retourner. Néanmoins, cette raison ne vaut pas pour un parcours d'index
   sans restriction pour une colonne d'index donnée. En pratique,
   cela signifie que les index avec <code class="structfield">amoptionalkey</code> à
   true doivent indexer les valeurs NULL, car le planificateur peut décider
   de les utiliser sans aucune clé de parcours. Une limite
   liée : une méthode d'accès qui supporte des colonnes
   multiples <span class="emphasis"><em>doit</em></span> supporter l'indexation des NULL dans
   les colonnes après la première, car le planificateur supposera l'index
   utilisable avec les requêtes ne restreignant pas ces colonnes. Par exemple,
   considérons un index sur (a,b) et une requête avec <code class="literal">WHERE a =
    4</code>. Le système supposera que l'index est utilisable pour
   les lignes où <code class="literal">a = 4</code>, ce qui est
   faux si l'index omet les lignes où <code class="literal">b</code> est NULL.
   Néanmoins, on peut omettre les lignes où la
   première colonne indexée est NULL. Du coup, une méthode d'accès d'index
   ne s'occupant pas des valeurs NULL peut aussi affecter
   <code class="structfield">amsearchnulls</code> à true, indiquant ainsi qu'elle
   supporte les clauses <code class="literal">IS NULL</code> et
   <code class="literal">IS NOT NULL</code> dans les conditions de recherche.
  </p><p>
   L'option <code class="structfield">amcaninclude</code> indique si la méthode
   d'accès supporte les colonnes <span class="quote">« <span class="quote">included</span> »</span>, c'est-à-dire qu'elle
   peut enregistrer (sans traiter) des colonnes supplémentaires en dehors des
   colonnes clés. En particulier, la combinaison de
   <code class="structfield">amcanmulticol</code>=<code class="literal">false</code> et de
   <code class="structfield">amcaninclude</code>=<code class="literal">true</code> est
   sensible : cela signifie qu'il peut seulement y avoir une colonne clé,
   mais qu'il peut y avoir une ou plusieurs colonnes inclues. De plus, les
   colonnes inclues doivent être autorisées à être configurées à NULL,
   indépendemment de <code class="structfield">amoptionalkey</code>.
  </p><p>
   L'option <code class="structfield">amsummarizing</code> indique si la méthode
   d'accès résume les lignes indexées avec une granularité de résumé au bloc.
   Les méthodes d'accès qui ne pointent pas vers les lignes individuelles, mais
   vers des ensembles de blocs (comme <acronym class="acronym">BRIN</acronym>) peuvent autoriser
   la réalisation de l'optimisation <acronym class="acronym">HOT</acronym>. Ceci ne s'applique
   pas aux attributs référencés dans les prédicats d'index, une mise à jour de
   ces attributs désactive à chaque fois <acronym class="acronym">HOT</acronym>.
  </p></div></div></body></html>