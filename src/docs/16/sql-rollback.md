---
title: "ROLLBACK"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ROLLBACK</span><div class="supported-versions">Supported Versions: <a href="../18/sql-rollback.html">18</a> / <a href="../17/sql-rollback.html">17</a> / <strong>16</strong> / <a href="../15/sql-rollback.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-revoke.html" title="REVOKE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-rollback-prepared.html" title="ROLLBACK PREPARED">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">REVOKE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ROLLBACK PREPARED</td></tr></table></div><a id="SQL-ROLLBACK"></a><div class="titlepage"></div><a id="id-1.9.3.167.1" class="indexterm"></a></div>

## <span class="refentrytitle">ROLLBACK</span>

<div class="pgContent"><p>ROLLBACK — annule la transaction en cours</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ROLLBACK [ WORK | TRANSACTION ] [ AND [ NO ] CHAIN ]
  </pre></div>

## Description { id="id-1.9.3.167.5" }

<div class="pgContent"><p>
   <code class="command">ROLLBACK</code> annule la transaction en cours et toutes les
   modifications effectuées lors de cette transaction.
  </p></div>

## Paramètres { id="id-1.9.3.167.6" }

<div class="pgContent"><a id="id-1.9.3.167.6.2" class="indexterm"></a><div class="variablelist"><dl class="variablelist"><dt id="SQL-ROLLBACK-TRANSACTION"><span class="term"><code class="literal">WORK</code><br /></span><span class="term"><code class="literal">TRANSACTION</code></span> <a href="#SQL-ROLLBACK-TRANSACTION" class="id_link">#</a></dt><dd><p>
      Mots clés optionnels. Ils sont sans effet.
     </p></dd><dt id="SQL-ROLLBACK-CHAIN"><span class="term"><code class="literal">AND CHAIN</code></span> <a href="#SQL-ROLLBACK-CHAIN" class="id_link">#</a></dt><dd><p>
      Si <code class="literal">AND CHAIN</code> est précisé, une nouvelle transaction
      (non annulée) est immédiatement commencée avec les mêmes caractéristiques
      (voir <a class="xref" href="sql-set-transaction.html" title="SET TRANSACTION"><span class="refentrytitle">SET TRANSACTION</span></a>) que celle qui vient de se
      terminer. Sinon, aucune nouvelle transaction n'est démarrée.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.167.7" }

<div class="pgContent"><p>
   L'utilisation de la commande <a class="link" href="sql-commit.html" title="COMMIT"><code class="command">COMMIT</code></a>
   permet de terminer une transaction avec succès.
  </p><p>
   Exécuter <code class="command">ROLLBACK</code> en dehors d'un bloc de transaction
   cause l'émission d'un message d'avertissement mais n'a pas d'autres effets.
   <code class="command">ROLLBACK AND CHAIN</code> renvoie une erreur quand il est
   exécuté en dehors d'un bloc de transaction.
  </p></div>

## Exemples { id="id-1.9.3.167.8" }

<div class="pgContent"><p>
   Pour annuler toutes les modifications :
   </p><pre class="programlisting">ROLLBACK;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.167.9" }

<div class="pgContent"><p>
   La commande <code class="command">ROLLBACK</code> est conforme au standard SQL. La
   syntaxe <code class="literal">ROLLBACK TRANSACTION</code> est une extension
   PostgreSQL.
  </p></div>

## Voir aussi { id="id-1.9.3.167.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-begin.html" title="BEGIN"><span class="refentrytitle">BEGIN</span></a>, <a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-rollback-to.html" title="ROLLBACK TO SAVEPOINT"><span class="refentrytitle">ROLLBACK TO SAVEPOINT</span></a></span></div>
