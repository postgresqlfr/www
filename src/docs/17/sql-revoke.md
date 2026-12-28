---
title: "REVOKE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">REVOKE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-revoke.html">18</a> / <strong>17</strong> / <a href="../16/sql-revoke.html">16</a> / <a href="../15/sql-revoke.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-reset.html" title="RESET"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> RESET</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-revoke.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-rollback.html" title="ROLLBACK">ROLLBACK <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-REVOKE"></a><div class="titlepage"></div><a id="id-1.9.3.166.1" class="indexterm"></a></div>

## <span class="refentrytitle">REVOKE</span>

<div class="pgContent"><p>REVOKE — supprime les droits d'accès</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">REVOKE [ GRANT OPTION FOR ]
    { { SELECT | INSERT | UPDATE | DELETE | TRUNCATE | REFERENCES | TRIGGER | MAINTAIN }
    [, ...] | ALL [ PRIVILEGES ] }
    ON { [ TABLE ] <em class="replaceable"><code>nom_table</code></em> [, ...]
         | ALL TABLES IN SCHEMA <em class="replaceable"><code>nom_schéma</code></em> [, ...] }
    FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { { SELECT | INSERT | UPDATE | REFERENCES } ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] )
    [, ...] | ALL [ PRIVILEGES ] ( <em class="replaceable"><code>nom_colonne</code></em> [, ...] ) }
    ON [ TABLE ] <em class="replaceable"><code>nom_table</code></em> [, ...]
    FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { { USAGE | SELECT | UPDATE }
    [, ...] | ALL [ PRIVILEGES ] }
    ON { SEQUENCE <em class="replaceable"><code>nom_séquence</code></em> [, ...]
         | ALL SEQUENCES IN SCHEMA <em class="replaceable"><code>nom_schéma</code></em> [, ...] }
    FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { { CREATE | CONNECT | TEMPORARY | TEMP } [, ...] | ALL [ PRIVILEGES ] }
    ON DATABASE <em class="replaceable"><code>nom_base</code></em> [, ...]
    FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { USAGE | ALL [ PRIVILEGES ] }
    ON DOMAIN <em class="replaceable"><code>nom_domaine</code></em> [, ...]
    FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { USAGE | ALL [ PRIVILEGES ] }
    ON FOREIGN DATA WRAPPER <em class="replaceable"><code>nom_fdw</code></em> [, ...]
    FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { USAGE | ALL [ PRIVILEGES ] }
    ON FOREIGN SERVER <em class="replaceable"><code>nom_serveur</code></em> [, ...]
    FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { EXECUTE | ALL [ PRIVILEGES ] }
    ON { { FUNCTION | PROCEDURE | ROUTINE } <em class="replaceable"><code>nom_fonction</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] [, ...]
         | ALL { FUNCTIONS | PROCEDURES | ROUTINES } IN SCHEMA <em class="replaceable"><code>nom_schéma</code></em> [, ...] }
    FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { USAGE | ALL [ PRIVILEGES ] }
    ON LANGUAGE <em class="replaceable"><code>nom_lang</code></em> [, ...]
    FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { { SELECT | UPDATE } [, ...] | ALL [ PRIVILEGES ] }
    ON LARGE OBJECT <em class="replaceable"><code>loid</code></em> [, ...]
    FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { { SET | ALTER SYSTEM } [, ...] | ALL [ PRIVILEGES ] }
    ON PARAMETER <em class="replaceable"><code>paramètre_configuration</code></em> [, ...]
    FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { { CREATE | USAGE } [, ...] | ALL [ PRIVILEGES ] }
    ON SCHEMA <em class="replaceable"><code>nom_schéma</code></em> [, ...]
    FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { CREATE | ALL [ PRIVILEGES ] }
    ON TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em> [, ...]
    FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { USAGE | ALL [ PRIVILEGES ] }
    ON TYPE <em class="replaceable"><code>nom_type</code></em> [, ...]
    FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

REVOKE [ { ADMIN | INHERIT | SET } OPTION FOR ]
    <em class="replaceable"><code>nom_role</code></em> [, ...] FROM <em class="replaceable"><code>spécification_rôle</code></em> [, ...]
    [ GRANTED BY <em class="replaceable"><code>spécification_rôle</code></em> ]
    [ CASCADE | RESTRICT ]

<span class="phrase">où <em class="replaceable"><code>spécification_rôle</code></em> fait partie de :</span>

    [ GROUP ] <em class="replaceable"><code>role_name</code></em>
  | PUBLIC
  | CURRENT_ROLE
  | CURRENT_USER
  | SESSION_USER
  </pre></div>

## Description { id="SQL-REVOKE-DESCRIPTION" }

