<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>COMMIT PREPARED</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-commit.html" title="COMMIT" /><link rel="next" href="sql-copy.html" title="COPY" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">COMMIT PREPARED</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-commit.html" title="COMMIT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-copy.html" title="COPY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">COMMIT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> COPY</td></tr></table></div><div class="refentry" id="SQL-COMMIT-PREPARED"><div class="titlepage"></div><a id="id-1.9.3.54.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">COMMIT PREPARED</span></h2><p>COMMIT PREPARED — Valider une transaction préalablement préparée en vue d'une validation en deux phases</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">COMMIT PREPARED <em class="replaceable"><code>id_transaction</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.54.5"><h2>Description</h2><p>
   <code class="command">COMMIT PREPARED</code> valide une transaction préparée.
  </p></div><div class="refsect1" id="id-1.9.3.54.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>id_transaction</code></em></span></dt><dd><p>
      L'identifiant de la transaction à valider.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.54.7"><h2>Notes</h2><p>
   Seul l'utilisateur à l'origine de la transaction ou un superutilisateur peut
   valider une transaction préparée. Il n'est cependant pas nécessaire d'être
   dans la session qui a initié la transaction.
  </p><p>
   Cette commande ne peut pas être exécutée à l'intérieur d'un bloc de
   transaction. La transaction préparée est validée immédiatement.
  </p><p>
   Toutes les transactions préparées disponibles sont listées dans
   la vue système <a class="link" href="view-pg-prepared-xacts.html" title="54.16. pg_prepared_xacts"><code class="structname">pg_prepared_xacts</code></a>.
  </p></div><div class="refsect1" id="SQL-COMMIT-PREPARED-EXAMPLES"><h2>Exemples</h2><p>
   Valider la transaction identifiée par <code class="literal">foobar</code> :

   </p><pre class="programlisting">COMMIT PREPARED 'foobar';
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.54.9"><h2>Compatibilité</h2><p>
   L'instruction <code class="command">COMMIT PREPARED</code> est une extension <span class="productname">PostgreSQL</span>.
   Elle est destinée à être utilisée par des systèmes tiers de gestion des transactions, dont le fonctionnement
   est parfois standardisé (comme X/Open XA), mais la portion SQL de ces systèmes ne respecte pas le standard.
  </p></div><div class="refsect1" id="id-1.9.3.54.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-prepare-transaction.html" title="PREPARE TRANSACTION"><span class="refentrytitle">PREPARE TRANSACTION</span></a>, <a class="xref" href="sql-rollback-prepared.html" title="ROLLBACK PREPARED"><span class="refentrytitle">ROLLBACK PREPARED</span></a></span></div></div></div></body></html>