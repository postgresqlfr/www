---
title: "GRANT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">GRANT</span><div class="supported-versions">Supported Versions: <a href="../18/sql-grant.html">18</a> / <strong>17</strong> / <a href="../16/sql-grant.html">16</a> / <a href="../15/sql-grant.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-fetch.html" title="FETCH"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> FETCH</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-grant.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-importforeignschema.html" title="IMPORT FOREIGN SCHEMA">IMPORT FOREIGN SCHEMA <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-GRANT"></a><div class="titlepage"></div><a id="id-1.9.3.150.1" class="indexterm"></a></div>

## <span class="refentrytitle" id="SQL-GRANT-TITLE">GRANT</span>

<div class="pgContent"><p>GRANT — Définir les droits d'accès</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">GRANT { { SELECT | INSERT | UPDATE | DELETE | TRUNCATE | REFERENCES | TRIGGER | MAINTAIN }
    [, ...] | ALL [ PRIVILEGES ] }
    ON { [ TABLE ] <em class="replaceable"><code>nom_table</code></em> [, ...]
         | ALL TABLES IN SCHEMA <em class="replaceable"><code>nom_schéma</code></em> [, ...] }
    TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...] [ WITH GRANT OPTION ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

GRANT { { SELECT | INSERT | UPDATE | REFERENCES } ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] )
    [, ...] | ALL [ PRIVILEGES ] ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) }
    ON [ TABLE ] <em class="replaceable"><code>nom_table</code></em> [, ...]
    TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...] [ WITH GRANT OPTION ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

GRANT { { USAGE | SELECT | UPDATE }
    [, ...] | ALL [ PRIVILEGES ] }
    ON { SEQUENCE <em class="replaceable"><code>nom_séquence</code></em> [, ...]
         | ALL SEQUENCES IN SCHEMA <em class="replaceable"><code>nom_schéma</code></em> [, ...] }
    TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...] [ WITH GRANT OPTION ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

GRANT { { CREATE | CONNECT | TEMPORARY | TEMP } [, ...] | ALL [ PRIVILEGES ] }
    ON DATABASE <em class="replaceable"><code>nom_base</code></em> [, ...]
    TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...] [ WITH GRANT OPTION ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

GRANT { USAGE | ALL [ PRIVILEGES ] }
    ON DOMAIN <em class="replaceable"><code>nom_domaine</code></em> [, ...]
    TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...] [ WITH GRANT OPTION ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

GRANT { USAGE | ALL [ PRIVILEGES ] }
    ON FOREIGN DATA WRAPPER <em class="replaceable"><code>nom_fdw</code></em> [, ...]
    TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...] [ WITH GRANT OPTION ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

GRANT { USAGE | ALL [ PRIVILEGES ] }
    ON FOREIGN SERVER <em class="replaceable"><code>nom_serveur</code></em> [, ...]
    TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...] [ WITH GRANT OPTION ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

GRANT { EXECUTE | ALL [ PRIVILEGES ] }
    ON { { FUNCTION | PROCEDURE | ROUTINE } <em class="replaceable"><code>nom_routine</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] [, ...]
         | ALL { FUNCTIONS | PROCEDURES | ROUTINES } IN SCHEMA <em class="replaceable"><code>nom_schéma</code></em> [, ...] }
    TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...] [ WITH GRANT OPTION ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

GRANT { USAGE | ALL [ PRIVILEGES ] }
    ON LANGUAGE <em class="replaceable"><code>nom_lang</code></em> [, ...]
    TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...] [ WITH GRANT OPTION ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

GRANT { { SELECT | UPDATE } [, ...] | ALL [ PRIVILEGES ] }
    ON LARGE OBJECT <em class="replaceable"><code>loid</code></em> [, ...]
    TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...] [ WITH GRANT OPTION ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

GRANT { { SET | ALTER SYSTEM } [, ... ] | ALL [ PRIVILEGES ] }
    ON PARAMETER <em class="replaceable"><code>paramètre_configuration</code></em> [, ...]
    TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...] [ WITH GRANT OPTION ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

GRANT { { CREATE | USAGE } [, ...] | ALL [ PRIVILEGES ] }
    ON SCHEMA <em class="replaceable"><code>nom_schéma</code></em> [, ...]
    TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...] [ WITH GRANT OPTION ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

GRANT { CREATE | ALL [ PRIVILEGES ] }
    ON TABLESPACE <em class="replaceable"><code>tablespace_name</code></em> [, ...]
    TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...] [ WITH GRANT OPTION ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

GRANT { USAGE | ALL [ PRIVILEGES ] }
    ON TYPE <em class="replaceable"><code>nom_type</code></em> [, ...]
    TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...] [ WITH GRANT OPTION ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

GRANT <em class="replaceable"><code>nom_role</code></em> [, ...] TO <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ WITH { ADMIN | INHERIT | SET } { OPTION | TRUE | FALSE } ]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]

