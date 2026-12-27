---
title: "ALTER POLICY"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER POLICY</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterpolicy.html">18</a> / <a href="../17/sql-alterpolicy.html">17</a> / <strong>16</strong> / <a href="../15/sql-alterpolicy.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alteropfamily.html" title="ALTER OPERATOR FAMILY">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterprocedure.html" title="ALTER PROCEDURE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER OPERATOR FAMILY </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER PROCEDURE</td></tr></table></div><a id="SQL-ALTERPOLICY"></a><div class="titlepage"></div><a id="id-1.9.3.23.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER POLICY</span>

<div class="pgContent"><p>ALTER POLICY — modifie la définition du niveau d'ordre de la politique de sécurité</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER POLICY <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>nom_table</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>

ALTER POLICY <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>nom_table</code></em>
    [ TO { <em class="replaceable"><code>nom_rôle</code></em> | PUBLIC | CURRENT_ROLE | CURRENT_USER | SESSION_USER } [, ...] ]
    [ USING ( <em class="replaceable"><code>expression_USING</code></em> ) ]
    [ WITH CHECK ( <em class="replaceable"><code>expression_CHECK</code></em> ) ]
  </pre></div>

## Description { id="id-1.9.3.23.5" }

<div class="pgContent"><p>
   <code class="command">ALTER POLICY</code> modifie la définition du niveau d'ordre
   existant de la politique de sécurité. Il est à noter que <code class="command">ALTER
   POLICY</code> autorise uniquement l'ensemble des rôles auquel la politique
   de sécurité s'applique et uniquement la modification des expressions
   <code class="literal">USING</code> et <code class="literal">WITH CHECK</code>. Pour changer
   d'autres propriétés d'une politique de sécurité, comme la commande à laquelle
   elle s'applique ou si elle est permissive ou restrictive, la politique de
   sécurité doit être supprimée et recrée.
  </p><p>
   Pour vous servir de la commande <code class="command">ALTER POLICY</code>, vous devez
   être propriétaire de la table à laquelle cette politique s'applique.
  </p><p>
   Dans la deuxième forme de <code class="command">ALTER POLICY</code>, la liste des
   rôles, <em class="replaceable"><code>expression_USING</code></em> et
   <em class="replaceable"><code>expression_CHECK</code></em> sont remplacés
   de manière indépendante s'ils sont spécifiés. Lorsqu'une des clauses n'est
   pas spécifiée, la partie correspondante dans la politique de sécurité n'est
   pas modifiée.
  </p></div>

## Paramètres { id="id-1.9.3.23.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la politique existante à modifier.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom de la table sur laquelle la politique est appliquée (éventuellement
      qualifiée par le schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la politique.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_rôle</code></em></span></dt><dd><p>
      Le ou les rôle(s) auxquels la politique s'applique. Plusieurs rôles
      peuvent être spécifiés en une fois. Pour appliquer la politique à tous les
      rôles, vous pouvez utiliser <code class="literal">PUBLIC</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>expression_USING</code></em>
    </span></dt><dd><p>
      Expression définie pour la clause <code class="literal">USING</code> de la
      politique. Voir <a class="xref" href="sql-createpolicy.html" title="CREATE POLICY"><span class="refentrytitle">CREATE POLICY</span></a> pour plus de détails.
     </p></dd><dt><span class="term"><em class="replaceable"><code>expression_CHECK</code></em>
    </span></dt><dd><p>
      Expression définie pour la clause <code class="literal">WITH CHECK</code> de la
      politique. Voir <a class="xref" href="sql-createpolicy.html" title="CREATE POLICY"><span class="refentrytitle">CREATE POLICY</span></a> pour plus de détails.
     </p></dd></dl></div></div>

## Compatibilité { id="id-1.9.3.23.7" }

<div class="pgContent"><p>
   <code class="command">ALTER POLICY</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.23.8" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createpolicy.html" title="CREATE POLICY"><span class="refentrytitle">CREATE POLICY</span></a>, <a class="xref" href="sql-droppolicy.html" title="DROP POLICY"><span class="refentrytitle">DROP POLICY</span></a></span></div>
