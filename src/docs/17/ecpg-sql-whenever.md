---
title: "WHENEVER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">WHENEVER</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-sql-whenever.html">18</a> / <strong>17</strong> / <a href="../16/ecpg-sql-whenever.html">16</a> / <a href="../15/ecpg-sql-whenever.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-var.html" title="VAR">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="34.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-informix-compat.html" title="34.15. Mode de Compatibilité Informix">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">VAR </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 34.15. Mode de Compatibilité <span class="productname">Informix</span></td></tr></table></div><a id="ECPG-SQL-WHENEVER"></a><div class="titlepage"></div></div>

## WHENEVER

<div class="pgContent"><p>WHENEVER — spécifie l'action à effectuer quand un ordre SQL entraîne le déclenchement d'une classe d'exception</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
WHENEVER { NOT FOUND | SQLERROR | SQLWARNING } <em class="replaceable"><code>action</code></em>
   </pre></div>

## Description { id="id-1.7.5.20.19.3" }

<div class="pgContent"><p>
    Définit un comportement qui sera appelé dans des cas spéciaux (
    enregistrements non trouvés, avertissements ou erreurs SQL) dans
    le résultat de l'exécution SQL.
   </p></div>

## Paramètres { id="id-1.7.5.20.19.4" }

<div class="pgContent"><p>
    Voyez <a class="xref" href="ecpg-errors.html#ECPG-WHENEVER" title="34.8.1. Mettre en Place des Callbacks">Section 34.8.1</a> pour une description
    des paramètres.
   </p></div>

## Exemples { id="id-1.7.5.20.19.5" }

<div class="pgContent"><pre class="programlisting">
EXEC SQL WHENEVER NOT FOUND CONTINUE;
EXEC SQL WHENEVER NOT FOUND DO BREAK;
EXEC SQL WHENEVER NOT FOUND DO CONTINUE;
EXEC SQL WHENEVER SQLWARNING SQLPRINT;
EXEC SQL WHENEVER SQLWARNING DO warn();
EXEC SQL WHENEVER SQLERROR sqlprint;
EXEC SQL WHENEVER SQLERROR CALL print2();
EXEC SQL WHENEVER SQLERROR DO handle_error("select");
EXEC SQL WHENEVER SQLERROR DO sqlnotice(NULL, NONO);
EXEC SQL WHENEVER SQLERROR DO sqlprint();
EXEC SQL WHENEVER SQLERROR GOTO error_label;
EXEC SQL WHENEVER SQLERROR STOP;
   </pre><p>
    Une application classique est l'utilisation de
    <code class="literal">WHENEVER NOT FOUND BREAK</code> pour gérer le
    bouclage sur des jeux de résultats:
    </p><pre class="programlisting">
int
main(void)
{
    EXEC SQL CONNECT TO testdb AS con1;
    EXEC SQL SELECT pg_catalog.set_config('search_path', '', false); EXEC SQL COMMIT;
    EXEC SQL ALLOCATE DESCRIPTOR d;
    EXEC SQL DECLARE cur CURSOR FOR SELECT current_database(), 'hoge', 256;
    EXEC SQL OPEN cur;

    /* quand la fin du jeu de résultat est atteinte, sortir de la boucle */
    EXEC SQL WHENEVER NOT FOUND DO BREAK;

    while (1)
    {
        EXEC SQL FETCH NEXT FROM cur INTO SQL DESCRIPTOR d;
        ...
    }

    EXEC SQL CLOSE cur;
    EXEC SQL COMMIT;

    EXEC SQL DEALLOCATE DESCRIPTOR d;
    EXEC SQL DISCONNECT ALL;

    return 0;
}
    </pre><p>
   </p></div>

## Compatibilité { id="id-1.7.5.20.19.6" }

<div class="pgContent"><p>
    <code class="command">WHENEVER</code> est spécifié dans le standard SQL,
    mais la plupart des actions sont des extensions PostgreSQL.
   </p></div>