<span class="phrase">où <em class="replaceable"><code>spécification_rôle</code></em> peut valoir :</span>

    [ GROUP ] <em class="replaceable"><code>nom_rôle</code></em>
  | PUBLIC
  | CURRENT_ROLE
  | CURRENT_USER
  | SESSION_USER</pre></div>

## Description { id="SQL-GRANT-DESCRIPTION" }

<div class="pgContent"><p>
   La commande <code class="command">GRANT</code> a deux variantes basiques : la première
   donne des droits sur un objet de la base de données (table, colonne, vue,
   table distante, séquence, base de données, wrapper de données distantes, serveur distant,
   fonction, procédure, langage de procédure, « Large Object », paramètre
   de configuration, schéma, tablespace ou type), la seconde gère les appartenances à un rôle. Ces variantes sont
   assez similaires mais somme toute assez différentes pour être
   décrites séparément.
  </p></div>

### GRANT sur les objets de la base de données { id="SQL-GRANT-DESCRIPTION-OBJECTS" }

<div class="pgContent"><p>
    Cette variante de la commande <code class="command">GRANT</code> donne des droits
    spécifiques sur un objet de la base de données a un ou plusieurs rôles.
    Ces droits sont ajoutés à ceux déjà possédés, s'il y en a.
   </p><p>
    Le mot clé <code class="literal">PUBLIC</code> indique que les droits sont donnés à
    tous les rôles, y compris ceux créés ultérieurement.
    <code class="literal">PUBLIC</code> peut être vu comme un groupe implicitement
    défini qui inclut en permanence tous les rôles. Un rôle
    particulier dispose de la somme des droits qui lui sont acquis en propre, des droits
    de tout rôle dont il est membre et des droits donnés à <code class="literal">PUBLIC</code>.
   </p><p>
    Si <code class="literal">WITH GRANT OPTION</code> est précisé, celui qui reçoit le
    droit peut le transmettre à son tour (NDT : par la suite on parlera
    d'«  option de transmission de droit  », là où en
    anglais il est fait mention de «  grant options  »).
    Sans l'option GRANT, l'utilisateur ne peut pas le faire. Cette option ne
    peut pas être donnée à <code class="literal">PUBLIC</code>.
   </p><p>
    Si <code class="literal">GRANTED BY</code> est précisé, le donneur indiqué doit être
    l'utilisateur courant. Cette clause est actuellement présente dans cette
    forme pour la compatibilité SQL.
   </p><p>
    Il n'est pas nécessaire d'accorder des droits au propriétaire d'un objet
    (habituellement l'utilisateur qui l'a créé) car, par défaut, le
    propriétaire possède tous les
    droits. (Le propriétaire peut toutefois choisir de révoquer
    certains de ses propres droits.)
   </p><p>
    Le droit de supprimer un objet ou de modifier sa définition n'est pas
    configurable avec cette commande. Il est spécifique au propriétaire de
    l'objet. Ce droit ne peut ni être donné ni supprimé. Néanmoins, il est
    possible d'avoir le même effet en rendant un utilisateur membre du rôle
    qui possède cet object ou en le supprimant de ce rôle. Le propriétaire a
    aussi implicitement les options de transmission de droits pour l'objet.
   </p><p>
    Les droits possibles sont :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SELECT</code><br /></span><span class="term"><code class="literal">INSERT</code><br /></span><span class="term"><code class="literal">UPDATE</code><br /></span><span class="term"><code class="literal">DELETE</code><br /></span><span class="term"><code class="literal">TRUNCATE</code><br /></span><span class="term"><code class="literal">REFERENCES</code><br /></span><span class="term"><code class="literal">TRIGGER</code><br /></span><span class="term"><code class="literal">CREATE</code><br /></span><span class="term"><code class="literal">CONNECT</code><br /></span><span class="term"><code class="literal">TEMPORARY</code><br /></span><span class="term"><code class="literal">EXECUTE</code><br /></span><span class="term"><code class="literal">USAGE</code><br /></span><span class="term"><code class="literal">SET</code><br /></span><span class="term"><code class="literal">ALTER SYSTEM</code><br /></span><span class="term"><code class="literal">MAINTAIN</code></span></dt><dd><p>
       Types spécifiques de droits, comme définis dans <a class="xref" href="ddl-priv.html" title="5.8. Droits">Section 5.8</a>.
      </p></dd><dt><span class="term"><code class="literal">TEMP</code></span></dt><dd><p>
       Autre écriture de <code class="literal">TEMPORARY</code>.
      </p></dd><dt><span class="term"><code class="literal">ALL PRIVILEGES</code></span></dt><dd><p>
       Donner tous les droits disponibles pour ce type d'objet. Le mot-clé
       <code class="literal">PRIVILEGES</code> est optionnel dans
       <span class="productname">PostgreSQL</span>, bien qu'il soit requis en SQL.
      </p></dd></dl></div><p>
  </p><p>
   La syntaxe <code class="literal">FUNCTION</code> fonctionne pour les fonctions
   simples, les fonctions d'agrégat, et les fonctions de fenêtrage, mais pas
   pour les procédures ; utilisez <code class="literal">PROCEDURE</code> pour ces
   dernières. Vous pouvez aussi utiliser <code class="literal">ROUTINE</code> pour faire
   référence à une fonction simple, une fonction d'agrégat, une fonction de
   fenêtrage ou une procédure.
  </p><p>
   Il existe aussi une option pour donner les droits sur tous les objets de
   même type dans un ou plusieurs schémas. Cette fonctionnalité est
   actuellement supportée par les tables, séquences, fonctions et procédures.
   <code class="literal">ALL TABLES</code> affecte aussi les vues et les tables
   externes, tout comme la commande <code class="command">GRANT</code> de cet objet.
   <code class="literal">ALL FUNCTIONS</code> affecte aussi les fonctions d'agrégat et
   les fonctions de fenêtrage, mais pas les procédures, encore une fois tout
   comme la commande <code class="command">GRANT</code> spécifique à l'objet. Utilisez
   <code class="literal">ALL ROUTINES</code> pour inclure les procédures.
   </p></div>

