---
title: "63.1. Structure basique de l'API pour les index"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="indexam.html">Définition de l'interface des méthodes d'accès aux index</a></span> » <span class="breadcrumb-node">Structure basique de l'API pour les index</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/index-api.html">17</a> / <a href="../16/index-api.html">16</a> / <a href="../15/index-api.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="indexam.html" title="Chapitre 63. Définition de l&#x27;interface des méthodes d&#x27;accès aux index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 63. Définition de l&#x27;interface des méthodes d&#x27;accès aux index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexam.html" title="Chapitre 63. Définition de l&#x27;interface des méthodes d&#x27;accès aux index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/index-api.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="index-functions.html" title="63.2. Fonctions des méthodes d&#x27;accès aux index">63.2. Fonctions des méthodes d&#x27;accès aux index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 63\.1\. Structure basique de l'API pour les index { id="INDEX-API" }

<div class="pgContent"><p>
   Chaque méthode d'accès à un index est décrite par une ligne dans le
   catalogue système <a class="link" href="catalog-pg-am.html" title="52.3. pg_am"><code class="structname">pg_am</code></a>. Elle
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
   décrites dans <a class="xref" href="index-functions.html" title="63.2. Fonctions des méthodes d'accès aux index">Section 63.2</a>.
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
    /* la méthode accepte-t-elle le hachage en utilisant l'API adéquate pour le hachage ? */
    bool        amcanhash;
    /* les opérateurs d'une famille ont-ils des sémantiques cohérentes sur l'égalité ? */
    bool        amconsistentequality;
    /* les opérateurs d'une famille ont-ils des sémantiques cohérentes sur le tri ? */
    bool        amconsistentordering;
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
    /* la méthode gère-t-elle la construction parallélisée ? */
    bool        amcanbuildparallel;
    /* la méthode gère-t-elle les colonnes incluses avec la clause INCLUDE ? */
    bool        amcaninclude;
    /* la méthode utilise-t-elle maintenance_work_mem? */
    bool        amusemaintenanceworkmem;
    /* la méthode résume-t-elle les lignes, avec au moins toutes les lignes du bloc résumé en une fois ? */
    bool        amsummarizing;
    /* drapeaux du VACUUM parallélisé combinés dans un OR */
    uint8       amparallelvacuumoptions;
    /* type de données stocké dans l'index, ou InvalidOid si variable */
    Oid         amkeytype;

    /* fonctions d'interfaçage */
    ambuild_function ambuild;
    ambuildempty_function ambuildempty;
    aminsert_function aminsert;
   aminsertcleanup_function aminsertcleanup;   /* peut être NULL */
    ambulkdelete_function ambulkdelete;
    amvacuumcleanup_function amvacuumcleanup;
    amcanreturn_function amcanreturn;   /* peut être NULL */
    amcostestimate_function amcostestimate;
    amgettreeheight_function amgettreeheight;   /* peut être NULL */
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

    /* fonctions d'interfaçage pour accepter les parcours d'index parallélisés */
    amestimateparallelscan_function amestimateparallelscan;    /* peut être NULL */
    aminitparallelscan_function aminitparallelscan;    /* peut être NULL */
    amparallelrescan_function amparallelrescan;    /* peut être NULL */

    /* fonctions d'interfaçage pour accepter la planification */
    amtranslate_strategy_function amtranslatestrategy;  /* peut être NULL */
    amtranslate_cmptype_function amtranslatecmptype;    /* peut être NULL */
} IndexAmRoutine;
   </pre><p>
  </p><p>
   Pour être utile, une méthode d'accès à l'index doit aussi avoir une ou
   plusieurs <em class="firstterm">familles d'opérateurs</em> et <em class="firstterm">classes
    d'opérateurs</em> définies dans
   <a class="link" href="catalog-pg-opfamily.html" title="52.35. pg_opfamily"><code class="structname">pg_opfamily</code></a>,
   <a class="link" href="catalog-pg-opclass.html" title="52.33. pg_opclass"><code class="structname">pg_opclass</code></a>,
   <a class="link" href="catalog-pg-amop.html" title="52.4. pg_amop"><code class="structname">pg_amop</code></a> et
   <a class="link" href="catalog-pg-amproc.html" title="52.5. pg_amproc"><code class="structname">pg_amproc</code></a>.
   Ces entrées permettent au planificateur de déterminer les types
   de requêtes qui peuvent être utilisés avec les index de cette méthode d'accès.
   Les familles et classes d'opérateurs sont décrites dans <a class="xref" href="xindex.html" title="36.16. Interfacer des extensions d'index">Section 36.16</a>, qui est un élément requis pour comprendre ce chapitre.
  </p><p>
   Un index individuel est défini par une entrée dans
   <a class="link" href="catalog-pg-class.html" title="52.11. pg_class"><code class="structname">pg_class</code></a>
   en tant que relation physique, et une entrée dans
   <a class="link" href="catalog-pg-index.html" title="52.26. pg_index"><code class="structname">pg_index</code></a>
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
   sont discutés dans <a class="xref" href="index-unique-checks.html" title="63.5. Vérification de l'unicité par les index">Section 63.5</a>.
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
   Une raison pour une méthode d'accès (<acronym class="acronym">AM</acronym>) d'index d'initialiser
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="indexam.html" title="Chapitre 63. Définition de l&#x27;interface des méthodes d&#x27;accès aux index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 63. Définition de l&#x27;interface des méthodes d&#x27;accès aux index</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="indexam.html" title="Chapitre 63. Définition de l&#x27;interface des méthodes d&#x27;accès aux index"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/index-api.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="index-functions.html" title="63.2. Fonctions des méthodes d&#x27;accès aux index">63.2. Fonctions des méthodes d&#x27;accès aux index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/index-api.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/indexam.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
