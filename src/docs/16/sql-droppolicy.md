---
title: "DROP POLICY"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP POLICY</span><div class="supported-versions">Supported Versions: <a href="../18/sql-droppolicy.html">18</a> / <a href="../17/sql-droppolicy.html">17</a> / <strong>16</strong> / <a href="../15/sql-droppolicy.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-drop-owned.html" title="DROP OWNED">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropprocedure.html" title="DROP PROCEDURE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP OWNED </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP PROCEDURE</td></tr></table></div><a id="SQL-DROPPOLICY"></a><div class="titlepage"></div><a id="id-1.9.3.123.1" class="indexterm"></a></div>

## <span class="refentrytitle">DROP POLICY</span>

<div class="pgContent"><p>DROP POLICY — supprimer une politique de sécurité définie pour une
   table</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
DROP POLICY [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>nom_table</code></em> [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.123.5" }

<div class="pgContent"><p>
   <code class="command">DROP POLICY</code> supprime la politique de sécurité de la table
   spécifiée.
   Notez bien, si la dernière politique est supprimée pour une table et
   que le niveau de sécurité est toujours activé, alors la politique par défaut
   (tout empêcher) est appliquée : plus aucune ligne n'est accessible ou
   modifiable.
   La commande <code class="literal">ALTER TABLE ... DISABLE ROW LEVEL SECURITY
   </code> peut être utilisée pour désactiver la politique
   de sécurité pour une table, indépendamment du fait que des
   politiques existent ou pas pour cette table.
  </p></div>

## Paramètres { id="id-1.9.3.123.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Permet de ne pas générer d'erreur si la politique n'existe pas alors
      que l'on tente de la supprimer. Une notification est simplement
      renvoyée dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Nom de la politique à supprimer.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Nom de la table (éventuellement qualifiée par le schéma) de la
      table pour laquelle la politique est définie.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code><br /></span><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Ces mots clés n'ont pas d'effet car il n'y a pas de dépendances sur les
      politiques de sécurité.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.123.7" }

<div class="pgContent"><p>
   Suppression d'une politique nommée <code class="literal">p1</code> d'une table
   nommée <code class="literal">ma_table</code> :

   </p><pre class="programlisting">
DROP POLICY p1 ON ma_table;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.123.8" }

<div class="pgContent"><p>
   <code class="command">DROP POLICY</code> est une extension <span class="productname">
    PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.123.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createpolicy.html" title="CREATE POLICY"><span class="refentrytitle">CREATE POLICY</span></a>, <a class="xref" href="sql-alterpolicy.html" title="ALTER POLICY"><span class="refentrytitle">ALTER POLICY</span></a></span></div>
