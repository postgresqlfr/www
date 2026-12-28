---
title: "ALTER DEFAULT PRIVILEGES"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER DEFAULT PRIVILEGES</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-alterdefaultprivileges.html">17</a> / <a href="../16/sql-alterdefaultprivileges.html">16</a> / <a href="../15/sql-alterdefaultprivileges.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-alterdatabase.html" title="ALTER DATABASE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER DATABASE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-alterdefaultprivileges.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterdomain.html" title="ALTER DOMAIN">ALTER DOMAIN <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERDEFAULTPRIVILEGES"></a><div class="titlepage"></div><a id="id-1.9.3.8.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER DEFAULT PRIVILEGES</span>

<div class="pgContent"><p>ALTER DEFAULT PRIVILEGES — définit les droits d'accès par défaut</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER DEFAULT PRIVILEGES
    [ FOR { ROLE | USER } <em class="replaceable"><code>rôle_cible</code></em> [, ...] ]
    [ IN SCHEMA <em class="replaceable"><code>nom_schéma</code></em> [, ...] ]
    <em class="replaceable"><code>grant_ou_revoke_réduit</code></em>

<span class="phrase">où <em class="replaceable"><code>grant_ou_revoke_réduit</code></em>
peut être :</span>

GRANT { { SELECT | INSERT | UPDATE | DELETE | TRUNCATE | REFERENCES | TRIGGER | MAINTAIN }
    [, ...] | ALL [ PRIVILEGES ] }
    ON TABLES
    TO { [ GROUP ] <em class="replaceable"><code>nom_rôle</code></em> | PUBLIC } [, ...] [ WITH GRANT OPTION ]

GRANT { { USAGE | SELECT | UPDATE }
    [, ...] | ALL [ PRIVILEGES ] }
    ON SEQUENCES
    TO { [ GROUP ] <em class="replaceable"><code>nom_rôle</code></em> | PUBLIC } [, ...] [ WITH GRANT OPTION ]

GRANT { EXECUTE | ALL [ PRIVILEGES ] }
    ON FUNCTIONS
    TO { [ GROUP ] <em class="replaceable"><code>nom_rôle</code></em> | PUBLIC } [, ...] [ WITH GRANT OPTION ]

GRANT { USAGE | ALL [ PRIVILEGES ] }
    ON TYPES
    TO { [ GROUP ] <em class="replaceable"><code>nom_rôle</code></em> | PUBLIC } [, ...] [ WITH GRANT OPTION ]

GRANT { { USAGE | CREATE }
    [, ...] | ALL [ PRIVILEGES ] }
    ON SCHEMAS
    TO { [ GROUP ] <em class="replaceable"><code>nom_rôle</code></em> | PUBLIC } [, ...] [ WITH GRANT OPTION ]

GRANT { { SELECT | UPDATE }
    [, ...] | ALL [ PRIVILEGES ] }
    ON LARGE OBJECTS
    TO { [ GROUP ] <em class="replaceable"><code>role_name</code></em> | PUBLIC } [, ...] [ WITH GRANT OPTION ]

REVOKE [ GRANT OPTION FOR ]
    { { SELECT | INSERT | UPDATE | DELETE | TRUNCATE | REFERENCES | TRIGGER | MAINTAIN }
    [, ...] | ALL [ PRIVILEGES ] }
    ON TABLES
    FROM { [ GROUP ] <em class="replaceable"><code>nom_rôle</code></em> | PUBLIC } [, ...]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { { USAGE | SELECT | UPDATE }
    [, ...] | ALL [ PRIVILEGES ] }
    ON SEQUENCES
    FROM { [ GROUP ] <em class="replaceable"><code>nom_rôle</code></em> | PUBLIC } [, ...]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { EXECUTE | ALL [ PRIVILEGES ] }
    ON FUNCTIONS
    FROM { [ GROUP ] <em class="replaceable"><code>nom_rôle</code></em> | PUBLIC } [, ...]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { USAGE | ALL [ PRIVILEGES ] }
    ON TYPES
    FROM { [ GROUP ] <em class="replaceable"><code>nom_rôle</code></em> | PUBLIC } [, ...]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { { USAGE | CREATE }
    [, ...] | ALL [ PRIVILEGES ] }
    ON SCHEMAS
    FROM { [ GROUP ] <em class="replaceable"><code>nom_rôle</code></em> | PUBLIC } [, ...]
    [ CASCADE | RESTRICT ]