### GRANT sur les rôles { id="SQL-GRANT-DESCRIPTION-ROLES" }

<div class="pgContent"><p>
    Cette variante de la commande <code class="command">GRANT</code> définit
    l'appartenance d'un (ou plusieurs) rôle(s) à un autre et la modification des
    options d'appartenance <code class="literal">SET</code>, <code class="literal">INHERIT</code> et
    <code class="literal">ADMIN</code> ; voir <a class="xref" href="role-membership.html" title="21.3. Appartenance d'un rôle">Section 21.3</a> pour
    les détails. L'appartenance à un rôle est importante parce qu'elle autorise
    potentiellement l'accès à des droits donnés par un rôle à chacun de ses
    membres, et ainsi que, potentiellement, la capacité de réaliser des
    changements au rôle lui-même. Néanmoins, les droits réellement conférés
    dépendent des options associées lors du don. Pour modifier les options d'une
    appartenance existante, indiquez simplement l'appartenance avec des valeurs
    d'option mises à jour.
   </p><p>
    Chacune des options décrites ci-dessous peut être configurées soit à
    <code class="literal">TRUE</code> soit à <code class="literal">FALSE</code>. Le mot-clé
    <code class="literal">OPTION</code> est accepté comme synonyme pour
    <code class="literal">TRUE</code>, donc <code class="literal">WITH ADMIN OPTION</code>
    est un synonyme pour <code class="literal">WITH ADMIN TRUE</code>. Lors de la
    modification d'une appartenance existante, l'omission d'une option
    résulte en la conservation de la valeur actuelle.
   </p><p>
    L'option <code class="literal">ADMIN</code> autorise le membre à octroyer
    l'appartenance à d'autres rôles, et la révoquer. Sans cette option, les
    utilisateurs ordinaires ne peuvent pas le faire. Un rôle ne dispose pas de
    l'option <code class="literal">WITH ADMIN OPTION</code> sur lui-même. Les
    superutilisateurs de la base peuvent donner ou révoquer l'appartenance à un
    rôle pour toute personne. Cette option est à <code class="literal">FALSE</code> par
    défaut.
   </p><p>
    L'option <code class="literal">INHERIT</code> contrôle le statut d'héritage du nouveau
    membre ; voir <a class="xref" href="role-membership.html" title="21.3. Appartenance d'un rôle">Section 21.3</a> pour les détails sur
    l'héritage. Si elle est configurée à <code class="literal">TRUE</code>, elle fait que
    le nouveau membre hérite du rôle donné. Si elle est configurée à
    <code class="literal">FALSE</code>, le nouveau membre n'hérite pas. Sans indication
    lors de la création d'une nouvelle appartenance de rôle, le défaut est la
    valeur de l'attribut d'héritage du nouveau membre.
   </p><p>
    L'option <code class="literal">SET</code>, si elle est configurée à
    <code class="literal">TRUE</code>, permet au membre de changer vers le rôle donné en
    utilisant l'instruction <a class="link" href="sql-set-role.html" title="SET ROLE"><code class="command">SET
    ROLE</code></a>. Si un rôle est un membre indirect d'un autre rôle, il
    peut utiliser <code class="literal">SET ROLE</code> seulement s'il existe une chaîne
    de dons pour lesquels chacun est configuré à <code class="literal">SET TRUE</code>.
    Cette option vaut <code class="literal">TRUE</code> par défaut.
   </p><p>
    Pour créer un objet appartenant à un autre rôle ou pour donner la
    propriété d'un objet existant à un autre rôle, vous devez avoir la
    possibilité d'utiliser <code class="literal">SET ROLE</code> sur ce rôle ;
    sinon les commandes comme <code class="literal">ALTER
    ... OWNER TO</code> ou <code class="literal">CREATE DATABASE ... OWNER</code>
    échoueront. Néanmoins, un utilisateur qui hérite des droits d'un rôle
    mais n'a pas la capacité d'utiliser <code class="literal">SET ROLE</code> vers ce rôle
    pourrait être capable d'obtenir les accès complet au rôle en manipulant des
    objets existants appartenant à ce rôle (par exemple, ils pourraient
    redéfinir une fonction existante pour qu'elle se comportent comme un cheval
    de Troie). De ce fait, si les droits d'un rôle peuvent être hérités mais ne
    doivent pas être accessibles via <code class="literal">SET ROLE</code>, il ne doit pas
    être propriétaire d'objets SQL.
   </p><p>
    Si <code class="literal">GRANTED BY</code> est utilisé, l'ajout du droit est enregistré
    comme étant fait avec le rôle indiqué. Un utilisateur peut seulement
    attribuer un droit à un autre rôle s'ils possèdent les droits de ce rôle.
    Le rôle enregistré comme donneur doit avoir <code class="literal">ADMIN OPTION</code>
    sur le rôle cible, sauf s'il s'agit du superutilisateur initial. Quand un
    droit est enregistré comme ayant un donneur autre que le superutilisateur
    original, il dépend du donneur qui doit posséder <code class="literal">ADMIN
    OPTION</code> sur le rôle ; donc, si <code class="literal">ADMIN OPTION</code>
    est supprimé, les droits dépendants doivent être supprimés en même temps.
   </p><p>
    Contrairement au cas avec les droits, l'appartenance à un rôle ne peut pas
    être donné à <code class="literal">PUBLIC</code>. Notez aussi que ce format de la
    commande n'autorise pas le mot <code class="literal">GROUP</code> dans <em class="replaceable"><code>spécification_rôle</code></em>.
   </p></div>

