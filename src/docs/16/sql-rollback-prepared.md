---
title: "ROLLBACK PREPARED"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ROLLBACK PREPARED</span><div class="supported-versions">Supported Versions: <a href="../18/sql-rollback-prepared.html">18</a> / <a href="../17/sql-rollback-prepared.html">17</a> / <strong>16</strong> / <a href="../15/sql-rollback-prepared.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-rollback.html" title="ROLLBACK">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-rollback-to.html" title="ROLLBACK TO SAVEPOINT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ROLLBACK </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ROLLBACK TO SAVEPOINT</td></tr></table></div><a id="SQL-ROLLBACK-PREPARED"></a><div class="titlepage"></div><a id="id-1.9.3.168.1" class="indexterm"></a></div>

## <span class="refentrytitle">ROLLBACK PREPARED</span>

<div class="pgContent"><p>ROLLBACK PREPARED — annule une transaction précédemment préparée en vue d'une
   validation en deux phases</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ROLLBACK PREPARED <em class="replaceable"><code>id_transaction</code></em>
  </pre></div>

## Description { id="id-1.9.3.168.5" }

<div class="pgContent"><p>
   <code class="command">ROLLBACK PREPARED</code> annule une transaction préparée.
  </p></div>

## Paramètres { id="id-1.9.3.168.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>id_transaction</code></em></span></dt><dd><p>
      L'identifiant de la transaction à annuler.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.168.7" }

<div class="pgContent"><p>
   Pour annuler une transaction préparée, il est impératif d'être soit l'utilisateur
   qui a initié la transaction, soit un superutilisateur. Il n'est, en revanche,
   pas nécessaire d'être dans la session qui a initié la transaction.
  </p><p>
   Cette commande ne peut pas être exécutée à l'intérieur d'un bloc de
   transaction. La transaction préparée est annulée immédiatement.
  </p><p>
   Toutes les transactions préparées disponibles sont listées dans
   la vue système
   <a class="link" href="view-pg-prepared-xacts.html" title="54.16. pg_prepared_xacts"><code class="structname">pg_prepared_xacts</code></a>.
  </p></div>

## Exemples { id="SQL-ROLLBACK-PREPARED-EXAMPLES" }

<div class="pgContent"><p>
   Annuler la transaction identifiée par <code class="literal">foobar</code> :

   </p><pre class="programlisting">ROLLBACK PREPARED 'foobar';
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.168.9" }

<div class="pgContent"><p>
   L'instruction <code class="command">ROLLBACK PREPARED</code> est une extension <span class="productname">PostgreSQL</span>.
   Elle est destinée à être utilisée par des systèmes tiers de gestion des transactions, dont le fonctionnement
   est parfois standardisé (comme X/Open XA), mais la portion SQL de ces systèmes ne respecte pas le standard.
  </p></div>

## Voir aussi { id="id-1.9.3.168.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-prepare-transaction.html" title="PREPARE TRANSACTION"><span class="refentrytitle">PREPARE TRANSACTION</span></a>, <a class="xref" href="sql-commit-prepared.html" title="COMMIT PREPARED"><span class="refentrytitle">COMMIT PREPARED</span></a></span></div>
