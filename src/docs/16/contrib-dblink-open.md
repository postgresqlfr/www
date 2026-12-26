<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>dblink_open</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="contrib-dblink-exec.html" title="dblink_exec" /><link rel="next" href="contrib-dblink-fetch.html" title="dblink_fetch" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_open</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-exec.html" title="dblink_exec">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dblink.html" title="F.12. dblink  --  se connecter à d'autres bases de données PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-fetch.html" title="dblink_fetch">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_exec </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_fetch</td></tr></table></div><div class="refentry" id="CONTRIB-DBLINK-OPEN"><div class="titlepage"></div><a id="id-1.11.7.23.10.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">dblink_open</span></h2><p>dblink_open — ouvre un curseur sur une base de données distante</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
    dblink_open(text cursorname, text sql [, bool fail_on_error]) returns text
    dblink_open(text connname, text cursorname, text sql [, bool fail_on_error]) returns text
   </pre></div><div class="refsect1" id="id-1.11.7.23.10.5"><h2>Description</h2><p>
    <code class="function">dblink_open()</code> ouvre un curseur sur une base de
    données distante. Le curseur peut ensuite être manipulé avec
    <code class="function">dblink_fetch()</code> et
    <code class="function">dblink_close()</code>.
   </p></div><div class="refsect1" id="id-1.11.7.23.10.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Le nom de la connexion à utiliser ; ce paramètre doit être omis
       pour utiliser une connexion sans nom.
      </p></dd><dt><span class="term"><em class="parameter"><code>cursorname</code></em></span></dt><dd><p>
       Nom à affecter au curseur.
      </p></dd><dt><span class="term"><em class="parameter"><code>sql</code></em></span></dt><dd><p>
       L'instruction <code class="command">SELECT</code> à exécuter sur l'hôte distant,
       par exemple <code class="literal">SELECT * FROM pg_class</code>.
      </p></dd><dt><span class="term"><em class="parameter"><code>fail_on_error</code></em></span></dt><dd><p>
       Si true (valeur par défaut en cas d'omission), une erreur distante
       est reportée localement comme une erreur locale. Dans le cas contraire, un
       message d'erreur distant est traité localement comme un message de type
       NOTICE, et la valeur de retour de la fonction est positionné à
       <code class="literal">ERROR</code>.
      </p></dd></dl></div></div><div class="refsect1" id="id-1.11.7.23.10.7"><h2>Valeur de retour</h2><p>
    Renvoie le statut, soit <code class="literal">OK</code> soit
    <code class="literal">ERROR</code>.
   </p></div><div class="refsect1" id="id-1.11.7.23.10.8"><h2>Notes</h2><p>
    Puisqu'un curseur ne peut persister qu'au sein d'une transaction,
    <code class="function">dblink_open</code> lance un bloc de transaction explicite
    (<code class="command">BEGIN</code>) côté distant, si le côté distant n'est
    pas déjà à l'intérieur d'une transaction. Cette transaction est refermée
    à l'exécution de l'instruction <code class="function">dblink_close</code>.
    Si <code class="function">dblink_exec</code> est utilisée
    pour modifier les données entre <code class="function">dblink_open</code> et
    <code class="function">dblink_close</code>, et qu'une erreur survient ou
    que <code class="function">dblink_disconnect</code> est utilisé avant
    <code class="function">dblink_close</code>, les modifications <span class="emphasis"><em>sont
     perdues</em></span> car la transaction est annulée.
   </p></div><div class="refsect1" id="id-1.11.7.23.10.9"><h2>Exemple</h2><pre class="screen">
SELECT dblink_connect('dbname=postgres options=-csearch_path=');
 dblink_connect
----------------
 OK
(1 row)

SELECT dblink_open('foo', 'select proname, prosrc from pg_proc');
 dblink_open
-------------
 OK
(1 row)
   </pre></div></div></div></body></html>