<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER AGGREGATE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-abort.html" title="ABORT" /><link rel="next" href="sql-altercollation.html" title="ALTER COLLATION" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER AGGREGATE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-abort.html" title="ABORT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altercollation.html" title="ALTER COLLATION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ABORT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER COLLATION</td></tr></table></div><div class="refentry" id="SQL-ALTERAGGREGATE"><div class="titlepage"></div><a id="id-1.9.3.4.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER AGGREGATE</span></h2><p>ALTER AGGREGATE — Modifier la définition d'une fonction d'agrégat</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">ALTER AGGREGATE <em class="replaceable"><code>nom</code></em> ( <em class="replaceable"><code>signature_agrégat</code></em> ) RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER AGGREGATE <em class="replaceable"><code>nom</code></em> ( <em class="replaceable"><code>signature_agrégat</code></em> )
                OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER AGGREGATE <em class="replaceable"><code>nom</code></em> ( <em class="replaceable"><code>signature_agrégat</code></em> ) SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>

  <span class="phrase">où <em class="replaceable"><code>signature_agrégat</code></em> correspond à :</span>

* |
[ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ] |
[ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ] ] ORDER BY [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ]

  </pre></div><div class="refsect1" id="id-1.9.3.4.5"><h2>Description</h2><p>
   <code class="command">ALTER AGGREGATE</code> change la définition d'une fonction
   d'agrégat.
  </p><p>
   Seul le propriétaire de la fonction d'agrégat peut utiliser <code class="command">ALTER
   AGGREGATE</code>. Pour modifier le schéma d'une fonction d'agrégat, il est
   nécessaire de posséder le droit <code class="literal">CREATE</code> sur le nouveau
   schéma.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et
   le rôle doit avoir le droit <code class="literal">CREATE</code> sur le schéma de la
   fonction d'agrégat.
   Ces restrictions assurent que la modification du propriétaire ne
   permet pas d'aller au-delà de ce que permet la suppression et la recréation
   d'une fonction d'agrégat. Toutefois, un superutilisateur peut modifier le
   propriétaire de n'importe quelle fonction d'agrégat.
  </p></div><div class="refsect1" id="id-1.9.3.4.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de la fonction
      d'agrégat.
     </p></dd><dt><span class="term"><em class="replaceable"><code>mode_arg</code></em></span></dt><dd><p>
      Le mode d'un argument : <code class="literal">IN</code> ou
      <code class="literal">VARIADIC</code>. La valeur par défaut est
      <code class="literal">IN</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_arg</code></em></span></dt><dd><p>
      Le nom d'un argument. Notez que <code class="command">ALTER AGGREGATE</code> ne
      fait pas réellement attention aux noms des arguments car seuls les types
      de données des arguments sont nécessaires pour déterminer l'identité de la
      fonction d'agrégat.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_arg</code></em></span></dt><dd><p>
      Un type de données en entrée sur lequel la fonction d'agrégat opère. Pour
      référencer une fonction d'agrégat sans argument, écrivez
      <code class="literal">*</code> à la place de la liste des arguments. Pour
      référencer une fonction d'agrégat avec ensemble trié, ajoutez
      <code class="literal">ORDER BY</code> entre les spécifications des arguments direct
      et agrégé.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la fonction d'agrégat.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire de la fonction d'agrégat.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schema</code></em></span></dt><dd><p>
      Le nouveau schéma de la fonction d'agrégat.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.4.7"><h2>Notes</h2><p>
   La syntaxe recommandée pour référencer un agrégat dont l'ensemble est trié
   revient à écrire <code class="literal">ORDER BY</code> entre les spécifications de
   l'argument direct et de l'argument agrégé, dans le même style que <a class="link" href="sql-createaggregate.html" title="CREATE AGGREGATE"><code class="command">CREATE AGGREGATE</code></a>.
   Néanmoins, cela fonctionnera aussi d'omettre <code class="literal">ORDER BY</code> en
   plaçant uniquement les spécifications de l'argument direct et de l'argument
   agrégé. Dans cette forme abréviée, si <code class="literal">VARIADIC "any"</code> a été
   utilisé à la fois dans l'argument direct et l'argument agrégé, écrire
   <code class="literal">VARIADIC "any"</code> seulement une fois.
  </p></div><div class="refsect1" id="id-1.9.3.4.8"><h2>Exemples</h2><p>
   Renommer la fonction d'agrégat <code class="literal">mamoyenne</code> de type
   <code class="type">integer</code> en <code class="literal">ma_moyenne</code> :
   </p><pre class="programlisting">ALTER AGGREGATE mamoyenne(integer) RENAME TO ma_moyenne;
   </pre><p>
  </p><p>
   Changer le propriétaire de la fonction d'agrégat <code class="literal">mamoyenne</code>
   de type <code class="type">integer</code> en <code class="literal">joe</code> :
   </p><pre class="programlisting">ALTER AGGREGATE mamoyenne(integer) OWNER TO joe;
   </pre><p>
  </p><p>
   Pour déplacer l'agrégat <code class="literal">mon_pourcentage</code> dont l'argument
   direct est de type <code class="type">float8</code> et l'argument agrégé de type
   <code class="type">integer</code> dans le schéma <code class="literal">mon_schema</code> :
   </p><pre class="programlisting">ALTER AGGREGATE mamoyenne(integer) SET SCHEMA mon_schema;
ALTER AGGREGATE mon_pourcentage(float8 ORDER BY integer) SET SCHEMA mon_schema;
   </pre><p>
   Ceci fonctionne aussi :
   </p><pre class="programlisting">
ALTER AGGREGATE mon_pourcentage(float8, integer) SET SCHEMA mon_schema;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.4.9"><h2>Compatibilité</h2><p>
   Il n'y a pas de commande <code class="command">ALTER AGGREGATE</code> dans le standard
   SQL.
  </p></div><div class="refsect1" id="id-1.9.3.4.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createaggregate.html" title="CREATE AGGREGATE"><span class="refentrytitle">CREATE AGGREGATE</span></a>, <a class="xref" href="sql-dropaggregate.html" title="DROP AGGREGATE"><span class="refentrytitle">DROP AGGREGATE</span></a></span></div></div></div></body></html>