<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>8.21. Pseudo-Types</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="datatype-pg-lsn.html" title="8.20. Type pg_lsn" /><link rel="next" href="functions.html" title="Chapitre 9. Fonctions et opérateurs" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Pseudo-Types</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datatype-pg-lsn.html" title="8.20. Type pg_lsn">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datatype.html" title="Chapitre 8. Types de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">8.20. Type <code class="type">pg_lsn</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 9. Fonctions et opérateurs</td></tr></table></div><div class="sect1" id="DATATYPE-PSEUDO"><div class="titlepage"><div><div><h2 class="title" style="clear: both">8.21. Pseudo-Types <a href="#DATATYPE-PSEUDO" class="id_link">#</a></h2></div></div></div><a id="id-1.5.7.29.2" class="indexterm"></a><a id="id-1.5.7.29.3" class="indexterm"></a><a id="id-1.5.7.29.4" class="indexterm"></a><a id="id-1.5.7.29.5" class="indexterm"></a><a id="id-1.5.7.29.6" class="indexterm"></a><a id="id-1.5.7.29.7" class="indexterm"></a><a id="id-1.5.7.29.8" class="indexterm"></a><a id="id-1.5.7.29.9" class="indexterm"></a><a id="id-1.5.7.29.10" class="indexterm"></a><a id="id-1.5.7.29.11" class="indexterm"></a><a id="id-1.5.7.29.12" class="indexterm"></a><a id="id-1.5.7.29.13" class="indexterm"></a><a id="id-1.5.7.29.14" class="indexterm"></a><a id="id-1.5.7.29.15" class="indexterm"></a><a id="id-1.5.7.29.16" class="indexterm"></a><a id="id-1.5.7.29.17" class="indexterm"></a><a id="id-1.5.7.29.18" class="indexterm"></a><a id="id-1.5.7.29.19" class="indexterm"></a><a id="id-1.5.7.29.20" class="indexterm"></a><a id="id-1.5.7.29.21" class="indexterm"></a><a id="id-1.5.7.29.22" class="indexterm"></a><a id="id-1.5.7.29.23" class="indexterm"></a><a id="id-1.5.7.29.24" class="indexterm"></a><a id="id-1.5.7.29.25" class="indexterm"></a><a id="id-1.5.7.29.26" class="indexterm"></a><a id="id-1.5.7.29.27" class="indexterm"></a><p>
    Le système de types de <span class="productname">PostgreSQL</span>
    contient un certain nombre de types à usage spécial qui sont
    collectivement appelés des <em class="firstterm">pseudo-types</em>. Un
    pseudo-type ne peut être utilisé comme type d'une colonne de table, mais peut
    l'être pour déclarer un argument de fonction ou un type
    de résultat. Tous les pseudo-types disponibles sont utiles dans des
    situations où une fonction ne se contente pas d'accepter et retourner
    des valeurs d'un type de données <acronym class="acronym">SQL</acronym> particulier. Le
    <a class="xref" href="datatype-pseudo.html#DATATYPE-PSEUDOTYPES-TABLE" title="Tableau 8.27. Pseudo-Types">Tableau 8.27</a> liste les différents pseudo-types.
   </p><div class="table" id="DATATYPE-PSEUDOTYPES-TABLE"><p class="title"><strong>Tableau 8.27. Pseudo-Types</strong></p><div class="table-contents"><table class="table" summary="Pseudo-Types" border="1"><colgroup><col /><col /></colgroup><thead><tr><th>Nom</th><th>Description</th></tr></thead><tbody><tr><td><code class="type">any</code></td><td>
         Indique qu'une fonction accepte tout type de données,
         quel qu'il soit.
        </td></tr><tr><td><code class="type">anyelement</code></td><td>Indique qu'une fonction accepte tout type de données
        (voir la <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="38.2.5. Types et fonctions polymorphes">Section 38.2.5</a>).</td></tr><tr><td><code class="type">anyarray</code></td><td>
         Indique qu'une fonction accepte tout type de tableau (voir la
         <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="38.2.5. Types et fonctions polymorphes">Section 38.2.5</a>).
        </td></tr><tr><td><code class="type">anynonarray</code></td><td>Indique que la fonction accepte tout type de données non-array
         (voir <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="38.2.5. Types et fonctions polymorphes">Section 38.2.5</a>).</td></tr><tr><td><code class="type">anyenum</code></td><td>Indique que la fonction accepte tout type de données enum
        (voir <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="38.2.5. Types et fonctions polymorphes">Section 38.2.5</a> et
        <a class="xref" href="datatype-enum.html" title="8.7. Types énumération">Section 8.7</a>).</td></tr><tr><td><code class="type">anyrange</code></td><td>Indique qu'une fonction accepte tout type de données intervalle
          (voir <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="38.2.5. Types et fonctions polymorphes">Section 38.2.5</a> et
          <a class="xref" href="rangetypes.html" title="8.17. Types intervalle de valeurs">Section 8.17</a>).</td></tr><tr><td><code class="type">anymultirange</code></td><td>Indique qu'une fonction accepte tout type de données intervalle
        multiple (voir <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="38.2.5. Types et fonctions polymorphes">Section 38.2.5</a> et
        <a class="xref" href="rangetypes.html" title="8.17. Types intervalle de valeurs">Section 8.17</a>).</td></tr><tr><td><code class="type">anycompatible</code></td><td>Indique qu'une fonction accepte tout type de données,
        avec une promotion automatique des arguments multiples vers un type de données commun
        (voir <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="38.2.5. Types et fonctions polymorphes">Section 38.2.5</a>).</td></tr><tr><td><code class="type">anycompatiblearray</code></td><td>Indique que la fonction accepte tout type de données tableau,
        avec une promotion automatique des arguments multiples vers un type de données commun
        (voir <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="38.2.5. Types et fonctions polymorphes">Section 38.2.5</a>).</td></tr><tr><td><code class="type">anycompatiblenonarray</code></td><td>Indique que la fonction accepte tout type de données autre que tableau,
        avec une promotion automatique des arguments multiples vers un type de données commun
        (voir <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="38.2.5. Types et fonctions polymorphes">Section 38.2.5</a>).</td></tr><tr><td><code class="type">anycompatiblerange</code></td><td>Indique qu'une fonction accepte tout type de données intervalle,
        avec une promotion automatique des arguments multiples vers un type de données commun
        (voir <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="38.2.5. Types et fonctions polymorphes">Section 38.2.5</a> et
        <a class="xref" href="rangetypes.html" title="8.17. Types intervalle de valeurs">Section 8.17</a>).</td></tr><tr><td><code class="type">anycompatiblemultirange</code></td><td>Indique qu'une fonction accepte tout type de données intervalle
        multiple, avec une promotion automatique des arguments multiples vers
        un type de données commun(voir <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="38.2.5. Types et fonctions polymorphes">Section 38.2.5</a> et <a class="xref" href="rangetypes.html" title="8.17. Types intervalle de valeurs">Section 8.17</a>).</td></tr><tr><td><code class="type">cstring</code></td><td>Indique qu'une fonction accepte ou retourne une chaîne de caractères
         C (terminée par un NULL).</td></tr><tr><td><code class="type">internal</code></td><td>Indique qu'une fonction accepte ou retourne un type de données
         interne du serveur de bases de données.</td></tr><tr><td><code class="type">language_handler</code></td><td>Une fonction d'appel de langage procédural est déclarée retourner
        un <code class="type">language_handler</code>.</td></tr><tr><td><code class="type">fdw_handler</code></td><td>Une fonction de gestion pour le wrapper de données distantes
        est déclarée retourner un <code class="type">fdw_handler</code>.</td></tr><tr><td><code class="type">table_am_handler</code></td><td>Un gestionnaire de méthode d'accès de table est déclaré comme retournant <code class="type">table_am_handler</code>.</td></tr><tr><td><code class="type">index_am_handler</code></td><td>Un gestionnaire pour une méthode d'accès d'index est déclaré
        renvoyer <code class="type">index_am_handler</code>.</td></tr><tr><td><code class="type">tsm_handler</code></td><td>Un gestionnaire de méthode d'échantillonnage est déclaré comme
         renvoyant le type <code class="type">tsm_handler</code>.</td></tr><tr><td><code class="type">record</code></td><td>Identifie une fonction qui prend ou retourne un type de ligne non spécifié.</td></tr><tr><td><code class="type">trigger</code></td><td>Une fonction trigger est déclarée comme retournant un type
         <code class="type">trigger</code>.</td></tr><tr><td><code class="type">event_trigger</code></td><td>Une fonction pour un trigger d'événement est déclarée comme
         renvoyant une donnée de type <code class="type">event_trigger</code>.</td></tr><tr><td><code class="type">pg_ddl_command</code></td><td>Identifie une représention de commandes DDL qui est disponible
         pour les triggers d'événement.</td></tr><tr><td><code class="type">void</code></td><td>Indique qu'une fonction ne retourne aucune valeur.</td></tr><tr><td><code class="type">unknown</code></td><td>Identifie un type non encore résolu, par exemple une chaîne de
            texte non décorée.</td></tr></tbody></table></div></div><br class="table-break" /><p>
    Les fonctions codées en C (incluses ou chargées dynamiquement)
    peuvent être déclarées comme acceptant ou retournant tout pseudo-type. Il est de
    la responsabilité de l'auteur de la fonction de s'assurer du bon comportement
    de la fonction lorsqu'un pseudo-type est utilisé comme type d'argument.
   </p><p>
    Les fonctions codées en langage procédural ne peuvent utiliser les
    pseudo-types que dans les limites imposées par l'implantation du langage.
    À ce jour, la plupart des langages procéduraux
    interdisent l'usage d'un pseudo-type comme argument et n'autorisent que
    <code class="type">void</code> et <code class="type">record</code> comme type de retour (plus
    <code class="type">trigger</code> ou <code class="type">event_trigger</code> lorsque la fonction est
    utilisée respectivement comme trigger ou triggers d'événement).
    Certains supportent également les fonctions polymorphes qui utilisent les
    pseudo-types polymorphes, qui sont décrits ci-dessus et discutés
    en détail dans <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="38.2.5. Types et fonctions polymorphes">Section 38.2.5</a>.
   </p><p>
    Le pseudo-type <code class="type">internal</code> sert à déclarer des fonctions qui
    ne sont appelées que par le système en interne,
    et non pas directement par une requête <acronym class="acronym">SQL</acronym>.
    Si une fonction accepte au minimum un argument de type <code class="type">internal</code>,
    alors elle ne peut être appelée depuis <acronym class="acronym">SQL</acronym>.
    Pour préserver la sécurité du type de cette restriction, il est important de
    suivre la règle de codage suivante : ne jamais créer de fonction qui retourne un
    <code class="type">internal</code> si elle n'accepte pas au moins un argument de type
    <code class="type">internal</code>.
   </p></div></div></body></html>