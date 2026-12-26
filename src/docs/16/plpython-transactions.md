<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>46.8. Gestion des transactions</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plpython-subtransaction.html" title="46.7. Sous-transactions explicites" /><link rel="next" href="plpython-util.html" title="46.9. Fonctions outils" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plpython.html">PL/Python  --  Langage de procédures Python</a></span> » <span class="breadcrumb-node">Gestion des transactions</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plpython-subtransaction.html" title="46.7. Sous-transactions explicites">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plpython.html" title="Chapitre 46. PL/Python  --  Langage de procédures Python">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpython-util.html" title="46.9. Fonctions outils">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">46.7. Sous-transactions explicites </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 46.9. Fonctions outils</td></tr></table></div><div class="sect1" id="PLPYTHON-TRANSACTIONS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">46.8. Gestion des transactions <a href="#PLPYTHON-TRANSACTIONS" class="id_link">#</a></h2></div></div></div><p>
   Dans une procédure ou dans un bloc de code anonyme (commande
   <code class="command">DO</code>), appelé directement, il est possible de contrôler
   les transactions. Pour valider la transaction en cours, appelez
   <code class="literal">plpy.commit()</code>. Pour annuler la transaction en cours,
   appelez <code class="literal">plpy.rollback()</code>. (Notez qu'il n'est pas possible
   d'exécuter les commandes SQL <code class="command">COMMIT</code> ou
   <code class="command">ROLLBACK</code> via <code class="function">plpy.execute</code> ou une
   fonction similaire. Cela doit se faire en utilisant ces fonctions.) Après
   la fin d'une transaction, une nouvelle transaction est démarrée
   automatiquement, donc il n'y a pas de fonction séparée pour cela.
  </p><p>
   Voici un exemple :
   </p><pre class="programlisting">
CREATE PROCEDURE transaction_test1()
LANGUAGE plpythonu
AS $$
for i in range(0, 10):
    plpy.execute("INSERT INTO test1 (a) VALUES (%d)" % i)
    if i % 2 == 0:
        plpy.commit()
    else:
        plpy.rollback()
$$;

CALL transaction_test1();
   </pre><p>
  </p><p>
   Les transactions ne peuvent être terminées quand une sous-transaction
   explicite est active.
  </p></div></div></body></html>