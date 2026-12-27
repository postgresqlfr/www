---
title: "DROP TABLESPACE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP TABLESPACE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-droptablespace.html">18</a> / <a href="../17/sql-droptablespace.html">17</a> / <a href="../16/sql-droptablespace.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droptable.html" title="DROP TABLE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droptsconfig.html" title="DROP TEXT SEARCH CONFIGURATION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP TABLE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP TEXT SEARCH CONFIGURATION</td></tr></table></div><a id="SQL-DROPTABLESPACE"></a><div class="titlepage"></div><a id="id-1.9.3.135.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP TABLESPACE</span>

<div class="pgContent"><p>DROP TABLESPACE — Supprimer un tablespace</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">DROP TABLESPACE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
  </pre></div>

## Description { id="id-1.9.3.135.5" }

<div class="pgContent"><p>
   <code class="command">DROP TABLESPACE</code> supprime un tablespace du système.
  </p><p>
   Un tablespace ne peut être supprimé que par son propriétaire ou par
   un superutilisateur. Le tablespace doit être vide de tout objet de
   base de données avant sa suppression.
   Même si le tablespace ne contient plus d'objets de la base de données
   courante, il est possible que des objets d'autres bases de données
   l'utilisent. De plus, si le tablespace se trouve parmi les tablespaces du
   paramètre <a class="xref" href="runtime-config-client.html#GUC-TEMP-TABLESPACES">temp_tablespaces</a> d'une session active, la
   commande <code class="command">DROP</code> pourrait échouer à cause de fichiers
   temporaires stockés dans le tablespace.
  </p></div>

## Paramètres { id="id-1.9.3.135.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du tablespace.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.135.7" }

<div class="pgContent"><p>
   <code class="command">DROP TABLESPACE</code> ne peut pas être exécuté à l'intérieur
   d'un bloc de transactions.
  </p></div>

## Exemples { id="id-1.9.3.135.8" }

<div class="pgContent"><p>
   Supprimer le tablespace <code class="literal">mes_affaires</code> :
   </p><pre class="programlisting">DROP TABLESPACE mes_affaires;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.135.9" }

<div class="pgContent"><p>
   <code class="command">DROP TABLESPACE</code> est une extension <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.135.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createtablespace.html" title="CREATE TABLESPACE"><span class="refentrytitle">CREATE TABLESPACE</span></a>, <a class="xref" href="sql-altertablespace.html" title="ALTER TABLESPACE"><span class="refentrytitle">ALTER TABLESPACE</span></a></span></div>
