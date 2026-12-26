<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CONNECT</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ecpg-sql-allocate-descriptor.html" title="ALLOCATE DESCRIPTOR" /><link rel="next" href="ecpg-sql-deallocate-descriptor.html" title="DEALLOCATE DESCRIPTOR" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">CONNECT</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-allocate-descriptor.html" title="ALLOCATE DESCRIPTOR">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-deallocate-descriptor.html" title="DEALLOCATE DESCRIPTOR">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALLOCATE DESCRIPTOR </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DEALLOCATE DESCRIPTOR</td></tr></table></div><div class="refentry" id="ECPG-SQL-CONNECT"><div class="titlepage"></div><div class="refnamediv"><h2>CONNECT</h2><p>CONNECT — établit une connexion à la base de données</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
CONNECT TO <em class="replaceable"><code>connection_target</code></em> [ AS <em class="replaceable"><code>nom_connexion</code></em> ] [ USER <em class="replaceable"><code>connection_user_name</code></em> ]
CONNECT TO DEFAULT
CONNECT <em class="replaceable"><code>connection_user_name</code></em>
DATABASE <em class="replaceable"><code>connection_target</code></em>
   </pre></div><div class="refsect1" id="id-1.7.5.20.4.3"><h2>Description</h2><p>
    La commande <code class="command">CONNECT</code> établit une connexion
    entre le client et le serveur PostgreSQL.
   </p></div><div class="refsect1" id="id-1.7.5.20.4.4"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-CONNECT-CONNECTION-TARGET"><span class="term"><em class="replaceable"><code>connection_target</code></em></span> <a href="#ECPG-SQL-CONNECT-CONNECTION-TARGET" class="id_link">#</a></dt><dd><p>
       <em class="replaceable"><code>connection_target</code></em>
       spécifie le serveur cible de la connexion dans une des formes
       suivantes :

       </p><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-CONNECT-CONNECTION-TARGET-DATABASE-NAME"><span class="term">[ <em class="replaceable"><code>database_name</code></em> ] [ <code class="literal">@</code><em class="replaceable"><code>host</code></em> ] [ <code class="literal">:</code><em class="replaceable"><code>port</code></em> ]</span> <a href="#ECPG-SQL-CONNECT-CONNECTION-TARGET-DATABASE-NAME" class="id_link">#</a></dt><dd><p>
           Se connecter par TCP/IP
          </p></dd><dt id="ECPG-SQL-CONNECT-CONNECTION-TARGET-UNIX-DOMAIN-SOCKETS"><span class="term"><code class="literal">unix:postgresql://</code><em class="replaceable"><code>host</code></em> [ <code class="literal">:</code><em class="replaceable"><code>port</code></em> ] <code class="literal">/</code> [ <em class="replaceable"><code>database_name</code></em> ] [ <code class="literal">?</code><em class="replaceable"><code>connection_option</code></em> ]</span> <a href="#ECPG-SQL-CONNECT-CONNECTION-TARGET-UNIX-DOMAIN-SOCKETS" class="id_link">#</a></dt><dd><p>
           Se connecter par une socket de domaine Unix
          </p></dd><dt id="ECPG-SQL-CONNECT-CONNECTION-TARGET-TCP-IP"><span class="term"><code class="literal">tcp:postgresql://</code><em class="replaceable"><code>host</code></em> [ <code class="literal">:</code><em class="replaceable"><code>port</code></em> ] <code class="literal">/</code> [ <em class="replaceable"><code>database_name</code></em> ] [ <code class="literal">?</code><em class="replaceable"><code>connection_option</code></em> ]</span> <a href="#ECPG-SQL-CONNECT-CONNECTION-TARGET-TCP-IP" class="id_link">#</a></dt><dd><p>
           Se connecter par TCP/IP
          </p></dd><dt id="ECPG-SQL-CONNECT-CONNECTION-TARGET-CONSTANT"><span class="term">constante de type chaîne SQL</span> <a href="#ECPG-SQL-CONNECT-CONNECTION-TARGET-CONSTANT" class="id_link">#</a></dt><dd><p>
           contient une valeur d'une des formes précédentes
          </p></dd><dt id="ECPG-SQL-CONNECT-CONNECTION-TARGET-HOST-VARIABLE"><span class="term">variable hôte</span> <a href="#ECPG-SQL-CONNECT-CONNECTION-TARGET-HOST-VARIABLE" class="id_link">#</a></dt><dd><p>
           variable hôte du type <code class="type">char[]</code>
           ou <code class="type">VARCHAR[]</code> contenant une valeur d'une des
           formes précédentes
          </p></dd></dl></div><p>
      </p></dd><dt id="ECPG-SQL-CONNECT-CONNECTION-NAME"><span class="term"><em class="replaceable"><code>connection_name</code></em></span> <a href="#ECPG-SQL-CONNECT-CONNECTION-NAME" class="id_link">#</a></dt><dd><p>
       Un identifiant optionnel pour la connexion, afin qu'on puisse
       y faire référence dans d'autres commandes. Cela peut être un
       identifiant SQL ou une variable hôte.
      </p></dd><dt id="ECPG-SQL-CONNECT-CONNECTION-USER"><span class="term"><em class="replaceable"><code>connection_user</code></em></span> <a href="#ECPG-SQL-CONNECT-CONNECTION-USER" class="id_link">#</a></dt><dd><p>
       Le nom d'utilisateur pour une connexion à la base de données.
      </p><p>
       Ce paramètre peut aussi spécifier un nom d'utilisateur et un mot de passe, en utilisant une des formes
       <code class="literal"><em class="replaceable"><code>user_name</code></em>/<em class="replaceable"><code>password</code></em></code>,
       <code class="literal"><em class="replaceable"><code>user_name</code></em> IDENTIFIED BY <em class="replaceable"><code>password</code></em></code>, or
       <code class="literal"><em class="replaceable"><code>user_name</code></em> USING <em class="replaceable"><code>password</code></em></code>.
      </p><p>
       Nom d'utilisateur et mot de passe peuvent être des identifiants
       SQL, des constantes de type chaîne, ou des variables hôtes.
      </p></dd><dt id="ECPG-SQL-CONNECT-DEFAULT"><span class="term"><code class="literal">DEFAULT</code></span> <a href="#ECPG-SQL-CONNECT-DEFAULT" class="id_link">#</a></dt><dd><p>
       Utiliser tous les paramètres de connexion par défaut, comme défini par libpq.
      </p></dd></dl></div></div><div class="refsect1" id="id-1.7.5.20.4.5"><h2>Exemples</h2><p>
    Voici plusieurs variantes pour spécifier des paramètres de connexion :
    </p><pre class="programlisting">
