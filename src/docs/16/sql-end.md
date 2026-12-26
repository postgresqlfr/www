<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>END</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-dropview.html" title="DROP VIEW" /><link rel="next" href="sql-execute.html" title="EXECUTE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">END</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropview.html" title="DROP VIEW">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-execute.html" title="EXECUTE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP VIEW </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> EXECUTE</td></tr></table></div><div class="refentry" id="SQL-END"><div class="titlepage"></div><a id="id-1.9.3.146.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">END</span></h2><p>END — Valider la transaction en cours</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">END [ WORK | TRANSACTION ] [ AND [ NO ] CHAIN ]
  </pre></div><div class="refsect1" id="id-1.9.3.146.5"><h2>Description</h2><p>
   <code class="command">END</code> valide la transaction en cours. Toutes les
   modifications réalisées lors de la transaction deviennent visibles pour les
   autres utilisateurs et il est garanti que les données ne seront pas perdues
   si un arrêt brutal survient. Cette commande est une extension
   <span class="productname">PostgreSQL</span> équivalente à <a class="link" href="sql-commit.html" title="COMMIT"><code class="command">COMMIT</code></a>.
  </p></div><div class="refsect1" id="id-1.9.3.146.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">WORK</code><br /></span><span class="term"><code class="literal">TRANSACTION</code></span></dt><dd><p>
      Mots clés optionnels. Ils n'ont pas d'effet.
     </p></dd><dt><span class="term"><code class="literal">AND CHAIN</code></span></dt><dd><p>
      Si <code class="literal">AND CHAIN</code> est précisé, une nouvelle transaction
      est immédiatement commencée avec les mêmes caractéristiques (voir <a class="xref" href="sql-set-transaction.html" title="SET TRANSACTION"><span class="refentrytitle">SET TRANSACTION</span></a>) que celle qui vient de se terminer.
      Sinon, aucune nouvelle transaction n'est démarrée.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.146.7"><h2>Notes</h2><p>
   <a class="link" href="sql-rollback.html" title="ROLLBACK"><code class="command">ROLLBACK</code></a> est
   utilisé pour annuler une transaction.
  </p><p>
   Lancer <code class="command">END</code> à l'extérieur d'une transaction n'a aucun
   effet mais provoque un message d'avertissement.
  </p></div><div class="refsect1" id="id-1.9.3.146.8"><h2>Exemples</h2><p>
   Valider la transaction en cours et rendre toutes les modifications
   persistantes :
   </p><pre class="programlisting">END;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.146.9"><h2>Compatibilité</h2><p>
   <code class="command">END</code> est une extension
   <span class="productname">PostgreSQL</span> fournissant une fonctionnalité
   équivalente à <a class="link" href="sql-commit.html" title="COMMIT"><code class="command">COMMIT</code></a>,
   spécifiée dans le standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.146.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-begin.html" title="BEGIN"><span class="refentrytitle">BEGIN</span></a>, <a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a></span></div></div></div></body></html>