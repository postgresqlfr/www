---
title: "ABORT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ABORT</span><div class="supported-versions">Supported Versions: <a href="../18/sql-abort.html">18</a> / <a href="../17/sql-abort.html">17</a> / <strong>16</strong> / <a href="../15/sql-abort.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-commands.html" title="Commandes SQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alteraggregate.html" title="ALTER AGGREGATE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Commandes SQL </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER AGGREGATE</td></tr></table></div><a id="SQL-ABORT"></a><div class="titlepage"></div><a id="id-1.9.3.3.1" class="indexterm"></a></div>

## <span class="refentrytitle">ABORT</span>

<div class="pgContent"><p>ABORT — Interrompre la transaction en cours</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ABORT [ WORK | TRANSACTION ] [ AND [ NO ] CHAIN ]
  </pre></div>

## Description { id="id-1.9.3.3.5" }

<div class="pgContent"><p>
   <code class="command">ABORT</code> annule la transaction en cours et toutes les mises à
   jour effectuées pendant cette transaction.  Cette commande a un comportement
   identique à la commande <acronym class="acronym">SQL</acronym> <a class="link" href="sql-rollback.html" title="ROLLBACK"><code class="command">ROLLBACK</code></a>. Elle n'est
   présente que pour des raisons historiques.
  </p></div>

## Paramètres { id="id-1.9.3.3.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">WORK</code><br /></span><span class="term"><code class="literal">TRANSACTION</code></span></dt><dd><p>
      Mots-clé optionnels. Ils n'ont aucun effet.
     </p></dd><dt><span class="term"><code class="literal">AND CHAIN</code></span></dt><dd><p>
      Si la clause <code class="literal">AND CHAIN</code> est indiquée, une nouvelle
      transaction est immédiatement démarrée avec les mêmes caractéristiques de
      transaction (voir <a class="link" href="sql-set-transaction.html" title="SET TRANSACTION"><code class="command">SET
      TRANSACTION</code></a>) que celle qui vient de se terminer. Sinon
      aucune nouvelle transaction n'est démarrée.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.3.7" }

<div class="pgContent"><p>
   <a class="link" href="sql-commit.html" title="COMMIT"><code class="command">COMMIT</code></a> est utilisé pour
   terminer avec succès une transaction.
  </p><p>
   Exécuter <code class="command">ABORT</code> à l'extérieur de toute transaction provoque
   un message d'avertissement mais ne cause aucun dégât.
  </p></div>

## Exemples { id="id-1.9.3.3.8" }

<div class="pgContent"><p>
   Annuler toutes les modifications :
   </p><pre class="programlisting">ABORT;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.3.9" }

<div class="pgContent"><p>
   Cette commande est une extension <span class="productname">PostgreSQL</span>
   présente pour des raisons historiques. <code class="command">ROLLBACK</code> est la
   commande équivalente du standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.3.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-begin.html" title="BEGIN"><span class="refentrytitle">BEGIN</span></a>, <a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a></span></div>