EXEC SQL CONNECT TO "connectdb" AS main;
EXEC SQL CONNECT TO "connectdb" AS second;
EXEC SQL CONNECT TO "unix:postgresql://200.46.204.71/connectdb" AS main USER connectuser;
EXEC SQL CONNECT TO "unix:postgresql://localhost/connectdb" AS main USER connectuser;
EXEC SQL CONNECT TO 'connectdb' AS main;
EXEC SQL CONNECT TO 'unix:postgresql://localhost/connectdb' AS main USER :user;
EXEC SQL CONNECT TO :db AS :id;
EXEC SQL CONNECT TO :db USER connectuser USING :pw;
EXEC SQL CONNECT TO @localhost AS main USER connectdb;
EXEC SQL CONNECT TO REGRESSDB1 as main;
EXEC SQL CONNECT TO AS main USER connectdb;
EXEC SQL CONNECT TO connectdb AS :id;
EXEC SQL CONNECT TO connectdb AS main USER connectuser/connectdb;
EXEC SQL CONNECT TO connectdb AS main;
EXEC SQL CONNECT TO connectdb@localhost AS main;
EXEC SQL CONNECT TO tcp:postgresql://localhost/ USER connectdb;
EXEC SQL CONNECT TO tcp:postgresql://localhost/connectdb USER connectuser IDENTIFIED BY connectpw;
EXEC SQL CONNECT TO tcp:postgresql://localhost:20/connectdb USER connectuser IDENTIFIED BY connectpw;
EXEC SQL CONNECT TO unix:postgresql://localhost/ AS main USER connectdb;
EXEC SQL CONNECT TO unix:postgresql://localhost/connectdb AS main USER connectuser;
EXEC SQL CONNECT TO unix:postgresql://localhost/connectdb USER connectuser IDENTIFIED BY "connectpw";
EXEC SQL CONNECT TO unix:postgresql://localhost/connectdb USER connectuser USING "connectpw";
EXEC SQL CONNECT TO unix:postgresql://localhost/connectdb?connect_timeout=14 USER connectuser;
    </pre><p>
   </p><p>
    Voici un programme exemple qui illustre l'utilisation de variables
    hôtes pour spécifier des paramètres de connexion :
    </p><pre class="programlisting">
int
main(void)
{
EXEC SQL BEGIN DECLARE SECTION;
    char *dbname     = "testdb";    /* nom de la base */
    char *user       = "testuser";  /* nom d'utilisateur pour la connexion */
    char *connection = "tcp:postgresql://localhost:5432/testdb";
                                    /* chaîne de connexion */
    char ver[256];                  /* buffer pour contenir la chaîne de version */
EXEC SQL END DECLARE SECTION;

    ECPGdebug(1, stderr);

    EXEC SQL CONNECT TO :dbname USER :user;
    EXEC SQL SELECT pg_catalog.set_config('search_path', '', false); EXEC SQL COMMIT;
    EXEC SQL SELECT version() INTO :ver;
    EXEC SQL DISCONNECT;

    printf("version: %s\n", ver);

    EXEC SQL CONNECT TO :connection USER :user;
    EXEC SQL SELECT pg_catalog.set_config('search_path', '', false); EXEC SQL COMMIT;
    EXEC SQL SELECT version() INTO :ver;
    EXEC SQL DISCONNECT;

    printf("version: %s\n", ver);

    return 0;
}
    </pre><p>
   </p></div><div class="refsect1" id="id-1.7.5.20.4.6"><h2>Compatibilité</h2><p>
    <code class="command">CONNECT</code> est spécifié dans le standard SQL, mais
    le format des paramètres de connexion est
    spécifique à l'implémentation.
   </p></div><div class="refsect1" id="id-1.7.5.20.4.7"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="ecpg-sql-disconnect.html" title="DISCONNECT">DISCONNECT</a>, <a class="xref" href="ecpg-sql-set-connection.html" title="SET CONNECTION">SET CONNECTION</a></span></div></div></div></body></html>