REVOKE [ GRANT OPTION FOR ]
    { { SELECT | UPDATE }
    [, ...] | ALL [ PRIVILEGES ] }
    ON LARGE OBJECTS
    FROM { [ GROUP ] <em class="replaceable"><code>role_name</code></em> | PUBLIC } [, ...]
    [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="SQL-ALTERDEFAULTPRIVILEGES-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">ALTER DEFAULT PRIVILEGES</code> vous permet de configurer les
   droits qui seront appliqués aux objets qui seront créés dans le futur. (Cela
   ne modifie pas les droits affectés à des objets déjà existants.) Les droits
   peuvent être configurés globalement (autrement dit, pour tous les objets
   créés dans la base courante) ou uniquement pour les objets créés dans les
   schémas indiqués.
  </p><p>
   Bien que vous puissiez changer vos propres droits par défaut ainsi que ceux
   des rôles dont vous êtes membres, au moment de la création d'un objet, les
   droits du nouvel objet sont seulement affectés par les droits par défaut du
   rôle en cours et ne sont pas hérités par tout rôle dont le rôle en cours est
   un membre.
  </p><p>
   Comme indiqué dans <a class="xref" href="ddl-priv.html" title="5.8. Droits">Section 5.8</a>, les droits par défaut de tout
   type d'objet donnent tous les droits au propriétaire de l'objet et peut aussi
   donner certains droits à <code class="literal">PUBLIC</code>. Néanmoins, ce
   comportement peut être changé par une modification des droits par défaut
   globaux avec <code class="command">ALTER DEFAULT PRIVILEGES</code>.
  </p><p>
   Actuellement, seuls les droits pour les schémas, tables (ceci incluant les
   vues et les tables distantes, séquences, fonctions, types (ceci incluant
   les domaines) et Large Objects peuvent être modifiés. Pour cette commande,
   les fonctions incluent les agrégats et les procédures. Les mots
   <code class="literal">FUNCTIONS</code> et <code class="literal">ROUTINES</code> sont équivalents
   dans cette commande. (<code class="literal">ROUTINES</code> est préféré comme terme
   standard pour les fonctions et procédures prises ensembles. Dans les versions
   antérieures de PostgreSQL, seul le mot <code class="literal">FUNCTIONS</code> était
   autorisé. Il n'est pas possible de configurer séparément les droits par
   défaut des fonctions et des procédures.)
  </p><p>
   Les droits par défaut indiqués par schéma sont ajoutés aux droits par défaut
   globaux pour un type d'objet particulier. Ceci signifie que vous ne pouvez
   pas supprimer des droits par schéma s'ils sont donnés globalement (soit par
   défaut soit d'après une commande précédente <code class="command">ALTER DEFAULT
   PRIVILEGES</code> qui n'indiquait pas de schéma). Le
   <code class="literal">REVOKE</code> par schéma est seulement utile pour inverser les
   effets d'un ancien <code class="literal">GRANT</code> par défaut sur un schéma.
  </p></div>

### Paramètres { id="id-1.9.3.8.5.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>rôle_cible</code></em></span></dt><dd><p>
       Modifie les droits par défaut pour les objets créés par
       <em class="replaceable"><code>rôle_cible</code></em> ou, sinon, par le
       rôle courant.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_schéma</code></em></span></dt><dd><p>
       Le nom d'un schéma existant. Si précisé, les droits par défaut sont
       modifiés pour les objets créés ultérieurement dans ce schéma. Si
       <code class="literal">IN SCHEMA</code> est omis, les droits globaux par défaut sont
       modifiés. <code class="literal">IN SCHEMA</code> n'est pas autorisé pour les schémas
       et les Large Objects car les schémas ne peuvent pas être
       imbriqués et les Large Objects n'appartiennent pas à un schéma.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_rôle</code></em></span></dt><dd><p>
       Le nom d'un rôle existant pour donner ou reprendre les droits. Ce
       paramètre, et tous les autres paramètres dans <em class="replaceable"><code>grant_ou_revoke_réduit</code></em>, agissent de la
       façon décrite dans <a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle">GRANT</span></a> ou <a class="xref" href="sql-revoke.html" title="REVOKE"><span class="refentrytitle">REVOKE</span></a>, sauf qu'il permet de configurer les droits pour
       une classe complète d'objets plutôt que pour des objets nommés
       spécifiques.
      </p></dd></dl></div></div>

## Notes { id="SQL-ALTERDEFAULTPRIVILEGES-NOTES" }

<div class="pgContent"><p>
   Utilisez la commande <code class="command">\ddp</code> de <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle"><span class="application">psql</span></span></a>
   pour obtenir des informations sur les droits par défaut. La signification des
   valeurs de droit est identique à celles utilisées par <code class="command">\dp</code>
   et est expliquée dans <a class="xref" href="ddl-priv.html" title="5.8. Droits">Section 5.8</a>.
  </p><p>
   Si vous souhaitez supprimer un rôle dont les droits par défaut ont été
   modifiés, il est nécessaire d'inverser les modifications dans ses droits par
   défaut ou d'utiliser <code class="command">DROP OWNED BY</code> pour supprimer l'entrée
   des droits par défaut pour le rôle.
  </p></div>

## Exemples { id="SQL-ALTERDEFAULTPRIVILEGES-EXAMPLES" }

<div class="pgContent"><p>
   Donner le droit SELECT à tout le monde pour toutes les tables (et vues) que
   vous pourriez créer plus tard dans le schéma <code class="literal">mon_schema</code>,
   et permettre au rôle <code class="literal">webuser</code> d'utiliser en plus
   INSERT :

   </p></div>

```sql
ALTER DEFAULT PRIVILEGES IN SCHEMA mon_schema GRANT SELECT ON TABLES TO PUBLIC;
ALTER DEFAULT PRIVILEGES IN SCHEMA mon_schema GRANT INSERT ON TABLES TO webuser;
   
```

<div class="pgContent"><p>
  </p><p>
   Annuler ce qui a été fait ci-dessus, pour que les tables créées par la suite
   n'aient pas plus de droits qu'en standard :

   </p></div>

```sql
ALTER DEFAULT PRIVILEGES IN SCHEMA myschema REVOKE SELECT ON TABLES FROM PUBLIC;
ALTER DEFAULT PRIVILEGES IN SCHEMA myschema REVOKE INSERT ON TABLES FROM webuser;
   
```

<div class="pgContent"><p>
  </p><p>
   Supprimer le droit publique EXECUTE qui est normalement donné aux fonctions,
   pour toutes les fonctions créées après coup par le rôle
   <code class="literal">admin</code> :

   </p></div>

```sql
ALTER DEFAULT PRIVILEGES FOR ROLE admin REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;
   
```

<div class="pgContent"><p>

   Notez néanmoins que vous ne pouvez <span class="emphasis"><em>pas</em></span> obtenir cet effet
   avec une commande limitée à un seul schéma. Cette commande n'a pas d'effet
   sauf si elle annule un <code class="literal">GRANT</code> existant :

   </p></div>

```sql
ALTER DEFAULT PRIVILEGES IN SCHEMA public REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;
   
```

<div class="pgContent"><p>

   Ceci est dû au fait que les droits par défaut par schéma peuvent seulement
   ajouter des droits au paramétrage global, et non pas en supprimer.
  </p></div>

## Compatibilité { id="id-1.9.3.8.8" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">ALTER DEFAULT PRIVILEGES</code>
   dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.8.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle">GRANT</span></a>, <a class="xref" href="sql-revoke.html" title="REVOKE"><span class="refentrytitle">REVOKE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-alterdatabase.html" title="ALTER DATABASE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER DATABASE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-alterdefaultprivileges.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterdomain.html" title="ALTER DOMAIN">ALTER DOMAIN <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-alterdefaultprivileges.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_default_privileges.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
