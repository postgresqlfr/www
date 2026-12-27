---
title: "ALTER CONVERSION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER CONVERSION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterconversion.html">18</a> / <a href="../17/sql-alterconversion.html">17</a> / <strong>16</strong> / <a href="../15/sql-alterconversion.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-altercollation.html" title="ALTER COLLATION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterdatabase.html" title="ALTER DATABASE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER COLLATION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER DATABASE</td></tr></table></div><a id="SQL-ALTERCONVERSION"></a><div class="titlepage"></div><a id="id-1.9.3.6.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER CONVERSION</span>

<div class="pgContent"><p>ALTER CONVERSION — Modifier la définition d'une conversion</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ALTER CONVERSION <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER CONVERSION <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER CONVERSION <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
  </pre></div>

## Description { id="id-1.9.3.6.5" }

<div class="pgContent"><p>
   <code class="command">ALTER CONVERSION</code> modifie la définition d'une conversion.
  </p><p>
   Seul le propriétaire de la conversion peut utiliser <code class="command">ALTER
   CONVERSION</code>.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma de la
   conversion.
   Ces restrictions assurent que le changement de propriétaire ne va pas au-delà
   de ce qui peut être obtenu en supprimant et en re-créant la conversion.
   Toutefois, un superutilisateur peut changer le propriétaire de n'importe
   quelle conversion.
  </p></div>

## Paramètres { id="id-1.9.3.6.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la conversion.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la conversion.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire de la conversion.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nouveau schéma de la conversion.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.6.7" }

<div class="pgContent"><p>
   Renommer la conversion <code class="literal">iso_8859_1_to_utf8</code> en
   <code class="literal">latin1_to_unicode</code> :
   </p><pre class="programlisting">ALTER CONVERSION iso_8859_1_to_utf8 RENAME TO latin1_to_unicode;
   </pre><p>
  </p><p>
   Changer le propriétaire de la conversion
   <code class="literal">iso_8859_1_to_utf8</code> en <code class="literal">joe</code> :
   </p><pre class="programlisting">ALTER CONVERSION iso_8859_1_to_utf8 OWNER TO joe;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.6.8" }

<div class="pgContent"><p>
   Il n'y a pas d'instruction <code class="command">ALTER CONVERSION</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.6.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createconversion.html" title="CREATE CONVERSION"><span class="refentrytitle">CREATE CONVERSION</span></a>, <a class="xref" href="sql-dropconversion.html" title="DROP CONVERSION"><span class="refentrytitle">DROP CONVERSION</span></a></span></div>
