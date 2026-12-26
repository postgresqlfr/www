<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE USER</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createtype.html" title="CREATE TYPE" /><link rel="next" href="sql-createusermapping.html" title="CREATE USER MAPPING" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE USER</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createtype.html" title="CREATE TYPE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createusermapping.html" title="CREATE USER MAPPING">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE TYPE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE USER MAPPING</td></tr></table></div><div class="refentry" id="SQL-CREATEUSER"><div class="titlepage"></div><div class="refnamediv"><h2><span class="refentrytitle">CREATE USER</span></h2><p>CREATE USER — Définir un nouveau rôle de base de données</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">CREATE USER <em class="replaceable"><code>nom</code></em> [ [ WITH ] <em class="replaceable"><code>option</code></em> [ ... ] ]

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
  </pre></div><div class="refsect1" id="id-1.9.3.95.4"><h2>Description</h2><a id="id-1.9.3.95.4.2" class="indexterm"></a><p>
   <code class="command">CREATE USER</code> est dorénavant un alias de
   <a class="link" href="sql-createrole.html" title="CREATE ROLE"><code class="command">CREATE ROLE</code></a>.
   Il y a toutefois une petite différence entre les deux commandes.
   Lorsque la commande <code class="command">CREATE USER</code> est exécutée,
   <code class="literal">LOGIN</code> est le comportement par défaut. Au contraire, quand
   <code class="command">CREATE ROLE</code> est exécutée, <code class="literal">NOLOGIN</code> est utilisé.
  </p></div><div class="refsect1" id="id-1.9.3.95.5"><h2>Compatibilité</h2><p>
   L'instruction <code class="command">CREATE USER</code> est une extension
   <span class="productname">PostgreSQL</span>. Le standard SQL laisse la définition
   des utilisateurs à l'implantation.
  </p></div><div class="refsect1" id="id-1.9.3.95.6"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a></span></div></div></div></body></html>