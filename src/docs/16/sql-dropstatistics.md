---
title: "DROP STATISTICS"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP STATISTICS</span><div class="supported-versions">Supported Versions: <a href="../18/sql-dropstatistics.html">18</a> / <a href="../17/sql-dropstatistics.html">17</a> / <strong>16</strong> / <a href="../15/sql-dropstatistics.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropserver.html" title="DROP SERVER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropsubscription.html" title="DROP SUBSCRIPTION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP SERVER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP SUBSCRIPTION</td></tr></table></div><a id="SQL-DROPSTATISTICS"></a><div class="titlepage"></div><a id="id-1.9.3.132.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP STATISTICS</span>

<div class="pgContent"><p>DROP STATISTICS — supprime une statistique étendue</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP STATISTICS [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.132.5" }

<div class="pgContent"><p>
   <code class="command">DROP STATISTICS</code> supprime le ou les objets statistiques
   étendues d'une base.  Seul le propriétaire de l'objet statistiques, le
   propriétaire du schéma ou un superutilisateur pour supprimer un objet
   statistique.
  </p></div>

## Paramètres { id="id-1.9.3.132.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne remonte pas d'erreur si l'objet statistiques n'existe pas.  Une note
      est affichée dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom (éventuellement qualifié du nom du schéma) de l'objet statistiques
      à supprimer.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code><br /></span><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Ces mots clés n'ont pas d'effet car il n'existe pas de dépendances pour
      les statistiques.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.132.7" }

<div class="pgContent"><p>
   Pour supprimer deux objets statistiques dans des schémas différents, sans
   échouer s'ils n'existent pas :

   </p><pre class="programlisting">
DROP STATISTICS IF EXISTS
    accounting.users_uid_creation,
    public.grants_user_role;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.132.8" }

<div class="pgContent"><p>
   Il n'y a pas de commande <code class="command">DROP STATISTICS</code> dans le standard
   SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.132.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterstatistics.html" title="ALTER STATISTICS"><span class="refentrytitle">ALTER STATISTICS</span></a>, <a class="xref" href="sql-createstatistics.html" title="CREATE STATISTICS"><span class="refentrytitle">CREATE STATISTICS</span></a></span></div>
