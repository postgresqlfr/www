---
title: "COMMIT PREPARED"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">COMMIT PREPARED</span><div class="supported-versions">Supported Versions: <a href="../18/sql-commit-prepared.html">18</a> / <strong>17</strong> / <a href="../16/sql-commit-prepared.html">16</a> / <a href="../15/sql-commit-prepared.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-commit.html" title="COMMIT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-copy.html" title="COPY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">COMMIT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> COPY</td></tr></table></div><a id="SQL-COMMIT-PREPARED"></a><div class="titlepage"></div><a id="id-1.9.3.54.1" class="indexterm"></a></div>

## <span class="refentrytitle">COMMIT PREPARED</span>

<div class="pgContent"><p>COMMIT PREPARED — Valider une transaction préalablement préparée en vue d'une validation en deux phases</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">COMMIT PREPARED <em class="replaceable"><code>id_transaction</code></em>
  </pre></div>

## Description { id="id-1.9.3.54.5" }

<div class="pgContent"><p>
   <code class="command">COMMIT PREPARED</code> valide une transaction préparée.
  </p></div>

## Paramètres { id="id-1.9.3.54.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>id_transaction</code></em></span></dt><dd><p>
      L'identifiant de la transaction à valider.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.54.7" }

<div class="pgContent"><p>
   Seul l'utilisateur à l'origine de la transaction ou un superutilisateur peut
   valider une transaction préparée. Il n'est cependant pas nécessaire d'être
   dans la session qui a initié la transaction.
  </p><p>
   Cette commande ne peut pas être exécutée à l'intérieur d'un bloc de
   transaction. La transaction préparée est validée immédiatement.
  </p><p>
   Toutes les transactions préparées disponibles sont listées dans
   la vue système <a class="link" href="view-pg-prepared-xacts.html" title="52.16. pg_prepared_xacts"><code class="structname">pg_prepared_xacts</code></a>.
  </p></div>

## Exemples { id="SQL-COMMIT-PREPARED-EXAMPLES" }

<div class="pgContent"><p>
   Valider la transaction identifiée par <code class="literal">foobar</code> :

   </p><pre class="programlisting">COMMIT PREPARED 'foobar';
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.54.9" }

<div class="pgContent"><p>
   L'instruction <code class="command">COMMIT PREPARED</code> est une extension <span class="productname">PostgreSQL</span>.
   Elle est destinée à être utilisée par des systèmes tiers de gestion des transactions, dont le fonctionnement
   est parfois standardisé (comme X/Open XA), mais la portion SQL de ces systèmes ne respecte pas le standard.
  </p></div>

## Voir aussi { id="id-1.9.3.54.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-prepare-transaction.html" title="PREPARE TRANSACTION"><span class="refentrytitle">PREPARE TRANSACTION</span></a>, <a class="xref" href="sql-rollback-prepared.html" title="ROLLBACK PREPARED"><span class="refentrytitle">ROLLBACK PREPARED</span></a></span></div>
