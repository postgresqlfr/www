<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>START TRANSACTION</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-show.html" title="SHOW" /><link rel="next" href="sql-truncate.html" title="TRUNCATE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">START TRANSACTION</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-show.html" title="SHOW">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-truncate.html" title="TRUNCATE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SHOW </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> TRUNCATE</td></tr></table></div><div class="refentry" id="SQL-START-TRANSACTION"><div class="titlepage"></div><a id="id-1.9.3.180.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">START TRANSACTION</span></h2><p>START TRANSACTION — débute un bloc de transaction</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">START TRANSACTION [ <em class="replaceable"><code>mode_transaction</code></em> [, ...] ]

<span class="phrase">où <em class="replaceable"><code>mode_transaction</code></em> fait
partie de :</span>

    ISOLATION LEVEL { SERIALIZABLE | REPEATABLE READ | READ COMMITTED | READ UNCOMMITTED }
    READ WRITE | READ ONLY
    [ NOT ] DEFERRABLE
  </pre></div><div class="refsect1" id="id-1.9.3.180.5"><h2>Description</h2><p>
   Cette commande débute un nouveau bloc de transaction. Si le niveau
   d'isolation, le mode lecture/écriture ou le mode différable est spécifié,
   la nouvelle transaction adopte ces caractéristiques, comme si <a class="link" href="sql-set-transaction.html" title="SET TRANSACTION"><code class="command">SET TRANSACTION</code></a>
   avait été exécuté. Cette commande est identique à la commande <a class="link" href="sql-begin.html" title="BEGIN"><code class="command">BEGIN</code></a>.
  </p></div><div class="refsect1" id="id-1.9.3.180.6"><h2>Paramètres</h2><p>
   Pour obtenir la signification des paramètres de cette instruction, on pourra
   se référer à <a class="xref" href="sql-set-transaction.html" title="SET TRANSACTION"><span class="refentrytitle">SET TRANSACTION</span></a>.
  </p></div><div class="refsect1" id="id-1.9.3.180.7"><h2>Compatibilité</h2><p>
   Le standard SQL n'impose pas de lancer <code class="command">START
    TRANSACTION</code> pour commencer un bloc de transaction : toute commande
   SQL débute implicitement un bloc.
   On peut considérer que <span class="productname">PostgreSQL</span> exécute
   implicitement un <code class="command">COMMIT</code> après chaque commande non précédée
   de <code class="command">START TRANSACTION</code> (ou <code class="command">BEGIN</code>).
   Ce comportement est d'ailleurs souvent appelé <span class="quote">« <span class="quote">autocommit</span> »</span>.
   D'autres systèmes de bases de données relationnelles offrent une fonctionnalité de
   validation automatique.
  </p><p>
   L'option <code class="literal">DEFERRABLE</code> de
   <em class="replaceable"><code>transaction_mode</code></em>
   est une extension de <span class="productname">PostgreSQL</span>.
  </p><p>
   Le standard SQL impose des virgules entre les <em class="replaceable"><code>modes_transaction</code></em> successifs mais, pour des
   raisons historiques,  <span class="productname">PostgreSQL</span> autorise
   l'omission des virgules.
  </p><p>
   Voir aussi la section de compatibilité de <a class="xref" href="sql-set-transaction.html" title="SET TRANSACTION"><span class="refentrytitle">SET TRANSACTION</span></a>.
  </p></div><div class="refsect1" id="id-1.9.3.180.8"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-begin.html" title="BEGIN"><span class="refentrytitle">BEGIN</span></a>, <a class="xref" href="sql-commit.html" title="COMMIT"><span class="refentrytitle">COMMIT</span></a>, <a class="xref" href="sql-rollback.html" title="ROLLBACK"><span class="refentrytitle">ROLLBACK</span></a>, <a class="xref" href="sql-savepoint.html" title="SAVEPOINT"><span class="refentrytitle">SAVEPOINT</span></a>, <a class="xref" href="sql-set-transaction.html" title="SET TRANSACTION"><span class="refentrytitle">SET TRANSACTION</span></a></span></div></div></div></body></html>