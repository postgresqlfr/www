---
title: "COMMIT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">COMMIT</span><div class="supported-versions">Supported Versions: <a href="../18/sql-commit.html">18</a> / <strong>17</strong> / <a href="../16/sql-commit.html">16</a> / <a href="../15/sql-commit.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-comment.html" title="COMMENT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-commit-prepared.html" title="COMMIT PREPARED">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">COMMENT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> COMMIT PREPARED</td></tr></table></div><a id="SQL-COMMIT"></a><div class="titlepage"></div><a id="id-1.9.3.53.1" class="indexterm"></a></div>

## <span class="refentrytitle">COMMIT</span>

<div class="pgContent"><p>COMMIT — Valider la transaction en cours</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">COMMIT [ WORK | TRANSACTION ] [ AND [ NO ] CHAIN ]
  </pre></div>

## Description { id="id-1.9.3.53.5" }

<div class="pgContent"><p>
   <code class="command">COMMIT</code> valide la transaction en cours. Tout le monde
   peut désormais voir les modifications réalisées au cours de la transaction.
   De plus, leur persistance est garantie en cas d'arrêt brutal du serveur.
  </p></div>

## Paramètres { id="id-1.9.3.53.6" }

<div class="pgContent"><a id="id-1.9.3.53.6.2" class="indexterm"></a><div class="variablelist"><dl class="variablelist"><dt id="SQL-COMMIT-TRANSACTION"><span class="term"><code class="literal">WORK</code><br /></span><span class="term"><code class="literal">TRANSACTION</code></span> <a href="#SQL-COMMIT-TRANSACTION" class="id_link">#</a></dt><dd><p>
      Mots clés optionnels et sans effet.
     </p></dd><dt id="SQL-COMMIT-CHAIN"><span class="term"><code class="literal">AND CHAIN</code></span> <a href="#SQL-COMMIT-CHAIN" class="id_link">#</a></dt><dd><p>
      Si <code class="literal">AND CHAIN</code> est précisé, une nouvelle transaction
      est immédiatement commencée avec les mêmes caractéristiques (voir <a class="xref" href="sql-set-transaction.html" title="SET TRANSACTION"><span class="refentrytitle">SET TRANSACTION</span></a>) que celle qui vient de se terminer.
      Sinon, aucune nouvelle transaction n'est démarrée.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.53.7" }

<div class="pgContent"><p>
   <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a> est utilisé pour annuler une transaction.
  </p><p>
   Lancer <code class="command">COMMIT</code> à l'extérieur d'une transaction n'a aucune
   conséquence mais provoque l'affichage d'un message d'avertissement.
   <code class="command">COMMIT AND CHAIN</code> renvoie une erreur quand elle est
   exécutée en dehors d'une transaction.
  </p></div>

## Exemples { id="id-1.9.3.53.8" }

<div class="pgContent"><p>
   Valider la transaction courante et rendre toutes les modifications
   persistantes :
   </p><pre class="programlisting">COMMIT;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.53.9" }

<div class="pgContent"><p>
   La commande <code class="command">COMMIT</code> est conforme au standard SQL. La
   syntaxe <code class="literal">COMMIT TRANSACTION</code> est une extension PostgreSQL.
  </p></div>

## Voir aussi { id="id-1.9.3.53.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-begin.html" title="BEGIN"><span class="refentrytitle">BEGIN</span></a>, <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a></span></div>
