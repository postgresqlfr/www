<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>44.10. Gestion des transactions</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="pltcl-subtransactions.html" title="44.9. Sous-transactions explicites dans PL/Tcl" /><link rel="next" href="pltcl-config.html" title="44.11. Configuration PL/Tcl" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Gestion des transactions</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl-subtransactions.html" title="44.9. Sous-transactions explicites dans PL/Tcl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pltcl-config.html" title="44.11. Configuration PL/Tcl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">44.9. Sous-transactions explicites dans PL/Tcl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 44.11. Configuration PL/Tcl</td></tr></table></div><div class="sect1" id="PLTCL-TRANSACTIONS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">44.10. Gestion des transactions <a href="#PLTCL-TRANSACTIONS" class="id_link">#</a></h2></div></div></div><p>
   Dans une procédure appelée au haut niveau ou dans un bloc de code anonyme
   (commande <code class="command">DO</code>) appelé au haut niveau, il est possible
   de contrôler les transactions. Pour valider la transaction en cours,
   appelez la commande <code class="literal">commit</code> command. Pour annuler la
   transaction en cours, appelez la commande <code class="literal">rollback</code>.
   (Notez qu'il n'est pas possible d'exécuter les commandes SQL
   <code class="command">COMMIT</code> ou <code class="command">ROLLBACK</code> via
   <code class="function">spi_exec</code> ou similaire. Cela doit se faire en
   utilisant ces fonctions.) À la fin d'une transaction, une nouvelle
   transaction est automatiquement démarrée, donc il n'existe pas de
   commande séparée pour ça.
  </p><p>
   Voici un exemple :
   </p><pre class="programlisting">
CREATE PROCEDURE transaction_test1()
LANGUAGE pltcl
AS $$
for {set i 0} {$i &lt; 10} {incr i} {
    spi_exec "INSERT INTO test1 (a) VALUES ($i)"
    if {$i % 2 == 0} {
        commit
    } else {
        rollback
    }
}
$$;

CALL transaction_test1();
   </pre><p>
  </p><p>
   Les transactions ne peuvent pas être terminées quand une sous-transaction
   explicite est active.
  </p></div></div></body></html>