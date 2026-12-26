<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>PREPARE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ecpg-sql-open.html" title="OPEN" /><link rel="next" href="ecpg-sql-set-autocommit.html" title="SET AUTOCOMMIT" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">PREPARE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-open.html" title="OPEN">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-set-autocommit.html" title="SET AUTOCOMMIT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">OPEN </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SET AUTOCOMMIT</td></tr></table></div><div class="refentry" id="ECPG-SQL-PREPARE"><div class="titlepage"></div><div class="refnamediv"><h2>PREPARE</h2><p>PREPARE — prépare un ordre pour son exécution</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
PREPARE <em class="replaceable"><code>nom_préparé</code></em> FROM <em class="replaceable"><code>chaîne</code></em>
   </pre></div><div class="refsect1" id="id-1.7.5.20.13.3"><h2>Description</h2><p>
    <code class="command">PREPARE</code> prépare l'exécution d'un ordre
    spécifié dynamiquement sous forme d'une chaîne. C'est différent
    des ordres SQL directs <a class="xref" href="sql-prepare.html" title="PREPARE"><span class="refentrytitle">PREPARE</span></a>, qui peuvent
    aussi être utilisés dans des programmes embarqués. La commande
    <a class="xref" href="sql-execute.html" title="EXECUTE"><span class="refentrytitle">EXECUTE</span></a> peut être utilisée pour exécuter
    les deux types de requêtes préparées.
   </p></div><div class="refsect1" id="id-1.7.5.20.13.4"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-PREPARE-PREPARED-NAME"><span class="term"><em class="replaceable"><code>nom_prepare</code></em></span> <a href="#ECPG-SQL-PREPARE-PREPARED-NAME" class="id_link">#</a></dt><dd><p>
       Un identifiant pour la requête préparée.
      </p></dd><dt id="ECPG-SQL-PREPARE-STRING"><span class="term"><em class="replaceable"><code>chaîne</code></em></span> <a href="#ECPG-SQL-PREPARE-STRING" class="id_link">#</a></dt><dd><p>
       Une chaîne littérale ou une variable hôte contenant un ordre
       SQL préparable, soit SELECT, INSERT, UPDATE ou DELETE.
       Utilisez des points d'interrogation (<code class="literal">?</code>)
       pour les valeurs de paramètres à fournir à l'exécution.
      </p></dd></dl></div></div><div class="refsect1" id="id-1.7.5.20.13.5"><h2>Notes</h2><p>
    Dans une utilisation type, la <em class="replaceable"><code>chaîne</code></em> est
    une référence de variable à une chaîne contenant l'ordre SQL dynamiquement
    construit. Le cas d'une chaîne littérale n'est pas très utile ;
    vous pouvez tout autant écrire un ordre SQL direct <code class="command">PREPARE</code>.
   </p><p>
    Si vous utilisez une chaîne littérale, gardez à l'esprit que tout
    guillemet que vous souhaitez inclure dans l'ordre SQL doit être écrit
    avec des caractères d'échappement octal (<code class="literal">\042</code>) et non pas
    les idiomes habituels C <code class="literal">\"</code>. En effet, la chaîne est dans
    une section <code class="literal">EXEC SQL</code>, donc l'analyseur grammatical ECPG
    l'analyse suivant les règles SQL et non pas les règles C. Toute
    barre oblique inverse (<span class="quote">« <span class="quote">backslash</span> »</span>) sera plus tard
    gérée en suivant les règles C ; mais <code class="literal">\"</code> provoque
    une erreur de syntaxe immédiate parce qu'il est vu comme une fin de
    litéral.
   </p></div><div class="refsect1" id="id-1.7.5.20.13.6"><h2>Exemples</h2><pre class="programlisting">
char *stmt = "SELECT * FROM test1 WHERE a = ? AND b = ?";

EXEC SQL ALLOCATE DESCRIPTOR outdesc;
EXEC SQL PREPARE foo FROM :stmt;

EXEC SQL EXECUTE foo USING SQL DESCRIPTOR indesc INTO SQL DESCRIPTOR outdesc;
   </pre></div><div class="refsect1" id="id-1.7.5.20.13.7"><h2>Compatibilité</h2><p>
    <code class="command">PREPARE</code> est spécifié dans le standard SQL.
   </p></div><div class="refsect1" id="id-1.7.5.20.13.8"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="ecpg-sql-connect.html" title="CONNECT">CONNECT</a>, <a class="xref" href="ecpg-sql-disconnect.html" title="DISCONNECT">DISCONNECT</a></span></div></div></div></body></html>