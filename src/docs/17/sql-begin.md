---
title: "BEGIN"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">BEGIN</span><div class="supported-versions">Supported Versions: <a href="../18/sql-begin.html">18</a> / <strong>17</strong> / <a href="../16/sql-begin.html">16</a> / <a href="../15/sql-begin.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-analyze.html" title="ANALYZE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-call.html" title="CALL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ANALYZE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> CALL</td></tr></table></div><a id="SQL-BEGIN"></a><div class="titlepage"></div><a id="id-1.9.3.47.1" class="indexterm"></a></div>

## <span class="refentrytitle">BEGIN</span>

<div class="pgContent"><p>BEGIN — Débuter un bloc de transaction</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">BEGIN [ WORK | TRANSACTION ] [ <em class="replaceable"><code>mode_transaction</code></em> [, ...] ]

<span class="phrase">où <em class="replaceable"><code>mode_transaction</code></em> peut être :</span>

    ISOLATION LEVEL { SERIALIZABLE | REPEATABLE READ | READ COMMITTED | READ UNCOMMITTED }
    READ WRITE | READ ONLY
    [ NOT ] DEFERRABLE
  </pre></div>

## Description { id="id-1.9.3.47.5" }

<div class="pgContent"><p>
   <code class="command">BEGIN</code> initie un bloc de transaction, c'est-à-dire que
   toutes les instructions apparaissant après la commande
   <code class="command">BEGIN</code> sont exécutées dans une seule transaction jusqu'à ce
   qu'un <a class="link" href="sql-commit.html" title="COMMIT"><code class="command">COMMIT</code></a> ou <a class="link" href="sql-rollback.html" title="ROLLBACK"><code class="command">ROLLBACK</code></a> explicite soit
   exécuté.  Par défaut (sans <code class="command">BEGIN</code>),
   <span class="productname">PostgreSQL</span> exécute les transactions en mode
   <span class="quote">« <span class="quote">autocommit</span> »</span>, c'est-à-dire que chaque instruction est exécutée
   dans sa propre transaction et une validation (commit) est traitée
   implicitement à la fin de l'instruction (si l'exécution a réussi, sinon une
   annulation est exécutée).
  </p><p>
   Les instructions sont exécutées plus rapidement dans un bloc de transaction
   parce que la séquence début/validation de transaction demande une activité
   significative du CPU et du disque. L'exécution de plusieurs instructions dans
   une transaction est aussi utile pour s'assurer d'une cohérence lors de la
   réalisation de certains modifications liées : les autres sessions ne
   voient pas les états intermédiaires tant que toutes les mises à jour ne sont
   pas réalisées.
  </p><p>
   Si le niveau d'isolation, le mode lecture/écriture ou le mode différable sont
   spécifiés, la nouvelle transaction possède ces caractéristiques, comme si
   <a class="link" href="sql-set-transaction.html" title="SET TRANSACTION"><code class="command">SET TRANSACTION</code></a>
   était exécutée.
  </p></div>

## Paramètres { id="id-1.9.3.47.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">WORK</code><br /></span><span class="term"><code class="literal">TRANSACTION</code></span></dt><dd><p>
      Mots clés optionnels. Ils n'ont pas d'effet.
     </p></dd></dl></div><p>
   <a class="xref" href="sql-set-transaction.html" title="SET TRANSACTION"><span class="refentrytitle">SET TRANSACTION</span></a> présente la signification des autres
   paramètres de cette instruction.
  </p></div>

## Notes { id="id-1.9.3.47.7" }

<div class="pgContent"><p>
   <a class="link" href="sql-start-transaction.html" title="START TRANSACTION"><code class="command">START
   TRANSACTION</code></a> est un synonyme de <code class="command">BEGIN</code>.
  </p><p>
   <a class="link" href="sql-commit.html" title="COMMIT"><code class="command">COMMIT</code></a> et <a class="link" href="sql-rollback.html" title="ROLLBACK"><code class="command">ROLLBACK</code></a> sont utilisés pour
   terminer un bloc de transaction.
  </p><p>
   Lancer <code class="command">BEGIN</code> en étant déjà dans un bloc de transaction
   provoque l'apparition d'un message d'avertissement, mais l'état de la
   transaction n'en est pas affecté. Pour intégrer des transactions à
   l'intérieur d'un bloc de transaction, les points de sauvegarde sont utilisés
   (voir <a class="xref" href="sql-savepoint.html" title="SAVEPOINT"><span class="refentrytitle">SAVEPOINT</span></a>).
  </p><p>
   Pour des raisons de compatibilité descendante, les virgules entre chaque
   <em class="replaceable"><code>mode_transaction</code></em> peuvent être
   omises.
  </p></div>

## Exemples { id="id-1.9.3.47.8" }

<div class="pgContent"><p>
   Commencer un bloc de transaction :

   </p><pre class="programlisting">BEGIN;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.47.9" }

<div class="pgContent"><p>
   <code class="command">BEGIN</code>, qui est une extension
   <span class="productname">PostgreSQL</span>, est équivalent à la commande <a class="link" href="sql-start-transaction.html" title="START TRANSACTION"><code class="command">START TRANSACTION</code></a>
   du standard SQL. La page de référence de cette commande contient des
   informations supplémentaires de compatibilité.
  </p><p>
   L'option <code class="literal">DEFERRABLE</code> de <em class="replaceable"><code>mode_transaction</code></em> est une extension de
   <span class="productname">PostgreSQL</span>.
  </p><p>
   Le mot clé <code class="literal">BEGIN</code> est utilisé dans un but différent en SQL
   embarqué. La sémantique de la transaction doit être étudiée avec précaution
   lors du portage d'applications.
  </p></div>

## Voir aussi { id="id-1.9.3.47.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a>, <a class="xref" href="sql-start-transaction.html" title="START TRANSACTION"><span class="refentrytitle">START TRANSACTION</span></a>, <a class="xref" href="sql-savepoint.html" title="SAVEPOINT"><span class="refentrytitle">SAVEPOINT</span></a></span></div>
