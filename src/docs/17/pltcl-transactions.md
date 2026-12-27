---
title: "42.10. Gestion des transactions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Gestion des transactions</span><div class="supported-versions">Supported Versions: <a href="../18/pltcl-transactions.html">18</a> / <strong>17</strong> / <a href="../16/pltcl-transactions.html">16</a> / <a href="../15/pltcl-transactions.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl-subtransactions.html" title="42.9. Sous-transactions explicites dans PL/Tcl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="pltcl.html" title="Chapitre 42. PL/Tcl  --  Langage de procédures Tcl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pltcl-config.html" title="42.11. Configuration PL/Tcl">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">42.9. Sous-transactions explicites dans PL/Tcl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 42.11. Configuration PL/Tcl</td></tr></table></div></div>

## 42\.10\. Gestion des transactions { id="PLTCL-TRANSACTIONS" }

<div class="pgContent"><p>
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
  </p></div>
