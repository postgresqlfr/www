<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER DEFAULT PRIVILEGES</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-alterdatabase.html" title="ALTER DATABASE" /><link rel="next" href="sql-alterdomain.html" title="ALTER DOMAIN" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER DEFAULT PRIVILEGES</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterdatabase.html" title="ALTER DATABASE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterdomain.html" title="ALTER DOMAIN">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER DATABASE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER DOMAIN</td></tr></table></div><div class="refentry" id="SQL-ALTERDEFAULTPRIVILEGES"><div class="titlepage"></div><a id="id-1.9.3.8.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER DEFAULT PRIVILEGES</span></h2><p>ALTER DEFAULT PRIVILEGES — définit les droits d'accès par défaut</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
ALTER DEFAULT PRIVILEGES
    [ FOR { ROLE | USER } <em class="replaceable"><code>rôle_cible</code></em> [, ...] ]
    [ IN SCHEMA <em class="replaceable"><code>nom_schéma</code></em> [, ...] ]
    <em class="replaceable"><code>grant_ou_revoke_réduit</code></em>

<span class="phrase">où <em class="replaceable"><code>grant_ou_revoke_réduit</code></em>
peut être :</span>

GRANT { { SELECT | INSERT | UPDATE | DELETE | TRUNCATE | REFERENCES | TRIGGER }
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

REVOKE [ GRANT OPTION FOR ]
    { { SELECT | INSERT | UPDATE | DELETE | TRUNCATE | REFERENCES | TRIGGER }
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
  </pre></div><div class="refsect1" id="SQL-ALTERDEFAULTPRIVILEGES-DESCRIPTION"><h2>Description</h2><p>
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
   Comme indiqué dans <a class="xref" href="ddl-priv.html" title="5.7. Droits">Section 5.7</a>, les droits par défaut de tout
   type d'objet donnent tous les droits au propriétaire de l'objet et peut aussi
   donner certains droits à <code class="literal">PUBLIC</code>. Néanmoins, ce
   comportement peut être changé par une modification des droits par défaut
   globaux avec <code class="command">ALTER DEFAULT PRIVILEGES</code>.
  </p><p>
   Actuellement, seuls les droits pour les schémas, tables (ceci incluant les
   vues et les tables distantes, séquences, fonctions et types (ceci incluant
   les domaines) peuvent être modifiés. Pour cette commande, les fonctions
   incluent les agrégats et les procédures. Les mots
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
  </p><div class="refsect2" id="id-1.9.3.8.5.7"><h3>Paramètres</h3><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>rôle_cible</code></em></span></dt><dd><p>
       Modifie les droits par défaut pour les objets créés par
       <em class="replaceable"><code>rôle_cible</code></em> ou, sinon, par le
       rôle courant.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_schéma</code></em></span></dt><dd><p>
       Le nom d'un schéma existant. Si précisé, les droits par défaut sont
       modifiés pour les objets créés ultérieurement dans ce schéma. Si
       <code class="literal">IN SCHEMA</code> est omis, les droits globaux par défaut sont
       modifiés. <code class="literal">IN SCHEMA</code> n'est pas autorisé si <code class="literal">ON
       SCHEMAS</code> est utilisé puisque les schémas ne peuvent pas être
       imbriqués.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_rôle</code></em></span></dt><dd><p>
       Le nom d'un rôle existant pour donner ou reprendre les droits. Ce
       paramètre, et tous les autres paramètres dans <em class="replaceable"><code>grant_ou_revoke_réduit</code></em>, agissent de la
       façon décrite dans <a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle" id="SQL-GRANT-TITLE">GRANT</span></a> ou <a class="xref" href="sql-revoke.html" title="REVOKE"><span class="refentrytitle">REVOKE</span></a>, sauf qu'il permet de configurer les droits pour
       une classe complète d'objets plutôt que pour des objets nommés
       spécifiques.
      </p></dd></dl></div></div></div><div class="refsect1" id="SQL-ALTERDEFAULTPRIVILEGES-NOTES"><h2>Notes</h2><p>
   Utilisez la commande <code class="command">\ddp</code> de <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a>
   pour obtenir des informations sur les droits par défaut. La signification des
   valeurs de droit est identique à celles utilisées par <code class="command">\dp</code>
   et est expliquée dans <a class="xref" href="ddl-priv.html" title="5.7. Droits">Section 5.7</a>.
  </p><p>
   Si vous souhaitez supprimer un rôle dont les droits par défaut ont été
   modifiés, il est nécessaire d'inverser les modifications dans ses droits par
   défaut ou d'utiliser <code class="command">DROP OWNED BY</code> pour supprimer l'entrée
   des droits par défaut pour le rôle.
  </p></div><div class="refsect1" id="SQL-ALTERDEFAULTPRIVILEGES-EXAMPLES"><h2>Exemples</h2><p>
   Donner le droit SELECT à tout le monde pour toutes les tables (et vues) que
   vous pourriez créer plus tard dans le schéma <code class="literal">mon_schema</code>,
   et permettre au rôle <code class="literal">webuser</code> d'utiliser en plus
   INSERT :

   </p><pre class="programlisting">
ALTER DEFAULT PRIVILEGES IN SCHEMA mon_schema GRANT SELECT ON TABLES TO PUBLIC;
ALTER DEFAULT PRIVILEGES IN SCHEMA mon_schema GRANT INSERT ON TABLES TO webuser;
   </pre><p>
  </p><p>
   Annuler ce qui a été fait ci-dessus, pour que les tables créées par la suite
   n'aient pas plus de droits qu'en standard :

   </p><pre class="programlisting">
ALTER DEFAULT PRIVILEGES IN SCHEMA myschema REVOKE SELECT ON TABLES FROM PUBLIC;
ALTER DEFAULT PRIVILEGES IN SCHEMA myschema REVOKE INSERT ON TABLES FROM webuser;
   </pre><p>
  </p><p>
   Supprimer le droit publique EXECUTE qui est normalement donné aux fonctions,
   pour toutes les fonctions créées après coup par le rôle
   <code class="literal">admin</code> :

   </p><pre class="programlisting">
ALTER DEFAULT PRIVILEGES FOR ROLE admin REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;
   </pre><p>

   Notez néanmoins que vous ne pouvez <span class="emphasis"><em>pas</em></span> obtenir cet effet
   avec une commande limitée à un seul schéma. Cette commande n'a pas d'effet
   sauf si elle annule un <code class="literal">GRANT</code> existant :

   </p><pre class="programlisting">
ALTER DEFAULT PRIVILEGES IN SCHEMA public REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;
   </pre><p>

   Ceci est dû au fait que les droits par défaut par schéma peuvent seulement
   ajouter des droits au paramétrage global, et non pas en supprimer.
  </p></div><div class="refsect1" id="id-1.9.3.8.8"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">ALTER DEFAULT PRIVILEGES</code>
   dans le standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.8.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle" id="SQL-GRANT-TITLE">GRANT</span></a>, <a class="xref" href="sql-revoke.html" title="REVOKE"><span class="refentrytitle">REVOKE</span></a></span></div></div></div></body></html>