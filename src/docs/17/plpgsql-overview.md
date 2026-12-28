---
title: "41.1. Aperçu"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpgsql.html"><span class="application">PL/pgSQL</span>  --  Langage de procédures <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Aperçu</span><div class="supported-versions">Supported Versions: <a href="../18/plpgsql-overview.html">18</a> / <strong>17</strong> / <a href="../16/plpgsql-overview.html">16</a> / <a href="../15/plpgsql-overview.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 41. PL/pgSQL  --  Langage de procédures SQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/plpgsql-overview.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql-structure.html" title="41.2. Structure de PL/pgSQL">41.2. Structure de PL/pgSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 41\.1\. Aperçu { id="PLPGSQL-OVERVIEW" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plpgsql-overview.html#PLPGSQL-ADVANTAGES">41.1.1. Avantages de l'utilisation de <span class="application">PL/pgSQL</span></a></span></dt><dt><span class="sect2"><a href="plpgsql-overview.html#PLPGSQL-ARGS-RESULTS">41.1.2. Arguments supportés et types de données résultats</a></span></dt></dl></div><p>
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
   indiqué dans <a class="xref" href="xfunc-sql.html#XFUNC-SQL-VARIADIC-FUNCTIONS" title="36.5.6. Fonctions SQL avec un nombre variables d'arguments">Section 36.5.6</a>.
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
  </p></div>

### 41\.1\.1\. Avantages de l'utilisation de <span class="application">PL/pgSQL</span> { id="PLPGSQL-ADVANTAGES" }

<div class="pgContent"><p>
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
   </p></div>

### 41\.1\.2\. Arguments supportés et types de données résultats { id="PLPGSQL-ARGS-RESULTS" }

<div class="pgContent"><p>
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
    en sortie les types polymorphes décrit dans <a class="xref" href="extend-type-system.html#EXTEND-TYPES-POLYMORPHIC" title="36.2.5. Types et fonctions polymorphes">Section 36.2.5</a>, permettant ainsi que les types de
    données réels gérés par la fonction varient d'appel en appel. Des exemples
    sont disponibles sur <a class="xref" href="plpgsql-declarations.html#PLPGSQL-DECLARATION-PARAMETERS" title="41.3.1. Déclarer des paramètres de fonctions">Section 41.3.1</a>.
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
    <a class="xref" href="plpgsql-declarations.html#PLPGSQL-DECLARATION-PARAMETERS" title="41.3.1. Déclarer des paramètres de fonctions">Section 41.3.1</a> et la
    <a class="xref" href="plpgsql-control-structures.html#PLPGSQL-STATEMENTS-RETURNING" title="41.6.1. Retour d'une fonction">Section 41.6.1</a>.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 41. PL/pgSQL  --  Langage de procédures SQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plpgsql.html" title="Chapitre 41. PL/pgSQL  --  Langage de procédures SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/plpgsql-overview.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpgsql-structure.html" title="41.2. Structure de PL/pgSQL">41.2. Structure de PL/pgSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/plpgsql-overview.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plpgsql.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
