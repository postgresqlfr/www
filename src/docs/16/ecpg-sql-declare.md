<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DECLARE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ecpg-sql-deallocate-descriptor.html" title="DEALLOCATE DESCRIPTOR" /><link rel="next" href="ecpg-sql-declare-statement.html" title="DECLARE STATEMENT" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">DECLARE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-deallocate-descriptor.html" title="DEALLOCATE DESCRIPTOR">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-declare-statement.html" title="DECLARE STATEMENT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DEALLOCATE DESCRIPTOR </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DECLARE STATEMENT</td></tr></table></div><div class="refentry" id="ECPG-SQL-DECLARE"><div class="titlepage"></div><div class="refnamediv"><h2>DECLARE</h2><p>DECLARE — définit un curseur</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
DECLARE <em class="replaceable"><code>nom_curseur</code></em> [ BINARY ] [ ASENSITIVE | INSENSITIVE ] [ [ NO ] SCROLL ] CURSOR [ { WITH | WITHOUT } HOLD ] FOR <em class="replaceable"><code>nom_prepare</code></em>
DECLARE <em class="replaceable"><code>nom_curseur</code></em> [ BINARY ] [ ASENSITIVE | INSENSITIVE ] [ [ NO ] SCROLL ] CURSOR [ { WITH | WITHOUT } HOLD ] FOR <em class="replaceable"><code>query</code></em>
   </pre></div><div class="refsect1" id="id-1.7.5.20.6.3"><h2>Description</h2><p>
    <code class="command">DECLARE</code> déclare un cusreur pour itérer
    sur le jeu de résultat d'une requête préparée. Cette commande a
    une sémantique légèrement différente de celle de l'ordre SQL
    direct <code class="command">DECLARE</code>. Là ou ce dernier exécute
    une requête et prépare le jeu de résultat pour la récupération,
    cette commande SQL embarquée se contente de déclarer un nom comme
    <span class="quote">« <span class="quote">variable de boucle</span> »</span> pour itérer sur le résultat d'une
    requête; l'exécution réelle se produit quand le curseur est ouvert
    avec la commande <code class="command">OPEN</code>.
   </p></div><div class="refsect1" id="id-1.7.5.20.6.4"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-DECLARE-CURSOR-NAME"><span class="term"><em class="replaceable"><code>nom_curseur</code></em></span> <a href="#ECPG-SQL-DECLARE-CURSOR-NAME" class="id_link">#</a></dt><dd><p>
       Un nom de curseur, sensible à la casse. Cela peut être un identifiant
       SQL ou une variable hôte.
      </p></dd><dt id="ECPG-SQL-DECLARE-PREPARED-NAME"><span class="term"><em class="replaceable"><code>nom_prepare</code></em></span> <a href="#ECPG-SQL-DECLARE-PREPARED-NAME" class="id_link">#</a></dt><dd><p>
       Le nom de l'une requête préparée, soit comme un identifiant SQL
       ou comme une variable hôte.
      </p></dd><dt id="ECPG-SQL-DECLARE-QUERY"><span class="term"><em class="replaceable"><code>query</code></em></span> <a href="#ECPG-SQL-DECLARE-QUERY" class="id_link">#</a></dt><dd><p>
       Une commande <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a> ou
       <a class="xref" href="sql-values.html" title="VALUES"><span class="refentrytitle">VALUES</span></a> qui fournira les enregistrements
       que le curseur devra retourner.
      </p></dd></dl></div><p>
    Pour la signification des options du curseur,
    voyez <a class="xref" href="sql-declare.html" title="DECLARE"><span class="refentrytitle">DECLARE</span></a>.
   </p></div><div class="refsect1" id="id-1.7.5.20.6.5"><h2>Exemples</h2><p>
    Exemples de déclaration de curseur pour une requête :
    </p><pre class="programlisting">
EXEC SQL DECLARE C CURSOR FOR SELECT * FROM My_Table;
EXEC SQL DECLARE C CURSOR FOR SELECT Item1 FROM T;
EXEC SQL DECLARE cur1 CURSOR FOR SELECT version();
    </pre><p>
   </p><p>
    Un exemple de déclaration de curseur pour une requête préparée :
    </p><pre class="programlisting">
EXEC SQL PREPARE stmt1 AS SELECT version();
EXEC SQL DECLARE cur1 CURSOR FOR stmt1;
    </pre><p>
   </p></div><div class="refsect1" id="id-1.7.5.20.6.6"><h2>Compatibilité</h2><p>
    <code class="command">DECLARE</code> est spécifié dans le standard SQL.
   </p></div><div class="refsect1" id="id-1.7.5.20.6.7"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="ecpg-sql-open.html" title="OPEN">OPEN</a>, <a class="xref" href="sql-close.html" title="CLOSE"><span class="refentrytitle">CLOSE</span></a>, <a class="xref" href="sql-declare.html" title="DECLARE"><span class="refentrytitle">DECLARE</span></a></span></div></div></div></body></html>