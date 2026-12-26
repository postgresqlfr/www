<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER USER</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-altertype.html" title="ALTER TYPE" /><link rel="next" href="sql-alterusermapping.html" title="ALTER USER MAPPING" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER USER</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-altertype.html" title="ALTER TYPE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterusermapping.html" title="ALTER USER MAPPING">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER TYPE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER USER MAPPING</td></tr></table></div><div class="refentry" id="SQL-ALTERUSER"><div class="titlepage"></div><a id="id-1.9.3.43.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER USER</span></h2><p>ALTER USER — Modifier un rôle de la base de données</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">ALTER USER <em class="replaceable"><code>spécification_rôle</code></em> [ WITH ] <em class="replaceable"><code>option</code></em> [ ... ]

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

ALTER USER <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>

ALTER USER { <em class="replaceable"><code>spécification_rôle</code></em> | ALL } [ IN DATABASE <em class="replaceable"><code>nom_base</code></em> ] SET <em class="replaceable"><code>paramètre_configuration</code></em> { TO | = } { <em class="replaceable"><code>valeur</code></em> | DEFAULT }
ALTER USER { <em class="replaceable"><code>spécification_rôle</code></em> | ALL } [ IN DATABASE <em class="replaceable"><code>nom_base</code></em> ] SET <em class="replaceable"><code>paramètre_configuration</code></em> FROM CURRENT
ALTER USER { <em class="replaceable"><code>spécification_rôle</code></em> | ALL } [ IN DATABASE <em class="replaceable"><code>nom_base</code></em> ] RESET <em class="replaceable"><code>paramètre_configuration</code></em>
ALTER USER { <em class="replaceable"><code>spécification_rôle</code></em> | ALL } [ IN DATABASE <em class="replaceable"><code>nom_base</code></em> ] RESET ALL

<span class="phrase">où <em class="replaceable"><code>spécification_rôle</code></em> peut valoir :</span>

    <em class="replaceable"><code>nom_rôle</code></em>
  | CURRENT_ROLE
  | CURRENT_USER
  | SESSION_USER
  </pre></div><div class="refsect1" id="id-1.9.3.43.5"><h2>Description</h2><p>
   <code class="command">ALTER USER</code> est désormais un alias de <a class="link" href="sql-alterrole.html" title="ALTER ROLE"><code class="command">ALTER ROLE</code></a>.
  </p></div><div class="refsect1" id="id-1.9.3.43.6"><h2>Compatibilité</h2><p>
   La commande <code class="command">ALTER USER</code> est une extension
   <span class="productname">PostgreSQL</span>. En effet, le standard SQL laisse le
   choix de la définition des utilisateurs au SGBD.
  </p></div><div class="refsect1" id="id-1.9.3.43.7"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-alterrole.html" title="ALTER ROLE"><span class="refentrytitle">ALTER ROLE</span></a></span></div></div></div></body></html>