## Notes { id="SQL-GRANT-NOTES" }

<div class="pgContent"><p>
   La commande <a class="link" href="sql-revoke.html" title="REVOKE"><code class="command">REVOKE</code></a>
   est utilisée pour retirer les droits d'accès.
  </p><p>
   Depuis <span class="productname">PostgreSQL</span> 8.1, le concept des
   utilisateurs et des groupes a été unifié en un seul type d'entité appelé
   rôle. Il n'est donc plus nécessaire d'utiliser le mot clé
   <code class="literal">GROUP</code> pour indiquer si le bénéficiaire est un
   utilisateur ou un groupe. <code class="literal">GROUP</code> est toujours autorisé
   dans cette commande mais est ignoré.
  </p><p>
   Un utilisateur peut exécuter des <code class="command">SELECT</code>,
   <code class="command">INSERT</code>, etc. sur une colonne si il a le privilège soit sur
   cette colonne spécifique, soit sur la table entière. Donner un privilège de
   table puis le révoquer pour une colonne ne fera pas ce que vous pourriez
   espérer : l'autorisation au niveau de la table n'est pas affectée par
   une opération au niveau de la colonne.
  </p><p>
   Quand un utilisateur, non propriétaire d'un objet, essaie d'octroyer des
   droits sur cet objet, la commande échoue si l'utilisateur
   n'a aucun droit sur l'objet. Tant que des privilèges existent, la commande
   s'exécute, mais n'octroie que les droits pour lesquels l'utilisateur dispose
   de l'option de transmission.
   Les formes <code class="command">GRANT ALL PRIVILEGES</code> engendrent un message d'avertissement
   si aucune option de transmission de droit n'est détenue, tandis que les autres formes
   n'engendrent un message que lorsque les options de transmission du privilège concerné
   par la commande ne sont pas détenues. (Cela s'applique aussi au
   propriétaire de l'objet, mais comme on considère toujours que ce dernier détient
   toutes les options de transmission, le problème ne se pose jamais.)
  </p><p>
   Les superutilisateurs de la base de données
   peuvent accéder à tous les objets sans tenir compte des droits qui les régissent.
   Cela est comparable aux droits de <code class="literal">root</code> sur un système
   Unix. Comme avec <code class="literal">root</code>, il est déconseillé d'opérer en tant que
   superutilisateur, sauf en cas d'impérieuse nécessité.
  </p><p>
   Si un superutilisateur lance une commande <code class="command">GRANT</code> ou
   <code class="command">REVOKE</code>, tout se passe comme si la commande était exécutée
   par le propriétaire de l'objet concerné. Les droits octroyés par
   cette commande semblent ainsi l'avoir été par le propriétaire de l'objet.
   (L'appartenance à rôle, elle, semble être donnée par le superutilisateur
   original.)
  </p><p>
   <code class="command">GRANT</code> et <code class="command">REVOKE</code> peuvent aussi être
   exécutées par un rôle qui n'est pas le propriétaire de l'objet considéré,
   mais est membre du rôle propriétaire de l'objet, ou membre du rôle
   titulaire du privilège <code class="literal">WITH GRANT OPTION</code> sur cet objet.
   Dans ce cas, les droits sont enregistrés comme donnés par le rôle
   propriétaire de l'objet ou titulaire du privilège <code class="literal">WITH GRANT
    OPTION</code>. Par exemple, si la table <code class="literal">t1</code> appartient
   au rôle <code class="literal">g1</code>, dont le rôle <code class="literal">u1</code> est
   membre, alors <code class="literal">u1</code> peut donner les droits sur
   <code class="literal">t1</code> à <code class="literal">u2</code>, mais ces droits apparaissent
   octroyés directement par <code class="literal">g1</code>. Tout autre membre du rôle
   <code class="literal">g1</code> peut les révoquer par la suite.
  </p><p>
   Si le rôle qui exécute <code class="command">GRANT</code> détient, de manière indirecte,
   les droits souhaités à travers plus d'un niveau d'appartenance, il est difficile
   de prévoir le rôle reconnu comme fournisseur du privilège. Dans de tels cas,
   le meilleur moyen d'utiliser <code class="command">SET ROLE</code> est de devenir le rôle
   qui doit octroyer les droits.
  </p><p>
   Donner un droit sur une table n'étend pas automatiquement les droits
   sur les séquences utilisées par cette table, ceci incluant les
   séquences liées par des colonnes de type <code class="type">SERIAL</code>. Les droits
   sur les séquences doivent être donnés séparément.
  </p><p>
   Voir <a class="xref" href="ddl-priv.html" title="5.8. Droits">Section 5.8</a> pour plus d'informations sur les types de
   droit spécifiques, ainsi que sur la façon d'inspecter les droits sur les
   objets.
  </p></div>

