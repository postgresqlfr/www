---
title: "ALTER SCHEMA"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER SCHEMA</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterschema.html">18</a> / <a href="../17/sql-alterschema.html">17</a> / <strong>16</strong> / <a href="../15/sql-alterschema.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterrule.html" title="ALTER RULE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altersequence.html" title="ALTER SEQUENCE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER RULE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER SEQUENCE</td></tr></table></div><a id="SQL-ALTERSCHEMA"></a><div class="titlepage"></div><a id="id-1.9.3.29.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER SCHEMA</span>

<div class="pgContent"><p>ALTER SCHEMA — Modifier la définition d'un schéma</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ALTER SCHEMA <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER SCHEMA <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
  </pre></div>

## Description { id="id-1.9.3.29.5" }

<div class="pgContent"><p>
   <code class="command">ALTER SCHEMA</code> modifie la définition d'un schéma.
  </p><p>
   Seul le propriétaire du schéma peut utiliser <code class="command">ALTER SCHEMA</code>.
   Pour renommer le schéma, le droit <code class="literal">CREATE</code> sur la base est
   obligatoire. Pour modifier le propriétaire, il faut <code class="literal">SET ROLE</code>
   vers le nouveau rôle propriétaire et ce rôle doit avoir le droit
   <code class="literal">CREATE</code> sur la base (les superutilisateurs ont
   automatiquement ces droits).
  </p></div>

## Paramètres { id="id-1.9.3.29.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du schéma.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom du schéma. Il ne peut pas commencer par
      <code class="literal">pg_</code>, noms réservés aux schémas système.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire du schéma.
     </p></dd></dl></div></div>

## Compatibilité { id="id-1.9.3.29.7" }

<div class="pgContent"><p>
   Il n'existe pas de relation <code class="command">ALTER SCHEMA</code> dans le standard
   SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.29.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createschema.html" title="CREATE SCHEMA"><span class="refentrytitle">CREATE SCHEMA</span></a>, <a class="xref" href="sql-dropschema.html" title="DROP SCHEMA"><span class="refentrytitle">DROP SCHEMA</span></a></span></div>
