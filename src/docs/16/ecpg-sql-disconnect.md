---
title: "DISCONNECT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">DISCONNECT</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-sql-disconnect.html">18</a> / <a href="../17/ecpg-sql-disconnect.html">17</a> / <strong>16</strong> / <a href="../15/ecpg-sql-disconnect.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-describe.html" title="DESCRIBE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-execute-immediate.html" title="EXECUTE IMMEDIATE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DESCRIBE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> EXECUTE IMMEDIATE</td></tr></table></div><a id="ECPG-SQL-DISCONNECT"></a><div class="titlepage"></div></div>

## DISCONNECT

<div class="pgContent"><p>DISCONNECT — met fin à une connexion de base de données</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DISCONNECT <em class="replaceable"><code>nom_connexion</code></em>
DISCONNECT [ CURRENT ]
DISCONNECT ALL
   </pre></div>

## Description { id="id-1.7.5.20.9.3" }

<div class="pgContent"><p>
    <code class="command">DISCONNECT</code> ferme une connexion (ou toutes les
    connexions) à la base de données.
   </p></div>

## Paramètres { id="id-1.7.5.20.9.4" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-DISCONNECT-CONNECTION-NAME"><span class="term"><em class="replaceable"><code>nom_connexion</code></em></span> <a href="#ECPG-SQL-DISCONNECT-CONNECTION-NAME" class="id_link">#</a></dt><dd><p>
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
      </p></dd></dl></div></div>

## Exemples { id="id-1.7.5.20.9.5" }

<div class="pgContent"><pre class="programlisting">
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
   </pre></div>

## Compatibilité { id="id-1.7.5.20.9.6" }

<div class="pgContent"><p>
    <code class="command">DISCONNECT</code> est spécifié dans le standard SQL.
   </p></div>

## Voir aussi { id="id-1.7.5.20.9.7" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="ecpg-sql-connect.html" title="CONNECT">CONNECT</a>, <a class="xref" href="ecpg-sql-set-connection.html" title="SET CONNECTION">SET CONNECTION</a></span></div>
