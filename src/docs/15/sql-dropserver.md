---
title: "DROP SERVER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP SERVER</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropserver.html">18</a> / <a href="../17/sql-dropserver.html">17</a> / <a href="../16/sql-dropserver.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropsequence.html" title="DROP SEQUENCE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropstatistics.html" title="DROP STATISTICS">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP SEQUENCE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP STATISTICS</td></tr></table></div><a id="SQL-DROPSERVER"></a><div class="titlepage"></div><a id="id-1.9.3.131.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP SERVER</span>

<div class="pgContent"><p>DROP SERVER — Supprimer un descripteur de serveur distant</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP SERVER [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.131.5" }

<div class="pgContent"><p>
   <code class="command">DROP SERVER</code> supprime un descripteur de serveur distant
   existant. Pour exécuter cette commande, l'utilisateur courant doit être le
   propriétaire du serveur.
  </p></div>

## Paramètres { id="id-1.9.3.131.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne génère pas d'erreur si le serveur n'existe pas. Un avertissement est
      émis dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Nom d'un serveur existant.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets dépendant du serveur (tels que les
      correspondances d'utilisateur), ainsi que tous les objets dépendants de
      ces objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse de supprimer le serveur si des objets en dépendent. C'est le cas
      par défaut.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.131.7" }

<div class="pgContent"><p>
   Supprimer un serveur <code class="literal">truc</code> s'il existe :
   </p><pre class="programlisting">
DROP SERVER IF EXISTS truc;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.131.8" }

<div class="pgContent"><p>
   <code class="command">DROP SERVER</code> est conforme à la norme ISO/IEC 9075-9
   (SQL/MED). La clause <code class="literal">IF EXISTS</code> est une extension
   <span class="productname">PostgreSQL</span> .
  </p></div>

## Voir aussi { id="id-1.9.3.131.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createserver.html" title="CREATE SERVER"><span class="refentrytitle">CREATE SERVER</span></a>, <a class="xref" href="sql-alterserver.html" title="ALTER SERVER"><span class="refentrytitle">ALTER SERVER</span></a></span></div>
