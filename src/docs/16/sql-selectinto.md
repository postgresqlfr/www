<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SELECT INTO</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-select.html" title="SELECT" /><link rel="next" href="sql-set.html" title="SET" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SELECT INTO</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-select.html" title="SELECT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-set.html" title="SET">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SELECT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SET</td></tr></table></div><div class="refentry" id="SQL-SELECTINTO"><div class="titlepage"></div><a id="id-1.9.3.173.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SELECT INTO</span></h2><p>SELECT INTO — définit une nouvelle table à partir des résultats d'une
   requête</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">[ WITH [ RECURSIVE ] <em class="replaceable"><code>requête_with</code></em> [, ...] ]
SELECT [ ALL | DISTINCT [ ON ( <em class="replaceable"><code>expression</code></em> [, ...] ) ] ]
   [ { * | <em class="replaceable"><code>expression</code></em> [ [ AS ] <em class="replaceable"><code>nom_sortie</code></em> ] } [, ...] ]
    INTO [ TEMPORARY | TEMP | UNLOGGED ] [ TABLE ] <em class="replaceable"><code>nouvelle_table</code></em>
    [ FROM <em class="replaceable"><code>élément_from</code></em> [, ...] ]
    [ WHERE <em class="replaceable"><code>condition</code></em> ]
    [ GROUP BY <em class="replaceable"><code>expression</code></em> [, ...] ]
    [ HAVING <em class="replaceable"><code>condition</code></em> ]
    [ WINDOW <em class="replaceable"><code>nom_window</code></em> AS ( <em class="replaceable"><code>définition_window</code></em> ) [, ...] ]
    [ { UNION | INTERSECT | EXCEPT } [ ALL | DISTINCT ] <em class="replaceable"><code>select</code></em> ]
    [ ORDER BY <em class="replaceable"><code>expression</code></em> [ ASC | DESC | USING <em class="replaceable"><code>opérateur</code></em> ] [, ...] ]
    [ LIMIT { <em class="replaceable"><code>nombre</code></em> | ALL } ]
    [ OFFSET <em class="replaceable"><code>début</code></em> [ ROW | ROWS ] ]
    [ FETCH { FIRST | NEXT } [ <em class="replaceable"><code>nombre</code></em> ] { ROW | ROWS } ONLY ]
    [ FOR { UPDATE | SHARE } [ OF <em class="replaceable"><code>nomtable</code></em> [, ...] ] [ NOWAIT ] [...] ]
  </pre></div><div class="refsect1" id="id-1.9.3.173.5"><h2>Description</h2><p>
   <code class="command">SELECT INTO</code> crée une nouvelle table en la remplissant
   avec des données récupérées par une requête. Les données ne sont pas
   renvoyées au client comme le fait habituellement l'instruction
   <code class="command">SELECT</code>. Les nouvelles colonnes de la table ont les noms
   et les types de données associés avec les colonnes en sortie du
   <code class="command">SELECT</code>.
  </p></div><div class="refsect1" id="id-1.9.3.173.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">TEMPORARY</code> ou <code class="literal">TEMP</code></span></dt><dd><p>
      Si spécifié, la table est créée comme une table temporaire. Référez-vous
      à <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a> pour plus de détails.
     </p></dd><dt><span class="term"><code class="literal">UNLOGGED</code></span></dt><dd><p>
      Si spécifié, la table est créée comme une table non tracée dans les
      journaux de transactions. Voir <a class="xref" href="sql-createtable.html" title="CREATE TABLE"><span class="refentrytitle">CREATE TABLE</span></a> pour
      plus de détails.
     </p></dd><dt><span class="term"><em class="replaceable"><code>new_table</code></em></span></dt><dd><p>
      Le nom de la table à créer (pouvant être qualifié par le nom du schéma).
     </p></dd></dl></div><p>
   Tous les autres paramètres sont décrits en détail dans <a class="xref" href="sql-select.html" title="SELECT"><span class="refentrytitle">SELECT</span></a>.
  </p></div><div class="refsect1" id="id-1.9.3.173.7"><h2>Notes</h2><p>
   <a class="link" href="sql-createtableas.html" title="CREATE TABLE AS"><code class="command">CREATE TABLE AS</code></a>
   est fonctionnellement équivalent à
   <code class="command">SELECT INTO</code>. <code class="command">CREATE TABLE AS</code> est la
   syntaxe recommandée car cette forme de <code class="command">SELECT INTO</code> n'est
   pas disponible dans <span class="application">ECPG</span> ou
   <span class="application">PL/pgSQL</span>. En effet, ils interprètent la clause
   <code class="literal">INTO</code> différemment. De plus, <code class="command">CREATE TABLE
    AS</code> offre un ensemble de fonctionnalités plus important que celui
   de <code class="command">SELECT INTO</code>.
  </p><p>
   En contraste à <code class="command">CREATE TABLE AS</code>, <code class="command">SELECT
    INTO</code> ne permet pas de spécifier les propriétés telles que la
   méthode d'accès à la table avec <a class="xref" href="sql-createtable.html#SQL-CREATETABLE-METHOD"><code class="literal">USING <em class="replaceable"><code>method</code></em></code></a>
   ou le tablespace de la table avec <a class="xref" href="sql-createtable.html#SQL-CREATETABLE-TABLESPACE"><code class="literal">TABLESPACE <em class="replaceable"><code>nom_tablespace</code></em></code></a>. Utilisez
   <code class="command">CREATE TABLE AS</code> si nécessaire. De ce fait, la méthode d'accès
   par défaut de la table est choisie pour la nouvelle table. Voir <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TABLE-ACCESS-METHOD">default_table_access_method</a> pour plus d'informations.
  </p></div><div class="refsect1" id="id-1.9.3.173.8"><h2>Exemples</h2><p>
   Crée une nouvelle table <code class="literal">films_recent</code> ne contenant que
   les entrées récentes de la table <code class="literal">films</code> :

   </p><pre class="programlisting">SELECT * INTO films_recent FROM films WHERE date_prod &gt;= '2002-01-01';
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.173.9"><h2>Compatibilité</h2><p>
   Le standard SQL utilise <code class="command">SELECT INTO</code> pour représenter la
   sélection de valeurs dans des variables scalaires d'un programme hôte
   plutôt que la création d'une nouvelle table. Ceci est en fait
   l'utilisation trouvée dans <span class="application">ECPG</span> (voir <a class="xref" href="ecpg.html" title="Chapitre 36. ECPG -- SQL embarqué en C">Chapitre 36</a>) et dans <span class="application">PL/pgSQL</span> (voir <a class="xref" href="plpgsql.html" title="Chapitre 43. PL/pgSQL -- Langage de procédures SQL">Chapitre 43</a>). L'usage de <span class="productname">PostgreSQL</span> de
   <code class="command">SELECT INTO</code> pour représenter une création de table est
   historique. Certaines autres implémentations SQL utilisent aussi
   <code class="command">SELECT INTO</code> de cette façon (mais la plupart des
   implémentations SQL acceptent <code class="command">CREATE TABLE AS</code> à la
   place). En dehors de ces considérations de compatibilité, il est
   préférable d'utiliser <code class="command">CREATE TABLE AS</code> dans un nouveau
   programme.
  </p></div><div class="refsect1" id="id-1.9.3.173.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createtableas.html" title="CREATE TABLE AS"><span class="refentrytitle">CREATE TABLE AS</span></a></span></div></div></div></body></html>