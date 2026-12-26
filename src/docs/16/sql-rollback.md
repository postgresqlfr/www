<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ROLLBACK</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-revoke.html" title="REVOKE" /><link rel="next" href="sql-rollback-prepared.html" title="ROLLBACK PREPARED" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ROLLBACK</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-revoke.html" title="REVOKE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-rollback-prepared.html" title="ROLLBACK PREPARED">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">REVOKE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ROLLBACK PREPARED</td></tr></table></div><div class="refentry" id="SQL-ROLLBACK"><div class="titlepage"></div><a id="id-1.9.3.167.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ROLLBACK</span></h2><p>ROLLBACK — annule la transaction en cours</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">ROLLBACK [ WORK | TRANSACTION ] [ AND [ NO ] CHAIN ]
  </pre></div><div class="refsect1" id="id-1.9.3.167.5"><h2>Description</h2><p>
   <code class="command">ROLLBACK</code> annule la transaction en cours et toutes les
   modifications effectuées lors de cette transaction.
  </p></div><div class="refsect1" id="id-1.9.3.167.6"><h2>Paramètres</h2><a id="id-1.9.3.167.6.2" class="indexterm"></a><div class="variablelist"><dl class="variablelist"><dt id="SQL-ROLLBACK-TRANSACTION"><span class="term"><code class="literal">WORK</code><br /></span><span class="term"><code class="literal">TRANSACTION</code></span> <a href="#SQL-ROLLBACK-TRANSACTION" class="id_link">#</a></dt><dd><p>
      Mots clés optionnels. Ils sont sans effet.
     </p></dd><dt id="SQL-ROLLBACK-CHAIN"><span class="term"><code class="literal">AND CHAIN</code></span> <a href="#SQL-ROLLBACK-CHAIN" class="id_link">#</a></dt><dd><p>
      Si <code class="literal">AND CHAIN</code> est précisé, une nouvelle transaction
      (non annulée) est immédiatement commencée avec les mêmes caractéristiques
      (voir <a class="xref" href="sql-set-transaction.html" title="SET TRANSACTION"><span class="refentrytitle">SET TRANSACTION</span></a>) que celle qui vient de se
      terminer. Sinon, aucune nouvelle transaction n'est démarrée.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.167.7"><h2>Notes</h2><p>
   L'utilisation de la commande <a class="link" href="sql-commit.html" title="COMMIT"><code class="command">COMMIT</code></a>
   permet de terminer une transaction avec succès.
  </p><p>
   Exécuter <code class="command">ROLLBACK</code> en dehors d'un bloc de transaction
   cause l'émission d'un message d'avertissement mais n'a pas d'autres effets.
   <code class="command">ROLLBACK AND CHAIN</code> renvoie une erreur quand il est
   exécuté en dehors d'un bloc de transaction.
  </p></div><div class="refsect1" id="id-1.9.3.167.8"><h2>Exemples</h2><p>
   Pour annuler toutes les modifications :
   </p><pre class="programlisting">ROLLBACK;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.167.9"><h2>Compatibilité</h2><p>
   La commande <code class="command">ROLLBACK</code> est conforme au standard SQL. La
   syntaxe <code class="literal">ROLLBACK TRANSACTION</code> est une extension
   PostgreSQL.
  </p></div><div class="refsect1" id="id-1.9.3.167.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-begin.html" title="BEGIN"><span class="refentrytitle">BEGIN</span></a>, <a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-rollback-to.html" title="ROLLBACK TO SAVEPOINT"><span class="refentrytitle">ROLLBACK TO SAVEPOINT</span></a></span></div></div></div></body></html>