<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>44.9. Sous-transactions explicites dans PL/Tcl</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="pltcl-error-handling.html" title="44.8. Gestion des erreurs avec PL/Tcl" /><link rel="next" href="pltcl-transactions.html" title="44.10. Gestion des transactions" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="pltcl.html">PL/Tcl  --  Langage de procédures Tcl</a></span> » <span class="breadcrumb-node">Sous-transactions explicites dans PL/Tcl</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="pltcl-error-handling.html" title="44.8. Gestion des erreurs avec PL/Tcl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="pltcl.html" title="Chapitre 44. PL/Tcl  --  Langage de procédures Tcl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pltcl-transactions.html" title="44.10. Gestion des transactions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">44.8. Gestion des erreurs avec PL/Tcl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 44.10. Gestion des transactions</td></tr></table></div><div class="sect1" id="PLTCL-SUBTRANSACTIONS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">44.9. Sous-transactions explicites dans PL/Tcl <a href="#PLTCL-SUBTRANSACTIONS" class="id_link">#</a></h2></div></div></div><a id="id-1.8.9.13.2" class="indexterm"></a><p>
   Récupérer des erreurs causées par des à la base de données comme décris
   dans <a class="xref" href="pltcl-error-handling.html" title="44.8. Gestion des erreurs avec PL/Tcl">Section 44.8</a> peut mener à une situation
   indésirable où certaines opérations réussissent avant que l'une d'entre
   elles échoue, et après avoir récupéré cette erreur la donnée est laissé
   dans un état incohérent.  PL/Tcl offre une solution à ce problème sous la
   forme de sous-transactions explicites :
  </p><p>
   Étudions une fonction qui implémente un transfert entre deux compte :
   </p><pre class="programlisting">
CREATE FUNCTION transfer_funds() RETURNS void AS $$
    if [catch {
        spi_exec "UPDATE accounts SET balance = balance - 100 WHERE account_name = 'joe'"
        spi_exec "UPDATE accounts SET balance = balance + 100 WHERE account_name = 'mary'"
    } errormsg] {
        set result [format "error transferring funds: %s" $errormsg]
    } else {
        set result "funds transferred successfully"
    }
    spi_exec "INSERT INTO operations (result) VALUES ('[quote $result]')"
$$ LANGUAGE pltcl;
   </pre><p>
   Si le deuxième ordre <code class="command">UPDATE</code> échoue en levant une
   exception, cette fonction tracera l'échec, mais le résultat du premier
   <code class="command">UPDATE</code> sera néanmoins validé.  Concrètement, le montant
   sera débité du compte de Joe, mais ne sera pas transféré sur le compte de
   Mary.  C'est le cas car chaque appel à <code class="function">spi_exec</code> est
   une sous-transaction séparé, et seule l'une de ces sous-transactions est
   annulée.
  </p><p>
   Pour gérer un cas comme ça, vous pouvez entourer vos opération sur la base
   d'une sous-transaction explicite, qui sera annulée ou validée comme un
   tour.  PL/Tcl fournit une commande <code class="function">subtransaction</code>
   pour gérer ça.  Nous pouvons réécrire notre fonction ainsi :
   </p><pre class="programlisting">
CREATE FUNCTION transfer_funds2() RETURNS void AS $$
    if [catch {
        subtransaction {
            spi_exec "UPDATE accounts SET balance = balance - 100 WHERE account_name = 'joe'"
            spi_exec "UPDATE accounts SET balance = balance + 100 WHERE account_name = 'mary'"
        }
    } errormsg] {
        set result [format "error transferring funds: %s" $errormsg]
    } else {
        set result "funds transferred successfully"
    }
    spi_exec "INSERT INTO operations (result) VALUES ('[quote $result]')"
$$ LANGUAGE pltcl;
   </pre><p>
   Veuillez noter que l'utilisation de <code class="function">catch</code> est
   toujours nécessaire pour gérer ce cas.  Autrement l'erreur se propagerait
   jusqu'au niveau racine de la fonction, ce qui empêcherait l'insertion
   voulue dans la table <code class="structname">operations</code>.  La commande
   <code class="function">subtransaction</code> ne récupère pas les erreurs, elle
   s'assure seulement que tous les ordres sur la base exécutés dans sa portée
   seront annulés ensemble si une erreur survient.
  </p><p>
   L'annulation d'une sous-transaction explicite arrive lors de n'importe
   quelle erreur rapportée par le code Tcl contenu, pas uniquement pour celle
   en provenance de la base de données.  Ainsi une exception standard Tcl
   levée dans une commande <code class="function">subtransaction</code> aura également
   pour effet d'annuler la sous-transaction.  Toutefois, les sortie du code
   Tcl contenu sans erreur (par exemple, du fait d'un
   <code class="function">return</code>) ne déclencheront pas d'annulation.
  </p></div></div></body></html>