<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DESCRIBE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ecpg-sql-declare-statement.html" title="DECLARE STATEMENT" /><link rel="next" href="ecpg-sql-disconnect.html" title="DISCONNECT" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">DESCRIBE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-declare-statement.html" title="DECLARE STATEMENT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-disconnect.html" title="DISCONNECT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DECLARE STATEMENT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DISCONNECT</td></tr></table></div><div class="refentry" id="ECPG-SQL-DESCRIBE"><div class="titlepage"></div><div class="refnamediv"><h2>DESCRIBE</h2><p>DESCRIBE — obtient des informations à propos d'une requête préparée ou d'un jeu de résultat</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
DESCRIBE [ OUTPUT ] <em class="replaceable"><code>nom_prepare</code></em> USING [ SQL ] DESCRIPTOR <em class="replaceable"><code>nom_descripteur</code></em>
DESCRIBE [ OUTPUT ] <em class="replaceable"><code>nom_prepare</code></em> INTO [ SQL ] DESCRIPTOR <em class="replaceable"><code>nom_descripteur</code></em>
DESCRIBE [ OUTPUT ] <em class="replaceable"><code>nom_prepare</code></em> INTO <em class="replaceable"><code>nom_sqlda</code></em>
   </pre></div><div class="refsect1" id="id-1.7.5.20.8.3"><h2>Description</h2><p>
    <code class="command">DESCRIBE</code> récupère des informations sur les
    métadonnées à propos des colonnes de résultat contenues dans
    une requête préparée, sans déclencher la récupération d'un
    enregistrement.
   </p></div><div class="refsect1" id="id-1.7.5.20.8.4"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-DESCRIBE-PREPARED-NAME"><span class="term"><em class="replaceable"><code>nom_prepare</code></em></span> <a href="#ECPG-SQL-DESCRIBE-PREPARED-NAME" class="id_link">#</a></dt><dd><p>
       Le nom d'une requête préparée. Cela peut être un identifiant
       SQL ou une variable hôte.
      </p></dd><dt id="ECPG-SQL-DESCRIBE-DESCRIPTOR-NAME"><span class="term"><em class="replaceable"><code>nom_descripteur</code></em></span> <a href="#ECPG-SQL-DESCRIBE-DESCRIPTOR-NAME" class="id_link">#</a></dt><dd><p>
       Un nom de descripteur. Il est sensible à la casse. Cela peut
       être un identifiant SQL ou une variable hôte.
      </p></dd><dt id="ECPG-SQL-DESCRIBE-SQLDA-NAME"><span class="term"><em class="replaceable"><code>nom_sqlda</code></em></span> <a href="#ECPG-SQL-DESCRIBE-SQLDA-NAME" class="id_link">#</a></dt><dd><p>
       Le nom d'une variable SQLDA.
      </p></dd></dl></div></div><div class="refsect1" id="id-1.7.5.20.8.5"><h2>Exemples</h2><pre class="programlisting">
EXEC SQL ALLOCATE DESCRIPTOR mydesc;
EXEC SQL PREPARE stmt1 FROM :sql_stmt;
EXEC SQL DESCRIBE stmt1 INTO SQL DESCRIPTOR mydesc;
EXEC SQL GET DESCRIPTOR mydesc VALUE 1 :charvar = NAME;
EXEC SQL DEALLOCATE DESCRIPTOR mydesc;
   </pre></div><div class="refsect1" id="id-1.7.5.20.8.6"><h2>Compatibilité</h2><p>
    <code class="command">DESCRIBE</code> est spécifié dans le standard SQL.
   </p></div><div class="refsect1" id="id-1.7.5.20.8.7"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="ecpg-sql-allocate-descriptor.html" title="ALLOCATE DESCRIPTOR">ALLOCATE DESCRIPTOR</a>, <a class="xref" href="ecpg-sql-get-descriptor.html" title="GET DESCRIPTOR">GET DESCRIPTOR</a></span></div></div></div></body></html>