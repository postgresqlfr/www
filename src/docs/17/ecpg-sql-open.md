---
title: "OPEN"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">OPEN</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-sql-open.html">18</a> / <strong>17</strong> / <a href="../16/ecpg-sql-open.html">16</a> / <a href="../15/ecpg-sql-open.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-get-descriptor.html" title="GET DESCRIPTOR">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="34.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-prepare.html" title="PREPARE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">GET DESCRIPTOR </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> PREPARE</td></tr></table></div><a id="ECPG-SQL-OPEN"></a><div class="titlepage"></div></div>

## OPEN

<div class="pgContent"><p>OPEN — ouvre un curseur dynamique</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
OPEN <em class="replaceable"><code>nom_curseur</code></em>
OPEN <em class="replaceable"><code>nom_curseur</code></em> USING <em class="replaceable"><code>valeur</code></em> [, ... ]
OPEN <em class="replaceable"><code>nom_curseur</code></em> USING SQL DESCRIPTOR <em class="replaceable"><code>nom_descripteur</code></em>
   </pre></div>

## Description { id="id-1.7.5.20.12.3" }

<div class="pgContent"><p>
    <code class="command">OPEN</code> ouvre un curseur et optionnellement
    lie (bind) les valeurs aux conteneurs (placeholders) dans la déclaration du curseur.
    Le curseur doit préalablement avoir été déclaré avec la commande
    <code class="command">DECLARE</code>. L'exécution d'<code class="command">OPEN</code>
    déclenche le début de l'exécution de la requête sur le serveur.
   </p></div>

## Paramètres { id="id-1.7.5.20.12.4" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-OPEN-CURSOR-NAME"><span class="term"><em class="replaceable"><code>nom_curseur</code></em></span> <a href="#ECPG-SQL-OPEN-CURSOR-NAME" class="id_link">#</a></dt><dd><p>
       Le nom du curseur à ouvrir. Cela peut être un identifiant SQL
       ou une variable hôte.
      </p></dd><dt id="ECPG-SQL-OPEN-VALUE"><span class="term"><em class="replaceable"><code>valeur</code></em></span> <a href="#ECPG-SQL-OPEN-VALUE" class="id_link">#</a></dt><dd><p>
       Une valeur à lier au placeholder du curseur. Cela peut être
       une constante SQL, une variable hôte, ou une variable hôte avec
       indicateur.
      </p></dd><dt id="ECPG-SQL-OPEN-DESCRIPTOR-NAME"><span class="term"><em class="replaceable"><code>nom_descripteur</code></em></span> <a href="#ECPG-SQL-OPEN-DESCRIPTOR-NAME" class="id_link">#</a></dt><dd><p>
       Le nom du descripteur contenant les valeurs à attacher aux
       placeholders du curseur. Cela peut être un identifiant SQL
       ou une variable hôte.
      </p></dd></dl></div></div>

## Exemples { id="id-1.7.5.20.12.5" }

<div class="pgContent"><pre class="programlisting">
EXEC SQL OPEN a;
EXEC SQL OPEN d USING 1, 'test';
EXEC SQL OPEN c1 USING SQL DESCRIPTOR mydesc;
EXEC SQL OPEN :curname1;
   </pre></div>

## Compatibilité { id="id-1.7.5.20.12.6" }

<div class="pgContent"><p>
    <code class="command">OPEN</code> est spécifiée dans le standard SQL.
   </p></div>

## Voir aussi { id="id-1.7.5.20.12.7" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="ecpg-sql-declare.html" title="DECLARE">DECLARE</a>, <a class="xref" href="sql-close.html" title="CLOSE"><span class="refentrytitle">CLOSE</span></a></span></div>
