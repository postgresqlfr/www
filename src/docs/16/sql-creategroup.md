---
title: "CREATE GROUP"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE GROUP</span><div class="supported-versions">Supported Versions: <a href="../18/sql-creategroup.html">18</a> / <a href="../17/sql-creategroup.html">17</a> / <strong>16</strong> / <a href="../15/sql-creategroup.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createfunction.html" title="CREATE FUNCTION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createindex.html" title="CREATE INDEX">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE FUNCTION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE INDEX</td></tr></table></div><a id="SQL-CREATEGROUP"></a><div class="titlepage"></div><a id="id-1.9.3.68.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE GROUP</span>

<div class="pgContent"><p>CREATE GROUP — Définir un nouveau rôle de base de données</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE GROUP <em class="replaceable"><code>nom</code></em> [ [ WITH ] <em class="replaceable"><code>option</code></em> [ ... ] ]

<span class="phrase">où <em class="replaceable"><code>option</code></em> peut être :</span>

      SUPERUSER | NOSUPERUSER
    | CREATEDB | NOCREATEDB
    | CREATEROLE | NOCREATEROLE
    | INHERIT | NOINHERIT
    | LOGIN | NOLOGIN
    | REPLICATION | NOREPLICATION
    | BYPASSRLS | NOBYPASSRLS
    | CONNECTION LIMIT <em class="replaceable"><code>limite_connexion</code></em>
    | [ ENCRYPTED ] PASSWORD '<em class="replaceable"><code>mot_de_passe</code></em>' | PASSWORD NULL
    | VALID UNTIL '<em class="replaceable"><code>dateheure</code></em>'
    | IN ROLE <em class="replaceable"><code>nom_role</code></em> [, ...]
    | IN GROUP <em class="replaceable"><code>nom_role</code></em> [, ...]
    | ROLE <em class="replaceable"><code>nom_role</code></em> [, ...]
    | ADMIN <em class="replaceable"><code>nom_role</code></em> [, ...]
    | USER <em class="replaceable"><code>nom_role</code></em> [, ...]
    | SYSID <em class="replaceable"><code>uid</code></em>
  </pre></div>

## Description { id="id-1.9.3.68.5" }

<div class="pgContent"><p>
   <code class="command">CREATE GROUP</code> est désormais un alias de
   <a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a>.
  </p></div>

## Compatibilité { id="id-1.9.3.68.6" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">CREATE GROUP</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.68.7" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a></span></div>
