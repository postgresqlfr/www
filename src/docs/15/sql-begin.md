---
title: "BEGIN"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">BEGIN</span><div class="supported-versions">Supported Versions: <a href="../18/sql-begin.html">18</a> / <a href="../17/sql-begin.html">17</a> / <a href="../16/sql-begin.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-analyze.html" title="ANALYZE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ANALYZE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-begin.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-call.html" title="CALL">CALL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-BEGIN"></a><div class="titlepage"></div><a id="id-1.9.3.47.1" class="indexterm"></a></div>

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

   </p></div>

```sql
BEGIN;
   
```

<div class="pgContent"><p>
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

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a>, <a class="xref" href="sql-start-transaction.html" title="START TRANSACTION"><span class="refentrytitle">START TRANSACTION</span></a>, <a class="xref" href="sql-savepoint.html" title="SAVEPOINT"><span class="refentrytitle">SAVEPOINT</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-analyze.html" title="ANALYZE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ANALYZE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-begin.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-call.html" title="CALL">CALL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/sql-begin.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/begin.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