<div class="pgContent"><p>
   La commande <code class="command">REVOKE</code> retire des droits précédemment
   attribués à un ou plusieurs rôles.
   Le mot clé <code class="literal">PUBLIC</code> fait référence au groupe implicitement
   défini de tous les rôles.
  </p><p>
   Voir la description de la commande <a class="link" href="sql-grant.html" title="GRANT"><code class="command">GRANT</code></a>
   pour connaître la signification des types de
   droits.
  </p><p>
   Notez qu'un rôle possède la somme des droits qui lui ont été donnés
   directement, des droits qui ont été donnés à un rôle dont il est membre
   et des droits donnés à <code class="literal">PUBLIC</code>.
   Ainsi, par exemple, retirer les droits de <code class="literal">SELECT</code> à
   <code class="literal">PUBLIC</code> ne veut pas nécessairement dire que plus aucun rôle
   n'a le droit de faire de <code class="literal">SELECT</code> sur l'objet : ceux qui en
   avaient obtenu le droit directement ou via un autre rôle l'ont toujours.
   De même, révoquer <code class="literal">SELECT</code> d'un utilisateur ne l'empêchera
   peut-être pas d'utiliser <code class="literal">SELECT</code> si <code class="literal">PUBLIC</code>
   ou un autre de ses rôle a toujours les droits <code class="literal">SELECT</code>.
  </p><p>
   Si <code class="literal">GRANT OPTION FOR</code> est précisé, seul l'option
   de transmission de droit (grant option) est supprimée, pas le
   droit lui même. Sinon, le droit et l'option de transmission de droits sont
   révoqués.
  </p><p>
   Si un utilisateur détient un privilège avec le droit de le transmettre,
   et qu'il l'a transmis à d'autres utilisateurs, alors les droits de
   ceux-ci sont appelés des droits dépendants.
   Si les droits ou le droit de transmettre du premier utilisateur sont
   supprimés, et que des droits dépendants existent, alors ces droits
   dépendants sont aussi supprimés si l'option <code class="literal">CASCADE</code>
   est utilisée. Dans le cas contraire, la suppression de droits est refusée.
   Cette révocation récursive n'affecte que les droits qui avaient
   été attribués à travers une chaîne d'utilisateurs traçable jusqu'à
   l'utilisateur qui subit la commande <code class="literal">REVOKE</code>.
   Du coup, les utilisateurs affectés peuvent finalement garder le droit s'il
   avait aussi été attribué via d'autres utilisateurs.
  </p><p>
   En cas de révocation des droits sur une table, les droits sur les colonnes
   correspondantes (s'il y en a) sont automatiquement révoqués pour toutes les
   colonnes de la table en même temps.
   D'un autre côté, si un rôle a des droits sur une table, supprimer les mêmes
   droits pour des colonnes individuelles n'aura aucun effet.
  </p><p>
   Lors de la révocation de l'appartenance d'un rôle, <code class="literal">GRANT
   OPTION</code> est appelé <code class="literal">ADMIN OPTION</code> mais le
   comportement est similaire.
   Notez que, dans les versions antérieures à
   <span class="productname">PostgreSQL</span> 16, les droits dépendants n'étaient
   pas tracés pour l'ajout de membres et, de ce fait, <code class="literal">CASCADE</code>
   n'avait pas d'effet sur les membres. Ce n'est plus le cas. Notez aussi que
   cette forme de la commande ne permet pas le mot <code class="literal">GROUP</code>.
   dans <em class="replaceable"><code>role_specification</code></em>.
  </p><p>
   Tout comme <code class="literal">ADMIN OPTION</code> peut être supprimé d'un don existant
   de rôle, il est aussi possible de révoquer <code class="literal">INHERIT OPTION</code>
   ou <code class="literal">SET OPTION</code>. Ceci est équivalent à configurer la valeur
   de l'option correspondante à <code class="literal">FALSE</code>.
  </p></div>

## Notes { id="SQL-REVOKE-NOTES" }

<div class="pgContent"><p>
   Un utilisateur ne peut révoquer que les droits qu'il a donnés
   directement. Si, par exemple, un utilisateur A a donné un droit
   et la possibilité de le transmettre à un utilisateur B, et que
   B à son tour l'a donné à C, alors A ne peut pas retirer directement
   le droit de C. À la place, il peut supprimer le droit de transmettre à B et
   utiliser l'option <code class="literal">CASCADE</code> pour que le droit soit
   automatiquement supprimé à C. Autre exemple, si A et B ont donné le même
   droit à C, A peut révoquer son propre don de droit mais pas celui de B, donc
   C dispose toujours de ce droit.
  </p><p>
   Lorsqu'un utilisateur, non propriétaire de l'objet, essaie de révoquer
   (<code class="command">REVOKE</code>) des droits sur l'objet, la commande échoue si
   l'utilisateur n'a aucun droit sur l'objet. Tant que certains droits sont
   disponibles, la commande s'exécute mais ne sont supprimés que les
   droits dont l'utilisateur a l'option de transmission. La forme
   <code class="command">REVOKE ALL PRIVILEGES</code> affiche un message d'avertissement si
   les options de transmissions pour un des droits nommés spécifiquement dans
   la commande ne sont pas possédés. (En principe, ces instructions
   s'appliquent aussi au propriétaire de l'objet mais comme le propriétaire est
   toujours traité comme celui détenant toutes les options de transmission, ces
   cas n'arrivent jamais.)
  </p><p>
   Si un superutilisateur choisit d'exécuter une commande <code class="command">GRANT</code>
   ou <code class="command">REVOKE</code>, la commande est exécutée comme si elle était
   lancée par le propriétaire de l'objet affecté.
   (Comme les rôles n'ont pas de propriétaires, dans le cas d'un
   <code class="command">GRANT</code> pour un rôle, la commande est réalisée comme si
   elle avait été exécuté par le premier superutilisateur.)
   Comme tous les droits proviennent du propriétaire d'un objet (directement
   ou via une chaîne de transmissions de droits), un superutilisateur
   peut supprimer tous les droits sur un objet mais cela peut nécessiter
   l'utilisation de <code class="literal">CASCADE</code> comme expliqué précédemment.
  </p><p>
   <code class="command">REVOKE</code> peut aussi être effectué par un rôle qui n'est pas le
   propriétaire de l'objet affecté mais qui est un membre du rôle qui possède
   l'objet ou qui est un membre d'un rôle qui détient les droits
   <code class="literal">WITH GRANT OPTION</code> sur cet objet. Dans ce cas, la commande
   est exécutée comme si elle avait été exécutée par le rôle qui possède
   réellement l'objet ou détient les droits <code class="literal">WITH GRANT
    OPTION</code>. Par exemple, si la table <code class="literal">t1</code> est possédée par
   le rôle <code class="literal">g1</code>, dont le rôle <code class="literal">u1</code> est membre, alors
   <code class="literal">u1</code> peut supprimer des droits sur <code class="literal">t1</code> qui sont
   enregistrés comme donnés par <code class="literal">g1</code>. Ceci incluera les dons de
   droits effectués par <code class="literal">u1</code> ainsi que ceux effectués par les
   autres membres du rôle <code class="literal">g1</code>.
  </p><p>
   Si le rôle exécutant <code class="command">REVOKE</code> détient les droits indirectement
   via plus d'un chemin d'appartenance, le rôle indiqué comme ayant effectué
   la commande est non déterminable à l'avance. Dans de tels cas, il est
   préférable d'utiliser <code class="command">SET ROLE</code> pour devenir le rôle que vous
   souhaitez voir exécuter la commande <code class="command">REVOKE</code>. Ne pas faire cela
   peut avoir comme résultat de supprimer des droits autres que ceux que vous
   vouliez, voire même de ne rien supprimer du tout.
  </p><p>
   Voir <a class="xref" href="ddl-priv.html" title="5.8. Droits">Section 5.8</a> pour plus d'informations sur les types de
   droit spécifiques, ainsi que sur la façon pour inspecter les droits des
   objets.
  </p></div>

## Exemples { id="SQL-REVOKE-EXAMPLES" }

<div class="pgContent"><p>
   Enlève au groupe public le droit d'insérer des lignes dans la table
   <code class="literal">films</code> :

   </p></div>

```sql
REVOKE INSERT ON films FROM PUBLIC;
   
```

<div class="pgContent"><p>
  </p><p>
   Supprime tous les droits de l'utilisateur <code class="literal">manuel</code> sur la
   vue <code class="literal">genres</code> :

   </p></div>

```sql
REVOKE ALL PRIVILEGES ON genres FROM manuel;
   
```

<div class="pgContent"><p>

   Notez que ceci signifie en fait <span class="quote">« <span class="quote">révoque tous les droits que j'ai
    donné</span> »</span>.
  </p><p>
   Supprime l'appartenance de l'utilisateur <code class="literal">joe</code> au rôle
   <code class="literal">admins</code> :

   </p></div>

```sql
REVOKE admins FROM joe;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="SQL-REVOKE-COMPATIBILITY" }

<div class="pgContent"><p>
   La note de compatibilité de la commande <a class="link" href="sql-grant.html" title="GRANT"><code class="command">GRANT</code></a>
   s'applique par analogie à
   <code class="command">REVOKE</code>. Les mots clés <code class="literal">RESTRICT</code>
   ou <code class="literal">CASCADE</code> sont requis d'après le standard, mais
   <span class="productname">PostgreSQL</span> utilise <code class="literal">RESTRICT</code> par
   défaut.
  </p></div>

## Voir aussi { id="id-1.9.3.166.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle" id="SQL-GRANT-TITLE">GRANT</span></a>, <a class="xref" href="sql-alterdefaultprivileges.html" title="ALTER DEFAULT PRIVILEGES"><span class="refentrytitle">ALTER DEFAULT PRIVILEGES</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-reset.html" title="RESET"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> RESET</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-revoke.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-rollback.html" title="ROLLBACK">ROLLBACK <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-revoke.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/revoke.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
