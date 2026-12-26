<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>74.3. Sous-transactions</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="xact-locking.html" title="74.2. Transactions et verrouillages" /><link rel="next" href="two-phase.html" title="74.4. Transactions en deux phases" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="transactions.html">Traitement des transactions</a></span> » <span class="breadcrumb-node">Sous-transactions</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="xact-locking.html" title="74.2. Transactions et verrouillages">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="transactions.html" title="Chapitre 74. Traitement des transactions">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="two-phase.html" title="74.4. Transactions en deux phases">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">74.2. Transactions et verrouillages </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 74.4. Transactions en deux phases</td></tr></table></div><div class="sect1" id="SUBXACTS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">74.3. Sous-transactions <a href="#SUBXACTS" class="id_link">#</a></h2></div></div></div><p>
   Les sous-transactions sont commencées dans des transactions, permettant à
   de grosses transactions d'être séparées en plusieurs unités plus petites.
   Les sous-transactions peuvent être validées ou annulées sans affecter leurs
   transactions parentes, permettant ainsi aux transactions parentes de continuer.
   Cela permet une gestion plus facile des erreurs, qui est un problème fréquent
   lors du développement d'applications. Le mot sous-transaction est souvent
   abrégé en <em class="firstterm">subxact</em>.
  </p><p>
   Les sous-transactions peuvent être démarrées explicitement en utilisant
   la commande <code class="command">SAVEPOINT</code>, mais peuvent aussi être
   démarrées d'autres façons, par exemple avec la clause
   <code class="command">EXCEPTION</code> en PL/pgSQL.
   PL/Python and PL/TCL acceptent aussi les sous-transactions explicites.
   Les sous-transactions peuvent aussi être démarrées à partir d'autres
   sous-transactions. La transaction de niveau haut et ses sous-transactions
   forment une hiérarchie ou arbre, ce qui explique pour nous faisons
   référence à la transaction principale avec le terme de transaction de
   niveau haut.
  </p><p>
   Si une sous-transaction est affectée à un identifiant de transaction non
   virtuel, son identifiant de transaction est nommé un <span class="quote">« <span class="quote">subxid</span> »</span>.
   Les transactions en lecture seule ne se voient pas affectées de subxid, 
   mais une fois qu'elles écrivent, elles s'en voient affecter un. Une réaction
   en chaîne réalise une affectation d'identifiants de transactions non virtuels
   aux parents de la subxid et ainsi de suite jusqu'à la transaction de niveau
   haut. Nous nous assurons qu'un xid parent est toujours plus petit que n'importe
   quel subxid enfants.
  </p><p>
   Le xid du parent immédiat de chaque subxid est enregistré dans le répertoire
   <code class="filename">pg_subtrans</code>. Aucune entrée n'est faite pour les xid de
   niveau haut vu qu'ils n'ont pas de parent. Aucune entrée n'est fait pour
   les sous-transactions en lecture seule.
  </p><p>
   Quand une sous-transaction valide, toutes les sous-transactions enfants
   validées ayant des subxid seront considérées sous-validées dans cette
   transaction. Quand une sous-transaction annule, toutes les sous-transactions
   enfants seront aussi considérées comme annulées.
  </p><p>
   Quand une transaction de niveau haut avec un xid est validée, toutes les
   sous-transactions enfants sous-validées sont aussi enregistrées de façon
   permanente dans le répertoire <code class="filename">pg_xact</code> comme étant
   validées. Si la transaction de niveau haut annule, toutes ses
   sous-transactions sont aussi annulées, même si elles étaient sous-validées.
  </p><p>
   Plus chaque transaction conserve de sous-transactions ouvertes (ni annulées
   ni validées), plus importante sera la surcharge du système de gestion des
   transactions. Jusqu'à 64 sous-transactions peuvent être placées en cache en
   mémoire partagée pour chaque processus serveur. Après cela, la charge des
   entrées/sorties disques augmente significativement à cause des recherches
   supplémentaires dans les entrées subxid de <code class="filename">pg_subtrans</code>.
  </p></div></div></body></html>