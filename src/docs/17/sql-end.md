---
title: "END"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">END</span><div class="supported-versions">Supported Versions: <a href="../18/sql-end.html">18</a> / <strong>17</strong> / <a href="../16/sql-end.html">16</a> / <a href="../15/sql-end.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropview.html" title="DROP VIEW">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-execute.html" title="EXECUTE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP VIEW </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> EXECUTE</td></tr></table></div><a id="SQL-END"></a><div class="titlepage"></div><a id="id-1.9.3.146.1" class="indexterm"></a></div>

## <span class="refentrytitle">END</span>

<div class="pgContent"><p>END — Valider la transaction en cours</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">END [ WORK | TRANSACTION ] [ AND [ NO ] CHAIN ]
  </pre></div>

## Description { id="id-1.9.3.146.5" }

<div class="pgContent"><p>
   <code class="command">END</code> valide la transaction en cours. Toutes les
   modifications réalisées lors de la transaction deviennent visibles pour les
   autres utilisateurs et il est garanti que les données ne seront pas perdues
   si un arrêt brutal survient. Cette commande est une extension
   <span class="productname">PostgreSQL</span> équivalente à <a class="link" href="sql-commit.html" title="COMMIT"><code class="command">COMMIT</code></a>.
  </p></div>

## Paramètres { id="id-1.9.3.146.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">WORK</code><br /></span><span class="term"><code class="literal">TRANSACTION</code></span></dt><dd><p>
      Mots clés optionnels. Ils n'ont pas d'effet.
     </p></dd><dt><span class="term"><code class="literal">AND CHAIN</code></span></dt><dd><p>
      Si <code class="literal">AND CHAIN</code> est précisé, une nouvelle transaction
      est immédiatement commencée avec les mêmes caractéristiques (voir <a class="xref" href="sql-set-transaction.html" title="SET TRANSACTION"><span class="refentrytitle">SET TRANSACTION</span></a>) que celle qui vient de se terminer.
      Sinon, aucune nouvelle transaction n'est démarrée.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.146.7" }

<div class="pgContent"><p>
   <a class="link" href="sql-rollback.html" title="ROLLBACK"><code class="command">ROLLBACK</code></a> est
   utilisé pour annuler une transaction.
  </p><p>
   Lancer <code class="command">END</code> à l'extérieur d'une transaction n'a aucun
   effet mais provoque un message d'avertissement.
  </p></div>

## Exemples { id="id-1.9.3.146.8" }

<div class="pgContent"><p>
   Valider la transaction en cours et rendre toutes les modifications
   persistantes :
   </p><pre class="programlisting">END;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.146.9" }

<div class="pgContent"><p>
   <code class="command">END</code> est une extension
   <span class="productname">PostgreSQL</span> fournissant une fonctionnalité
   équivalente à <a class="link" href="sql-commit.html" title="COMMIT"><code class="command">COMMIT</code></a>,
   spécifiée dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.146.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-begin.html" title="BEGIN"><span class="refentrytitle">BEGIN</span></a>, <a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a></span></div>
