---
title: "CREATE USER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE USER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createuser.html">18</a> / <a href="../17/sql-createuser.html">17</a> / <a href="../16/sql-createuser.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createtype.html" title="CREATE TYPE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createusermapping.html" title="CREATE USER MAPPING">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE TYPE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE USER MAPPING</td></tr></table></div><a id="SQL-CREATEUSER"></a><div class="titlepage"></div></div>

## <span class="refentrytitle">CREATE USER</span>

<div class="pgContent"><p>CREATE USER — Définir un nouveau rôle de base de données</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE USER <em class="replaceable"><code>nom</code></em> [ [ WITH ] <em class="replaceable"><code>option</code></em> [ ... ] ]

<span class="phrase">où <em class="replaceable"><code>option</code></em> peut être :</span>

      SUPERUSER | NOSUPERUSER
    | CREATEDB | NOCREATEDB
    | CREATEROLE | NOCREATEROLE
    | INHERIT | NOINHERIT
    | LOGIN | NOLOGIN
    | REPLICATION | NOREPLICATION
    | BYPASSRLS | NOBYPASSRLS
    | CONNECTION LIMIT <em class="replaceable"><code>limite_connexion</code></em>
    | [ ENCRYPTED ] PASSWORD '<em class="replaceable"><code>motdepasse</code></em>' | PASSWORD NULL
    | VALID UNTIL '<em class="replaceable"><code>dateheure</code></em>'
    | IN ROLE <em class="replaceable"><code>nom_role</code></em> [, ...]
    | IN GROUP <em class="replaceable"><code>nom_role</code></em> [, ...]
    | ROLE <em class="replaceable"><code>nom_role</code></em> [, ...]
    | ADMIN <em class="replaceable"><code>nom_role</code></em> [, ...]
    | USER <em class="replaceable"><code>nom_role</code></em> [, ...]
    | SYSID <em class="replaceable"><code>uid</code></em>
  </pre></div>

## Description { id="id-1.9.3.95.4" }

<div class="pgContent"><a id="id-1.9.3.95.4.2" class="indexterm"></a><p>
   <code class="command">CREATE USER</code> est dorénavant un alias de
   <a class="link" href="sql-createrole.html" title="CREATE ROLE"><code class="command">CREATE ROLE</code></a>.
   Il y a toutefois une petite différence entre les deux commandes.
   Lorsque la commande <code class="command">CREATE USER</code> est exécutée,
   <code class="literal">LOGIN</code> est le comportement par défaut. Au contraire, quand
   <code class="command">CREATE ROLE</code> est exécutée, <code class="literal">NOLOGIN</code> est utilisé.
  </p></div>

## Compatibilité { id="id-1.9.3.95.5" }

<div class="pgContent"><p>
   L'instruction <code class="command">CREATE USER</code> est une extension
   <span class="productname">PostgreSQL</span>. Le standard SQL laisse la définition
   des utilisateurs à l'implantation.
  </p></div>

## Voir aussi { id="id-1.9.3.95.6" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a></span></div>
