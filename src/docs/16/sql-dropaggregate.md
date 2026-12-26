<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DROP AGGREGATE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-drop-access-method.html" title="DROP ACCESS METHOD" /><link rel="next" href="sql-dropcast.html" title="DROP CAST" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP AGGREGATE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-drop-access-method.html" title="DROP ACCESS METHOD">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropcast.html" title="DROP CAST">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP ACCESS METHOD </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP CAST</td></tr></table></div><div class="refentry" id="SQL-DROPAGGREGATE"><div class="titlepage"></div><a id="id-1.9.3.104.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DROP AGGREGATE</span></h2><p>DROP AGGREGATE — Supprimer une fonction d'agrégat</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">DROP AGGREGATE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> ( <em class="replaceable"><code>signature_agrégat</code></em> ) [, ...] [ CASCADE | RESTRICT ]

<span class="phrase">where <em class="replaceable"><code>signature_agrégat</code></em> is:</span>

* |
[ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ] |
[ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ] ] ORDER BY [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ]

  </pre></div><div class="refsect1" id="id-1.9.3.104.5"><h2>Description</h2><p>
   <code class="command">DROP AGGREGATE</code> supprime une fonction d'agrégat.
   Pour exécuter cette commande, l'utilisateur courant doit être le
   propriétaire de la fonction.
  </p></div><div class="refsect1" id="id-1.9.3.104.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom de schéma) d'une fonction d'agrégat.
     </p></dd><dt><span class="term"><em class="replaceable"><code>mode_arg</code></em></span></dt><dd><p>
      Le mode d'un argument : <code class="literal">IN</code> ou <code class="literal">VARIADIC</code>.
      Si non précisé, la valeur par défaut est <code class="literal">IN</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_arg</code></em></span></dt><dd><p>
      Le nom d'un argument.
      Notez que <code class="command">DROP AGGREGATE</code> ne se préoccupe pas
      du nom de l'argument, puisque seul le type de donnée de l'argument est
      nécessaire pour déterminer l'identité de la fonction d'aggrégat.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_arg</code></em></span></dt><dd><p>
      Un type de données en entrée avec lequel la fonction d'agrégat opère.
      Pour référencer une fonction d'agrégat sans arguments, écrivez
      <code class="literal">*</code> à la place de la liste des spécifications d'argument.
      Pour référencer une fonction d'agrégat d'ensemble trié, écrivez
      <code class="literal">ORDER BY</code> entre les spécifications des arguments directs
      et des arguments agrégés.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Les objets qui dépendent de la fonction d'agrégat sont automatiquement
      supprimés, ainsi que tous les objets dépendants de ces objets (voir
      <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      La fonction d'agrégat n'est pas supprimée si un objet en dépend. Comportement par défaut.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.104.7"><h2>Notes</h2><p>
   Les syntaxes alternatives pour référencer des agrégats de tri d'ensemble
   sont décrits sur <a class="xref" href="sql-alteraggregate.html" title="ALTER AGGREGATE"><span class="refentrytitle">ALTER AGGREGATE</span></a>.
  </p></div><div class="refsect1" id="id-1.9.3.104.8"><h2>Exemples</h2><p>
   Supprimer la fonction d'agrégat <code class="literal">mamoyenne</code> pour le
   type <code class="type">integer</code> :
   </p><pre class="programlisting">DROP AGGREGATE mamoyenne(integer);
   </pre><p>
  </p><p>
   Pour supprimer la fonction d'agrégat d'ensemble hypothétique
   <code class="literal">monrang</code>, qui prend une liste arbitraire de colonnes pour
   le tri et une liste de comparaison des arguments directs :
   </p><pre class="programlisting">
DROP AGGREGATE monrang(VARIADIC "any" ORDER BY VARIADIC "any");
   </pre><p>
  </p><p>
   Pour supprimer plusieurs fonctions d'agrégat en une seule commande :
   </p><pre class="programlisting">
DROP AGGREGATE myavg(integer), myavg(bigint);
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.104.9"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">DROP AGGREGATE</code> dans le
   standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.104.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-alteraggregate.html" title="ALTER AGGREGATE"><span class="refentrytitle">ALTER AGGREGATE</span></a>, <a class="xref" href="sql-createaggregate.html" title="CREATE AGGREGATE"><span class="refentrytitle">CREATE AGGREGATE</span></a></span></div></div></div></body></html>