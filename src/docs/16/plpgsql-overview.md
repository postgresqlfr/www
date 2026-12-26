<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>43.1. Aperçu</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plpgsql.html" title="Chapitre 43. PL/pgSQL -- Langage de procédures SQL" /><link rel="next" href="plpgsql-structure.html" title="43.2. Structure de PL/pgSQL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpgsql.html"><span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Aperçu</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpgsql.html" title="Chapitre 43. PL/pgSQL  --  Langage de procédures SQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpgsql.html" title="Chapitre 43. PL/pgSQL  --  Langage de procédures SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpgsql-structure.html" title="43.2. Structure de PL/pgSQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 43. <span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 43.2. Structure de <span class="application">PL/pgSQL</span></td></tr></table></div><div class="sect1" id="PLPGSQL-OVERVIEW"><div class="titlepage"><div><div><h2 class="title" style="clear: both">43.1. Aperçu <a href="#PLPGSQL-OVERVIEW" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plpgsql-overview.html#PLPGSQL-ADVANTAGES">43.1.1. Avantages de l'utilisation de <span class="application">PL/pgSQL</span></a></span></dt><dt><span class="sect2"><a href="plpgsql-overview.html#PLPGSQL-ARGS-RESULTS">43.1.2. Arguments supportés et types de données résultats</a></span></dt></dl></div><p>
   <span class="application">PL/pgSQL</span> est un langage de procédures chargeable
   pour le système de bases de données <span class="productname">PostgreSQL</span>.
   Les objectifs de la conception de <span class="application">PL/pgSQL</span> ont été de
   créer un langage de procédures chargeable qui

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      est utilisé pour créer des fonctions, des procédures et triggers,
     </p></li><li class="listitem"><p>
      ajoute des structures de contrôle au langage <acronym class="acronym">SQL</acronym>,
     </p></li><li class="listitem"><p>
      permet d'effectuer des traitements complexes,
     </p></li><li class="listitem"><p>
      hérite de tous les types, fonctions, procédures et opérateurs définis par les
      utilisateurs,
     </p></li><li class="listitem"><p>
      est défini comme digne de confiance par le serveur,
     </p></li><li class="listitem"><p>
      est facile à utiliser.
     </p></li></ul></div><p>
  </p><p>
   Les fonctions <span class="application">PL/pgSQL</span> acceptent un nombre
   variable d'arguments en utilisant le marqueur <code class="literal">VARIADIC</code>.
   Cela fonctionne exactement de la même façon pour les fonctions SQL, comme
   indiqué dans <a class="xref" href="xfunc-sql.html#XFUNC-SQL-VARIADIC-FUNCTIONS" title="38.5.6. Fonctions SQL avec un nombre variables d'arguments">Section 38.5.6</a>.
  </p><p>
   Les fonctions écrites en <span class="application">PL/pgSQL</span> peuvent être
   utilisées partout où une fonction intégrée peut l'être.
   Par exemple, il est possible de créer des fonctions complexes de traitement
   conditionnel et, par la suite, de les utiliser pour définir des opérateurs
   ou de les utiliser dans des expressions d'index.
  </p><p>
   À partir de la version 9.0 de <span class="productname">PostgreSQL</span>,
   <span class="application">PL/pgSQL</span> est installé par défaut.
   Il reste toutefois un module chargeable et les administrateurs craignant
   pour la sécurité de leur instance pourront le retirer.
  </p><div class="sect2" id="PLPGSQL-ADVANTAGES"><div class="titlepage"><div><div><h3 class="title">43.1.1. Avantages de l'utilisation de <span class="application">PL/pgSQL</span> <a href="#PLPGSQL-ADVANTAGES" class="id_link">#</a></h3></div></div></div><p>
    <acronym class="acronym">SQL</acronym> est le langage que <span class="productname">PostgreSQL</span>
    et la plupart des autres bases de données relationnelles utilisent comme
    langage de requête. Il est portable et facile à apprendre, mais chaque
    expression <acronym class="acronym">SQL</acronym> doit être exécutée individuellement
    par le serveur de bases de données.
   </p><p>
    Cela signifie que votre application client doit envoyer chaque requête
    au serveur de bases de données, attendre que celui-ci la traite, recevoir
    et traiter les résultats, faire quelques calculs, et enfin envoyer d'autres requêtes
    au serveur. Tout ceci induit des communications interprocessus et induit aussi
    une surcharge du réseau si votre client est sur une machine différente
    du serveur de bases de données.
   </p><p>
    Grâce à <span class="application">PL/pgSQL</span> vous pouvez grouper un bloc
    de traitement et une série de requêtes <span class="emphasis"><em>au sein</em></span> du
    serveur de bases de données, et bénéficier ainsi de la puissance d'un
    langage de procédures, mais avec de gros gains en termes de communication
    client/serveur.
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>Les allers/retours entre le
      client et le serveur sont éliminés</p></li><li class="listitem"><p>Il n'est pas nécessaire de traiter ou transférer entre le
      client et le serveur les résultats intermédiaires dont le client n'a pas
      besoin</p></li><li class="listitem"><p>Les va-et-vient des analyses de requêtes peuvent être
      évités</p></li></ul></div><p>
    Ceci a pour conséquence une augmentation considérable des performances
    en comparaison à une application qui n'utilise pas les procédures stockées.
   </p><p>
    Ainsi, avec <span class="application">PL/pgSQL</span> vous pouvez utiliser tous les
    types de données, opérateurs et fonctions du SQL.
   </p></div><div class="sect2" id="PLPGSQL-ARGS-RESULTS"><div class="titlepage"><div><div><h3 class="title">43.1.2. Arguments supportés et types de données résultats <a href="#PLPGSQL-ARGS-RESULTS" class="id_link">#</a></h3></div></div></div><p>
    Les fonctions écrites en <span class="application">PL/pgSQL</span> peuvent accepter
    en argument n'importe quel type de données supporté par le serveur, et
    peuvent renvoyer un résultat de n'importe lequel de ces types. Elles peuvent
    aussi accepter ou renvoyer n'importe quel type composite (type ligne) spécifié
    par nom. Il est aussi possible de déclarer une fonction
    <span class="application">PL/pgSQL</span> renvoyant un type <code class="type">record</code>,
    ce qui signifie que n'importe quel type composé conviendra, ou comme
    renvoyant <code class="type">record</code> signifiant que le résultat est un type ligne
    dont les colonnes sont déterminées par spécification dans la requête
    appelante (voir la <a class="xref" href="queries-table-expressions.html#QUERIES-TABLEFUNCTIONS" title="7.2.1.4. Fonctions de table">Section 7.2.1.4</a>).
   </p><p>
    Les fonctions <span class="application">PL/pgSQL</span> acceptent en entrée et
    en sortie les types polymorphes décrit dans <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="38.2.5. Types et fonctions polymorphes">Section 38.2.5</a>, permettant ainsi que les types de
    données réels gérés par la fonction varient d'appel en appel. Des exemples
    sont disponibles sur <a class="xref" href="plpgsql-declarations.html#PLPGSQL-DECLARATION-PARAMETERS" title="43.3.1. Déclarer des paramètres de fonctions">Section 43.3.1</a>.
   </p><p>
    Les fonctions <span class="application">PL/pgSQL</span> peuvent aussi renvoyer
    un ensemble de lignes (ou une table) de n'importe lequel des types de
    données dont les fonctions peuvent renvoyer une instance unique. Ces
    fonctions génèrent leur sortie en exécutant <code class="literal">RETURN NEXT</code>
    pour chaque élément désiré de l'ensemble résultat ou en utilisant
    <code class="command">RETURN QUERY</code> pour afficher le résultat de l'évaluation
    d'une requête.
   </p><p>
    Enfin, une fonction <span class="application">PL/pgSQL</span> peut être déclarée
    comme renvoyant <code class="type">void</code> si elle n'a pas de valeur de retour
    utile. (Il est possible de l'écrire comme une procédure dans ce cas.)
   </p><p>
    Les fonctions <span class="application">PL/pgSQL</span> peuvent aussi être déclarées
    avec des paramètres en sortie à la place de la spécification explicite
    du code de retour. Ceci n'ajoute pas de fonctionnalité fondamentale au
    langage mais c'est un moyen agréable principalement pour renvoyer
    plusieurs valeurs.
    La notation <code class="literal">RETURNS TABLE</code> peut aussi être utilisé à la
    place de <code class="literal">RETURNS SETOF</code>.
   </p><p>
    Des exemples spécifiques apparaissent dans la
    <a class="xref" href="plpgsql-declarations.html#PLPGSQL-DECLARATION-PARAMETERS" title="43.3.1. Déclarer des paramètres de fonctions">Section 43.3.1</a> et la
    <a class="xref" href="plpgsql-control-structures.html#PLPGSQL-STATEMENTS-RETURNING" title="43.6.1. Retour d'une fonction">Section 43.6.1</a>.
   </p></div></div></div></body></html>