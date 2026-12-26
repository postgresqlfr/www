<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ROLLBACK PREPARED</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-rollback.html" title="ROLLBACK" /><link rel="next" href="sql-rollback-to.html" title="ROLLBACK TO SAVEPOINT" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ROLLBACK PREPARED</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-rollback.html" title="ROLLBACK">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-rollback-to.html" title="ROLLBACK TO SAVEPOINT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ROLLBACK </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ROLLBACK TO SAVEPOINT</td></tr></table></div><div class="refentry" id="SQL-ROLLBACK-PREPARED"><div class="titlepage"></div><a id="id-1.9.3.168.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ROLLBACK PREPARED</span></h2><p>ROLLBACK PREPARED — annule une transaction précédemment préparée en vue d'une
   validation en deux phases</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">ROLLBACK PREPARED <em class="replaceable"><code>id_transaction</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.168.5"><h2>Description</h2><p>
   <code class="command">ROLLBACK PREPARED</code> annule une transaction préparée.
  </p></div><div class="refsect1" id="id-1.9.3.168.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>id_transaction</code></em></span></dt><dd><p>
      L'identifiant de la transaction à annuler.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.168.7"><h2>Notes</h2><p>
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
  </p></div><div class="refsect1" id="SQL-ROLLBACK-PREPARED-EXAMPLES"><h2>Exemples</h2><p>
   Annuler la transaction identifiée par <code class="literal">foobar</code> :

   </p><pre class="programlisting">ROLLBACK PREPARED 'foobar';
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.168.9"><h2>Compatibilité</h2><p>
   L'instruction <code class="command">ROLLBACK PREPARED</code> est une extension <span class="productname">PostgreSQL</span>.
   Elle est destinée à être utilisée par des systèmes tiers de gestion des transactions, dont le fonctionnement
   est parfois standardisé (comme X/Open XA), mais la portion SQL de ces systèmes ne respecte pas le standard.
  </p></div><div class="refsect1" id="id-1.9.3.168.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-prepare-transaction.html" title="PREPARE TRANSACTION"><span class="refentrytitle">PREPARE TRANSACTION</span></a>, <a class="xref" href="sql-commit-prepared.html" title="COMMIT PREPARED"><span class="refentrytitle">COMMIT PREPARED</span></a></span></div></div></div></body></html>