<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ABORT</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-commands.html" title="Commandes SQL" /><link rel="next" href="sql-alteraggregate.html" title="ALTER AGGREGATE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ABORT</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-commands.html" title="Commandes SQL">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alteraggregate.html" title="ALTER AGGREGATE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Commandes SQL </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER AGGREGATE</td></tr></table></div><div class="refentry" id="SQL-ABORT"><div class="titlepage"></div><a id="id-1.9.3.3.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ABORT</span></h2><p>ABORT — Interrompre la transaction en cours</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
ABORT [ WORK | TRANSACTION ] [ AND [ NO ] CHAIN ]
  </pre></div><div class="refsect1" id="id-1.9.3.3.5"><h2>Description</h2><p>
   <code class="command">ABORT</code> annule la transaction en cours et toutes les mises à
   jour effectuées pendant cette transaction.  Cette commande a un comportement
   identique à la commande <acronym class="acronym">SQL</acronym> <a class="link" href="sql-rollback.html" title="ROLLBACK"><code class="command">ROLLBACK</code></a>. Elle n'est
   présente que pour des raisons historiques.
  </p></div><div class="refsect1" id="id-1.9.3.3.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">WORK</code><br /></span><span class="term"><code class="literal">TRANSACTION</code></span></dt><dd><p>
      Mots-clé optionnels. Ils n'ont aucun effet.
     </p></dd><dt><span class="term"><code class="literal">AND CHAIN</code></span></dt><dd><p>
      Si la clause <code class="literal">AND CHAIN</code> est indiquée, une nouvelle
      transaction est immédiatement démarrée avec les mêmes caractéristiques de
      transaction (voir <a class="link" href="sql-set-transaction.html" title="SET TRANSACTION"><code class="command">SET
      TRANSACTION</code></a>) que celle qui vient de se terminer. Sinon
      aucune nouvelle transaction n'est démarrée.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.3.7"><h2>Notes</h2><p>
   <a class="link" href="sql-commit.html" title="COMMIT"><code class="command">COMMIT</code></a> est utilisé pour
   terminer avec succès une transaction.
  </p><p>
   Exécuter <code class="command">ABORT</code> à l'extérieur de toute transaction provoque
   un message d'avertissement mais ne cause aucun dégât.
  </p></div><div class="refsect1" id="id-1.9.3.3.8"><h2>Exemples</h2><p>
   Annuler toutes les modifications :
   </p><pre class="programlisting">ABORT;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.3.9"><h2>Compatibilité</h2><p>
   Cette commande est une extension <span class="productname">PostgreSQL</span>
   présente pour des raisons historiques. <code class="command">ROLLBACK</code> est la
   commande équivalente du standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.3.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-begin.html" title="BEGIN"><span class="refentrytitle">BEGIN</span></a>, <a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a></span></div></div></div></body></html>