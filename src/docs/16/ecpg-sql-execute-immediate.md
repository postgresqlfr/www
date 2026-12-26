<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>EXECUTE IMMEDIATE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ecpg-sql-disconnect.html" title="DISCONNECT" /><link rel="next" href="ecpg-sql-get-descriptor.html" title="GET DESCRIPTOR" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-link"><a href="ecpg-sql-commands.html">Commandes SQL Embarquées</a></span> » <span class="breadcrumb-node">EXECUTE IMMEDIATE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-sql-disconnect.html" title="DISCONNECT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg-sql-commands.html" title="36.14. Commandes SQL Embarquées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-sql-get-descriptor.html" title="GET DESCRIPTOR">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DISCONNECT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> GET DESCRIPTOR</td></tr></table></div><div class="refentry" id="ECPG-SQL-EXECUTE-IMMEDIATE"><div class="titlepage"></div><div class="refnamediv"><h2>EXECUTE IMMEDIATE</h2><p>EXECUTE IMMEDIATE — prépare et exécute un ordre dynamique</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
EXECUTE IMMEDIATE <em class="replaceable"><code>chaine</code></em>
   </pre></div><div class="refsect1" id="id-1.7.5.20.10.3"><h2>Description</h2><p>
    <code class="command">EXECUTE IMMEDIATE</code> prépare et exécute
    immédiatement un ordre SQL spécifié dynamiquement, sans
    récupérer les enregistrements du résultat.
   </p></div><div class="refsect1" id="id-1.7.5.20.10.4"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt id="ECPG-SQL-EXECUTE-IMMEDIATE-STRING"><span class="term"><em class="replaceable"><code>chaine</code></em></span> <a href="#ECPG-SQL-EXECUTE-IMMEDIATE-STRING" class="id_link">#</a></dt><dd><p>
       Une chaîne littérale ou une variable hôte contenant l'ordre
       SQL à exécuter.
      </p></dd></dl></div></div><div class="refsect1" id="id-1.7.5.20.10.5"><h2>Notes</h2><p>
    Dans une utilisation typique, la <em class="replaceable"><code>chaîne</code></em>
    est une variable hôte référençant une chaîne contenant un ordre SQL
    dynamiquement construit. Le cas d'une chaîne littérale n'est pas très utile ;
    vous pouvez aussi bien écrire l'ordre SQL directement, sans saisir
    en plus <code class="command">EXECUTE IMMEDIATE</code>.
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
   </p></div><div class="refsect1" id="id-1.7.5.20.10.6"><h2>Exemples</h2><p>
    Voici un exemple qui exécute un ordre <code class="command">INSERT</code>
    en utilisant <code class="command">EXECUTE IMMEDIATE</code> et une variable
    hôte appelée <code class="varname">commande</code>:
    </p><pre class="programlisting">
sprintf(commande, "INSERT INTO test (name, amount, letter) VALUES ('db: ''r1''', 1, 'f')");
EXEC SQL EXECUTE IMMEDIATE :commande;
    </pre><p>
   </p></div><div class="refsect1" id="id-1.7.5.20.10.7"><h2>Compatibilité</h2><p>
    <code class="command">EXECUTE IMMEDIATE</code> est spécifié dans le standard SQL.
   </p></div></div></div></body></html>