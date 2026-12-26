<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>OPEN</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ecpg-sql-get-descriptor.html" title="GET DESCRIPTOR" /><link rel="next" href="ecpg-sql-prepare.html" title="PREPARE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">OPEN</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-get-descriptor.html" title="GET DESCRIPTOR">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-prepare.html" title="PREPARE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">GET DESCRIPTOR </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> PREPARE</td></tr></table></div><div class="refentry" id="ECPG-SQL-OPEN"><div class="titlepage"></div><div class="refnamediv"><h2>OPEN</h2><p>OPEN — ouvre un curseur dynamique</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
OPEN <em class="replaceable"><code>nom_curseur</code></em>
OPEN <em class="replaceable"><code>nom_curseur</code></em> USING <em class="replaceable"><code>valeur</code></em> [, ... ]
OPEN <em class="replaceable"><code>nom_curseur</code></em> USING SQL DESCRIPTOR <em class="replaceable"><code>nom_descripteur</code></em>
   </pre></div><div class="refsect1" id="id-1.7.5.20.12.3"><h2>Description</h2><p>
    <code class="command">OPEN</code> ouvre un curseur et optionnellement
    lie (bind) les valeurs aux conteneurs (placeholders) dans la déclaration du curseur.
    Le curseur doit préalablement avoir été déclaré avec la commande
    <code class="command">DECLARE</code>. L'exécution d'<code class="command">OPEN</code>
    déclenche le début de l'exécution de la requête sur le serveur.
   </p></div><div class="refsect1" id="id-1.7.5.20.12.4"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-OPEN-CURSOR-NAME"><span class="term"><em class="replaceable"><code>nom_curseur</code></em></span> <a href="#ECPG-SQL-OPEN-CURSOR-NAME" class="id_link">#</a></dt><dd><p>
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
      </p></dd></dl></div></div><div class="refsect1" id="id-1.7.5.20.12.5"><h2>Exemples</h2><pre class="programlisting">
EXEC SQL OPEN a;
EXEC SQL OPEN d USING 1, 'test';
EXEC SQL OPEN c1 USING SQL DESCRIPTOR mydesc;
EXEC SQL OPEN :curname1;
   </pre></div><div class="refsect1" id="id-1.7.5.20.12.6"><h2>Compatibilité</h2><p>
    <code class="command">OPEN</code> est spécifiée dans le standard SQL.
   </p></div><div class="refsect1" id="id-1.7.5.20.12.7"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="ecpg-sql-declare.html" title="DECLARE">DECLARE</a>, <a class="xref" href="sql-close.html" title="CLOSE"><span class="refentrytitle">CLOSE</span></a></span></div></div></div></body></html>