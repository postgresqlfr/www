---
title: "ALTER OPERATOR CLASS"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER OPERATOR CLASS</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alteropclass.html">18</a> / <a href="../17/sql-alteropclass.html">17</a> / <a href="../16/sql-alteropclass.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alteroperator.html" title="ALTER OPERATOR">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alteropfamily.html" title="ALTER OPERATOR FAMILY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER OPERATOR </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER OPERATOR FAMILY</td></tr></table></div><a id="SQL-ALTEROPCLASS"></a><div class="titlepage"></div><a id="id-1.9.3.21.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER OPERATOR CLASS</span>

<div class="pgContent"><p>ALTER OPERATOR CLASS — Modifier la définition d'une classe d'opérateurs</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ALTER OPERATOR CLASS <em class="replaceable"><code>nom</code></em> USING <em class="replaceable"><code>méthode_indexage</code></em>
    RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>

ALTER OPERATOR CLASS <em class="replaceable"><code>nom</code></em> USING <em class="replaceable"><code>méthode_indexage</code></em>
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }

ALTER OPERATOR CLASS <em class="replaceable"><code>nom</code></em> USING <em class="replaceable"><code>méthode_indexage</code></em>
    SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em></pre></div>

## Description { id="id-1.9.3.21.5" }

<div class="pgContent"><p>
   <code class="command">ALTER OPERATOR CLASS</code> modifie la définition d'une classe
   d'opérateur.
  </p><p>
   Seul le propriétaire de la classe d'opérateur peut utiliser <code class="command">ALTER
   OPERATOR CLASS</code>. Pour modifier le propriétaire, il est obligatoire
   d'être un membre direct ou indirect du nouveau rôle propriétaire. Ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma de la classe
   d'opérateur.  Ces restrictions assurent que la modification du propriétaire
   produise le même effet que celui obtenu par la suppression et la re-création
   de la classe d'opérateur ; néanmoins, un superutilisateur peut modifier
   le propriétaire de n'importe quelle classe d'opérateur.
  </p></div>

## Paramètres { id="id-1.9.3.21.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'une classe d'opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>méthode_indexage</code></em></span></dt><dd><p>
      Le nom de la méthode d'indexage à laquelle associer la classe d'opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la classe d'opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire de la classe d'opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nouveau schéma de la classe d'opérateur.
     </p></dd></dl></div></div>

## Compatibilité { id="id-1.9.3.21.7" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">ALTER OPERATOR CLASS</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.21.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createopclass.html" title="CREATE OPERATOR CLASS"><span class="refentrytitle">CREATE OPERATOR CLASS</span></a>, <a class="xref" href="sql-dropopclass.html" title="DROP OPERATOR CLASS"><span class="refentrytitle">DROP OPERATOR CLASS</span></a>, <a class="xref" href="sql-alteropfamily.html" title="ALTER OPERATOR FAMILY"><span class="refentrytitle">ALTER OPERATOR FAMILY</span></a></span></div>