## Exemples { id="SQL-GRANT-EXAMPLES" }

<div class="pgContent"><p>
   Donner le droit d'insertion à tous les utilisateurs sur la table
   <code class="literal">films</code> :

   </p></div>

```sql
GRANT INSERT ON films TO PUBLIC;
  
```

<div class="pgContent"><p>
 </p><p>
  Donner tous les droits possibles à l'utilisateur <code class="literal">manuel</code> sur la vue
  <code class="literal">genres</code> :

  </p></div>

```sql
GRANT ALL PRIVILEGES ON genres TO manuel;
  
```

<div class="pgContent"><p>

  Bien que la commande ci-dessus donne tous les droits lorsqu'elle
  est exécutée par un superutilisateur ou par le propriétaire de
  <code class="literal">genres</code>, exécutée par quelqu'un d'autre, elle
  n'accorde que les droits pour lesquels cet utilisateur possède l'option de transmission.
 </p><p>
  Rendre <code class="literal">joe</code> membre de <code class="literal">admins</code> :

  </p></div>

```sql
GRANT admins TO joe;
  
```

<div class="pgContent"><p>
 </p></div>

## Compatibilité { id="SQL-GRANT-COMPATIBILITY" }

<div class="pgContent"><p>
  Conformément au standard SQL, le mot clé <code class="literal">PRIVILEGES</code>
  est requis dans <code class="literal">ALL PRIVILEGES</code>. Le standard SQL
  n'autorise pas l'initialisation des droits sur plus d'un objet par commande.
 </p><p>
  <span class="productname">PostgreSQL</span> autorise un propriétaire d'objet
  à révoquer ses propres droits ordinaires : par exemple, le
  propriétaire d'un objet peut le placer en lecture seule pour lui-même en
  révoquant ses propres droits <code class="literal">INSERT</code>,
  <code class="literal">UPDATE</code>, <code class="literal">DELETE</code> et
  <code class="literal">TRUNCATE</code>. Le standard SQL
  ne l'autorise pas. La raison en est que
  <span class="productname">PostgreSQL</span> traite les droits du propriétaire
  comme ayant été donnés par le propriétaire ; il peut, de ce fait, aussi les
  révoquer. Dans le standard SQL, les droits du propriétaire sont donnés par
  une entité <span class="quote">« <span class="quote">_SYSTEM</span> »</span>. N'étant pas <span class="quote">« <span class="quote">_SYSTEM</span> »</span>, le propriétaire
  ne peut pas révoquer ces droits.
 </p><p>
  D'après le standard SQL, les options de cette commande peuvent être données
  à <code class="literal">PUBLIC</code> ; PostgreSQL supporte seulement l'ajout des
  options de droits aux rôles.
 </p><p>
  Le standard SQL autorise l'utilisation de l'option <code class="literal">GRANTED
  BY</code> pour indiquer seulement <code class="literal">CURRENT_USER</code> ou
  <code class="literal">CURRENT_ROLE</code>. Les autres variants sont des extensions de
  PostgreSQL.
 </p><p>
  Le standard SQL fournit un droit <code class="literal">USAGE</code> sur d'autres
  types d'objet : jeux de caractères, collations, conversions.
 </p><p>
  Dans le standard SQL, seules les séquences ont un droit <code class="literal">USAGE</code>
  qui contrôle l'utilisation de l'expression <code class="literal">NEXT VALUE FOR</code>,
  un équivalent de la fonction <code class="function">nextval</code> dans PostgreSQL.
  Les droits <code class="literal">SELECT</code> et <code class="literal">UPDATE</code> des
  séquences sont une extension de PostgreSQL. L'application du droit
  <code class="literal">USAGE</code> de la séquence à la fonction
  <code class="literal">currval</code> est aussi une extension PostgreSQL (comme l'est
  la fonction elle-même).
 </p><p>
  Les droits sur les bases de données, tablespaces, schémas, langages et
  paramètres de configuration sont des extensions <span class="productname">PostgreSQL</span>.
 </p></div>

## Voir aussi { id="id-1.9.3.150.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-revoke.html" title="REVOKE"><span class="refentrytitle">REVOKE</span></a>, <a class="xref" href="sql-alterdefaultprivileges.html" title="ALTER DEFAULT PRIVILEGES"><span class="refentrytitle">ALTER DEFAULT PRIVILEGES</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-fetch.html" title="FETCH"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> FETCH</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-grant.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-importforeignschema.html" title="IMPORT FOREIGN SCHEMA">IMPORT FOREIGN SCHEMA <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-grant.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/grant.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
