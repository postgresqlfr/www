<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DISCONNECT</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ecpg-sql-describe.html" title="DESCRIBE" /><link rel="next" href="ecpg-sql-execute-immediate.html" title="EXECUTE IMMEDIATE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">DISCONNECT</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-describe.html" title="DESCRIBE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-execute-immediate.html" title="EXECUTE IMMEDIATE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DESCRIBE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> EXECUTE IMMEDIATE</td></tr></table></div><div class="refentry" id="ECPG-SQL-DISCONNECT"><div class="titlepage"></div><div class="refnamediv"><h2>DISCONNECT</h2><p>DISCONNECT — met fin à une connexion de base de données</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
DISCONNECT <em class="replaceable"><code>nom_connexion</code></em>
DISCONNECT [ CURRENT ]
DISCONNECT ALL
   </pre></div><div class="refsect1" id="id-1.7.5.20.9.3"><h2>Description</h2><p>
    <code class="command">DISCONNECT</code> ferme une connexion (ou toutes les
    connexions) à la base de données.
   </p></div><div class="refsect1" id="id-1.7.5.20.9.4"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-DISCONNECT-CONNECTION-NAME"><span class="term"><em class="replaceable"><code>nom_connexion</code></em></span> <a href="#ECPG-SQL-DISCONNECT-CONNECTION-NAME" class="id_link">#</a></dt><dd><p>
       Une connexion à la base établie par la
       commande <code class="command">CONNECT</code>.
      </p></dd><dt id="ECPG-SQL-DISCONNECT-CURRENT"><span class="term"><code class="literal">CURRENT</code></span> <a href="#ECPG-SQL-DISCONNECT-CURRENT" class="id_link">#</a></dt><dd><p>
       Ferme la connexion <span class="quote">« <span class="quote">courante</span> »</span>, qui est soit la
       connexion ouverte la plus récemment, soit la connexion spécifiée
       par la commande <code class="command">SET CONNECTION</code>. C'est aussi
       la valeur par défaut si aucun argument n'est donné à la commande
       <code class="command">DISCONNECT</code>.
      </p></dd><dt id="ECPG-SQL-DISCONNECT-ALL"><span class="term"><code class="literal">ALL</code></span> <a href="#ECPG-SQL-DISCONNECT-ALL" class="id_link">#</a></dt><dd><p>
       Ferme toutes les connexions ouvertes.
      </p></dd></dl></div></div><div class="refsect1" id="id-1.7.5.20.9.5"><h2>Exemples</h2><pre class="programlisting">
int
main(void)
{
    EXEC SQL CONNECT TO testdb AS con1 USER testuser;
    EXEC SQL CONNECT TO testdb AS con2 USER testuser;
    EXEC SQL CONNECT TO testdb AS con3 USER testuser;

    EXEC SQL DISCONNECT CURRENT;  /* ferme con3          */
    EXEC SQL DISCONNECT ALL;      /* ferme con2 and con1 */

    return 0;
}
   </pre></div><div class="refsect1" id="id-1.7.5.20.9.6"><h2>Compatibilité</h2><p>
    <code class="command">DISCONNECT</code> est spécifié dans le standard SQL.
   </p></div><div class="refsect1" id="id-1.7.5.20.9.7"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="ecpg-sql-connect.html" title="CONNECT">CONNECT</a>, <a class="xref" href="ecpg-sql-set-connection.html" title="SET CONNECTION">SET CONNECTION</a></span></div></div></div></body></html>