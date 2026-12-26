<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>53.39. pg_proc</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="catalog-pg-policy.html" title="53.38. pg_policy" /><link rel="next" href="catalog-pg-publication.html" title="53.40. pg_publication" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="catalogs.html">Catalogues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_proc</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="catalog-pg-policy.html" title="53.38. pg_policy">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="catalogs.html" title="Chapitre 53. Catalogues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="catalog-pg-publication.html" title="53.40. pg_publication">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">53.38. <code class="structname">pg_policy</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 53.40. <code class="structname">pg_publication</code></td></tr></table></div><div class="sect1" id="CATALOG-PG-PROC"><div class="titlepage"><div><div><h2 class="title" style="clear: both">53.39. <code class="structname">pg_proc</code> <a href="#CATALOG-PG-PROC" class="id_link">#</a></h2></div></div></div><a id="id-1.10.4.41.2" class="indexterm"></a><p>
   Le catalogue <code class="structname">pg_proc</code> enregistre des informations sur les
   fonctions, procédures, fonctions d'agrégat et fonctions de fenêtrage
   (connues sous le nom collectif de routines). Voir <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>, <a class="xref" href="sql-createprocedure.html" title="CREATE PROCEDURE"><span class="refentrytitle">CREATE PROCEDURE</span></a> et
   <a class="xref" href="xfunc.html" title="38.3. Fonctions utilisateur">Section 38.3</a> pour plus d'informations.
  </p><p>
   Si <code class="structfield">prokind</code> indique que l'enregistrement est pour
   une fonction d'agrégat, il devrait y avoir une ligne correspondante dans
   <a class="link" href="catalog-pg-aggregate.html" title="53.2. pg_aggregate"><code class="structfield">pg_aggregate</code></a>.
  </p><div class="table" id="id-1.10.4.41.5"><p class="title"><strong>Tableau 53.39. Colonnes de <code class="structname">pg_proc</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_proc" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">oid</code> <code class="type">oid</code>
       </p>
       <p>
        Identifiant de ligne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">proname</code> <code class="type">name</code>
       </p>
       <p>
        Nom de la fonction
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pronamespace</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-namespace.html" title="53.32. pg_namespace"><code class="structname">pg_namespace</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du schéma (<span class="foreignphrase"><em class="foreignphrase">namespace</em></span>) auquel
        appartient la fonction
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">proowner</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="53.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Propriétaire de la fonction
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">prolang</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-language.html" title="53.29. pg_language"><code class="structname">pg_language</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Langage de codage ou interface d'appel de la fonction
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">procost</code> <code class="type">float4</code>
       </p>
       <p>
        Coût d'exécution estimé (en unité de <a class="xref" href="runtime-config-query.html#GUC-CPU-OPERATOR-COST">cpu_operator_cost</a>) ; si
        <code class="structfield">proretset</code>, il s'agit d'un coût par
        ligne
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">prorows</code> <code class="type">float4</code>
       </p>
       <p>
        Nombre estimé de lignes de résultat (zéro si
        <code class="structfield">proretset</code> est faux)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">provariadic</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type des données des éléments du tableau de paramètres variadic,
        ou zéro si la fonction n'a pas de paramètres variadiques
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">prosupport</code> <code class="type">regproc</code>
        (référence <a class="link" href="catalog-pg-proc.html" title="53.39. pg_proc"><code class="structname">pg_proc</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Fonction optionnelle de support pour le planificateur
        (voir <a class="xref" href="xfunc-optimization.html" title="38.11. Informations d'optimisation de fonction">Section 38.11</a>), ou zéro sinon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">prokind</code> <code class="type">char</code>
       </p>
       <p>
        <code class="literal">f</code> pour une fonction normale,
        <code class="literal">p</code> pour une procédure, <code class="literal">a</code> pour une
        fonction d'agrégat ou <code class="literal">w</code> pour une fonction de
        fenêtrage
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">prosecdef</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, la fonction définit la sécurité (c'est une
        fonction <span class="quote">« <span class="quote">setuid</span> »</span>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">proleakproof</code> <code class="type">bool</code>
       </p>
       <p>
        Cette fonction n'a pas d'effets de bord. Aucune information sur les
        arguments n'est reportée sauf via la valeur de retour. Toute fonction
        qui pourrait renvoyer une erreur dépendant des valeurs de ses arguments
        n'est pas considérée sans fuite.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">proisstrict</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, la fonction retourne NULL si l'un de ses arguments est
        NULL. Dans ce cas, la fonction n'est en fait pas appelée du tout.
        Les fonctions qui ne sont pas <span class="quote">« <span class="quote">strictes</span> »</span> doivent
        traiter les paramètres NULL.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">proretset</code> <code class="type">bool</code>
       </p>
       <p>
        Si vrai, la fonction retourne un ensemble (c'est-à-dire des valeurs
        multiples du type défini)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">provolatile</code> <code class="type">char</code>
       </p>
       <p>
        Indique si le résultat de la fonction dépend uniquement de ses
        arguments ou s'il est affecté par des facteurs externes. Il vaut
        <code class="literal">i</code> pour les fonctions <span class="quote">« <span class="quote">immuables</span> »</span>, qui,
        pour un jeu de paramètres identique en entrée, donnent toujours le même
        résultat. Il vaut <code class="literal">s</code> pour les fonctions
        <span class="quote">« <span class="quote">stables</span> »</span>, dont le résultat (pour les mêmes paramètres en
        entrée) ne change pas au cours du parcours (de table). Il vaut
        <code class="literal">v</code> pour les fonctions <span class="quote">« <span class="quote">volatiles</span> »</span>, dont
        le résultat peut varier à tout instant. (<code class="literal">v</code> est
        également utilisé pour les fonctions qui ont des effets de bord, afin
        que les appels à ces fonctions ne soient pas optimisés.)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">proparallel</code> <code class="type">char</code>
       </p>
       <p>
        <code class="structfield">proparallel</code> indique si la fonction peut être
        utilisé en parallèle. Cette colonne vaut <code class="literal">s</code> pour les
        fonctions exécutables sans restriction en mode parallèle. Elle vaut
        <code class="literal">r</code> pour les fonctions pouvant être exécutées en
        parallèle mais leur exécution est restreinte au chef du groupe ;
        les processus de parallélisme en tâche de fond ne peuvent pas faire
        appel à ces fonctions. Elle vaut <code class="literal">u</code> pour les fonctions
        qui ne peuvent pas être exécutées en mode parallèle. La présence d'une
        telle fonction force une exécution non parallélisée.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pronargs</code> <code class="type">int2</code>
       </p>
       <p>
        Nombre d'arguments en entrée
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pronargdefaults</code> <code class="type">int2</code>
       </p>
       <p>
        Nombre d'arguments qui ont des valeurs par défaut
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">prorettype</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Type de données renvoyé
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">proargtypes</code> <code class="type">oidvector</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Un tableau contenant les types de données des arguments de la fonction.
        Ceci n'inclut que les arguments en entrée (dont les arguments
        <code class="literal">INOUT</code> et <code class="literal">VARIADIC</code>), et représente
        ainsi la signature d'appel de la fonction.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">proallargtypes</code> <code class="type">oid[]</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        Un tableau contenant les types de données des arguments de la fonction. Ceci
        inclut tous les arguments (y compris les arguments <code class="literal">OUT</code>
        et <code class="literal">INOUT</code>) ; néanmoins, si tous les arguments sont
        <code class="literal">IN</code>, ce champ est NULL. L'indice commence à 1 alors
        que, pour des raisons historiques, <code class="structfield">proargtypes</code>
        commence à 0.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">proargmodes</code> <code class="type">char[]</code>
       </p>
       <p>
        Un tableau contenant les modes des arguments de la fonction, codés avec
        <code class="literal">i</code> pour les arguments <code class="literal">IN</code>,
        <code class="literal">o</code> pour les arguments <code class="literal">OUT</code>,
        <code class="literal">b</code> pour les arguments <code class="literal">INOUT</code>,
        <code class="literal">v</code> pour les arguments <code class="literal">VARIADIC</code>,
        <code class="literal">t</code> pour les arguments <code class="literal">TABLE</code>.
        Si tous les arguments sont des arguments <code class="literal">IN</code>, ce
        champ est NULL.
        Les indices correspondent aux positions de
        <code class="structfield">proallargtypes</code>, et non à celles de
        <code class="structfield">proargtypes</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">proargnames</code> <code class="type">text[]</code>
       </p>
       <p>
        Un tableau contenant les noms des arguments de la fonction. Les arguments
        sans nom sont initialisés à des chaînes vides dans le tableau.
        Si aucun des arguments n'a de nom, ce champ est NULL.
        Les indices correspondent aux positions de
        <code class="structfield">proallargtypes</code>, et non à celles de
        <code class="structfield">proargtypes</code>.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">proargdefaults</code> <code class="type">pg_node_tree</code>
       </p>
       <p>
        Arbres d'expression (en représentation <code class="function">nodeToString()</code>)
        pour les valeurs par défaut. C'est une liste avec <code class="structfield">pronargdefaults</code>
        éléments, correspondant aux <em class="replaceable"><code>N</code></em> derniers arguments
        d'<span class="emphasis"><em>entrée</em></span> (c'est-à-dire, les <em class="replaceable"><code>N</code></em>
        dernières positions <code class="structfield">proargtypes</code>).
        Si aucun des arguments n'a de valeur par défaut, ce champ vaudra null.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">protrftypes</code> <code class="type">oid[]</code>
        (référence <a class="link" href="catalog-pg-type.html" title="53.64. pg_type"><code class="structname">pg_type</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        L'OID du type de données pour lequel les transformations s'appliquent.
        Un tableau de types de données argument/résultat pour lesquels
        appliquer les transformations (à partir de la clause
        <code class="literal">TRANSFORM</code> de la fonction). NULL sinon.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">prosrc</code> <code class="type">text</code>
       </p>
       <p>
        Ce champ indique au gestionnaire de fonctions la façon d'invoquer la
        fonction. Il peut s'agir du code source pour un langage interprété, d'un
        symbole de lien, d'un nom de fichier ou de toute autre chose, en
        fonction du langage ou de la convention d'appel.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">probin</code> <code class="type">text</code>
       </p>
       <p>
        Information supplémentaire sur la façon d'invoquer la fonction.
        Encore une fois, l'interprétation dépend du langage.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
       <code class="structfield">prosqlbody</code> <code class="type">pg_node_tree</code>
      </p>
      <p>
       Corps de fonction SQL pré-analysé. Ceci est utilisé pour les fonctions
       en langage SQL quand le corps est donné dans la notation du standard SQL
       plutôt que comme un litéral de chaîne. Il est NULL dans les autres cas.
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">proconfig</code> <code class="type">text[]</code>
       </p>
       <p>
        Configuration locale à la fonction pour les variables configurables
        à l'exécution
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">proacl</code> <code class="type">aclitem[]</code>
       </p>
       <p>
        Droits d'accès ; voir
        <a class="xref" href="ddl-priv.html" title="5.7. Droits">Section 5.7</a> pour plus de détails
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Pour les fonctions compilées, natives ou chargées dynamiquement,
   <code class="structfield">prosrc</code> contient le nom de la fonction en
   langage C(symbole de lien). Pour les fonctions en langage SQL,
   <code class="structfield">prosrc</code> contient le texte source de la fonction
   si elle est indiquée sous la forme d'une chaîne litérale ; mais si le
   corps de la fonction est indiquée dans le style du standard SQL,
   <code class="structfield">prosrc</code> est inutilisé (typiquement, une chaîne
   vide) et <code class="structfield">prosqlbody</code> contient la définition
   pré-analysée. Pour tous les autres types de langages,
   <code class="structfield">prosrc</code> contient le code source de la fonction.
   <code class="structfield">probin</code> est NULL, sauf pour les fonctions C
   chargées dynamiquement, pour lesquelles il donne le nom de fichier de la
   bibliothèque partagée qui contient la fonction.
  </p></div></div></body></html>