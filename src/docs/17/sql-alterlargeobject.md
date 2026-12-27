---
title: "ALTER LARGE OBJECT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER LARGE OBJECT</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterlargeobject.html">18</a> / <strong>17</strong> / <a href="../16/sql-alterlargeobject.html">16</a> / <a href="../15/sql-alterlargeobject.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterlanguage.html" title="ALTER LANGUAGE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altermaterializedview.html" title="ALTER MATERIALIZED VIEW">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER LANGUAGE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER MATERIALIZED VIEW</td></tr></table></div><a id="SQL-ALTERLARGEOBJECT"></a><div class="titlepage"></div><a id="id-1.9.3.18.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER LARGE OBJECT</span>

<div class="pgContent"><p>ALTER LARGE OBJECT — Modifier la définition d'un Large Object</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER LARGE OBJECT <em class="replaceable"><code>oid_large_object</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
  </pre></div>

## Description { id="id-1.9.3.18.5" }

<div class="pgContent"><p>
   <code class="command">ALTER LARGE OBJECT</code> modifie la définition d'un Large
   Object.
  </p><p>
   Le Large Object doit vous appartenir pour utiliser <code class="command">ALTER LARGE
   OBJECT</code>.
   Pour modifier le propriétaire, vous devez aussi être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire.
   (Néanmoins, un
   superutilisateur peut modifier tout Large Object.) Actuellement, la seule
   fonctionnalité de cette instruction est le changement du propriétaire, donc
   ces deux restrictions s'appliquent toujours.
  </p></div>

## Paramètres { id="id-1.9.3.18.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>oid_large_object</code></em></span></dt><dd><p>
      OID d'un Large Object à modifier
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire du Large Object
     </p></dd></dl></div></div>

## Compatibilité { id="id-1.9.3.18.7" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">ALTER LARGE OBJECT</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.18.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="largeobjects.html" title="Chapitre 33. Large Objects">Chapitre 33</a></span></div>
