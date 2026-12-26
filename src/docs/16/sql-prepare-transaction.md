<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>PREPARE TRANSACTION</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-prepare.html" title="PREPARE" /><link rel="next" href="sql-reassign-owned.html" title="REASSIGN OWNED" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">PREPARE TRANSACTION</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-prepare.html" title="PREPARE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-reassign-owned.html" title="REASSIGN OWNED">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">PREPARE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> REASSIGN OWNED</td></tr></table></div><div class="refentry" id="SQL-PREPARE-TRANSACTION"><div class="titlepage"></div><a id="id-1.9.3.160.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">PREPARE TRANSACTION</span></h2><p>PREPARE TRANSACTION — prépare la transaction en cours pour une validation en deux phases</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">PREPARE TRANSACTION <em class="replaceable"><code>id_transaction</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.160.5"><h2>Description</h2><p>
   <code class="command">PREPARE TRANSACTION</code> prépare la transaction courante en vue
   d'une validation en deux phases. À la suite de cette commande, la transaction n'est
   plus associée à la session courante ; au lieu de cela, son état est
   entièrement stocké sur disque. La probabilité est donc forte qu'elle
   puisse être validée avec succès, y compris en cas d'arrêt brutal de la base de
   données avant la demande de validation.
  </p><p>
   Une fois préparée, une transaction peut être validée ou annulée ultérieurement
   par, respectivement, <a class="link" href="sql-commit-prepared.html" title="COMMIT PREPARED"><code class="command">COMMIT
   PREPARED</code></a> ou <a class="link" href="sql-rollback-prepared.html" title="ROLLBACK PREPARED"><code class="command">ROLLBACK PREPARED</code></a>.
   Ces commandes peuvent être exécutées
   à partir d'une session quelconque. Il n'est pas nécessaire de le faire depuis
   celle qui a exécuté la transaction initiale.
  </p><p>
   Du point de vue de la session l'initiant, <code class="command">PREPARE
    TRANSACTION</code> diffère peu de la commande
   <code class="command">ROLLBACK</code> : après son exécution, il n'y a plus de transaction
   active et les effets de la transaction préparée ne sont plus visibles. (Les
   effets redeviendront visibles si la transaction est validée.)
  </p><p>
   Si la commande <code class="command">PREPARE TRANSACTION</code> échoue, quelqu'en soit
   la raison, elle devient une commande <code class="command">ROLLBACK</code> : la
   transaction courante est annulée.
  </p></div><div class="refsect1" id="id-1.9.3.160.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>id_transaction</code></em></span></dt><dd><p>
      Un identifiant arbitraire de la transaction pour les
      commandes <code class="command">COMMIT PREPARED</code> et <code class="command">ROLLBACK PREPARED</code>.
      L'identifiant, obligatoirement de type chaîne littérale, doit être
      d'une longueur inférieure à 200 octets. Il ne peut être identique à un autre
      identifiant de transaction préparée.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.160.7"><h2>Notes</h2><p>
   <code class="command">PREPARE TRANSACTION</code> n'a pas pour but d'être utilisé dans
   des applications ou des sessions interactives. Son but est de permettre à
   un gestionnaire de transactions externe pour réaliser des transactions
   globales atomiques au travers de plusieurs bases de données ou de
   ressources transactionnelles. Sauf si vous écrivez un gestionnaire de
   transactions, vous ne devriez probablement pas utiliser <code class="command">PREPARE
    TRANSACTION</code>.
  </p><p>
   Cette commande doit être utilisée dans un bloc de transaction, initié par
   <a class="link" href="sql-begin.html" title="BEGIN"><code class="command">BEGIN</code></a>.
  </p><p>
   Il n'est actuellement pas possible de préparer
   (<code class="command">PREPARE</code>) une transaction qui a exécuté des opérations
   impliquant des tables temporaires ou le schéma temporaire de la session,
   ou qui a créé des curseurs
   <code class="literal">WITH HOLD</code>, ou qui a exécuté <code class="command">LISTEN</code>,
   <code class="command">UNLISTEN</code> ou <code class="command">NOTIFY</code>. Ces
   fonctionnalités sont trop intégrées à la session en cours pour avoir la
   moindre utilité dans une transaction préparée.
  </p><p>
   Si la transaction a modifié des paramètres en exécution à l'aide de la commande <code class="command">SET</code>
   (sans l'option <code class="literal">LOCAL</code>),
   ces effets persistent au-delà du <code class="command">PREPARE TRANSACTION</code> et ne seront
   pas affectés par les commandes <code class="command">COMMIT PREPARED</code> et
   <code class="command">ROLLBACK PREPARED</code>. Du coup, dans ce cas,
   <code class="command">PREPARE TRANSACTION</code> agit plus comme <code class="command">COMMIT</code> que comme
   <code class="command">ROLLBACK</code>.
  </p><p>
   Toutes les transactions préparées disponibles sont listées dans
   la vue système <a class="link" href="view-pg-prepared-xacts.html" title="54.16. pg_prepared_xacts"><code class="structname">pg_prepared_xacts</code></a>.
  </p><div class="caution"><h3 class="title">Attention</h3><p>
    Il est préférable de ne pas conserver trop longtemps des transactions
    préparées dans cet état ; cela compromet, par exemple, les
    possibilités de récupération de l'espace par <code class="command">VACUUM</code>, et
    dans certains cas extrêmes peut causer l'arrêt de la base de données pour
    empêcher une réutilisation d'identifiants de transactions (voir <a class="xref" href="routine-vacuuming.html#VACUUM-FOR-WRAPAROUND" title="25.1.5. Éviter les cycles des identifiants de transactions">Section 25.1.5</a>). Il ne faut pas oublier non plus qu'une
    telle transaction maintient les verrous qu'elle a posé. L'usage principal
    de cette fonctionnalité consiste à valider ou annuler une transaction
    préparée dès lors qu'un gestionnaire de transactions externe a pu s'assurer
    que les autres bases de données sont préparées à la validation.
   </p><p>
    Si vous n'avez pas configuré un gestionnaire de transactions externe pour
    gérer les transactions préparées et vous assurer qu'elles sont fermées
    rapidement, il est préférable de désactiver la fonctionnalité des
    transactions préparées en configurant <a class="xref" href="runtime-config-resource.html#GUC-MAX-PREPARED-TRANSACTIONS">max_prepared_transactions</a> à zéro. Ceci empêchera toute
    création accidentelle de transactions préparées qui pourraient alors être
    oubliées, ce qui finira par causer des problèmes.
   </p></div></div><div class="refsect1" id="SQL-PREPARE-TRANSACTION-EXAMPLES"><h2>Exemples</h2><p>
   Préparer la transaction en cours pour une validation en deux phases en
   utilisant <code class="literal">foobar</code> comme identifiant de transaction :

   </p><pre class="programlisting">PREPARE TRANSACTION 'foobar';
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.160.9"><h2>Compatibilité</h2><p>
   <code class="command">PREPARE TRANSACTION</code> est une extension
   <span class="productname">PostgreSQL</span>.  Elle est conçue pour être utilisée
   par des systèmes extérieurs de gestion des transactions. Certains de
   ceux-là sont couverts par des standards (tels que X/Open XA),
   mais la partie SQL de ces systèmes n'est pas standardisée.
  </p></div><div class="refsect1" id="id-1.9.3.160.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-commit-prepared.html" title="COMMIT PREPARED"><span class="refentrytitle">COMMIT PREPARED</span></a>, <a class="xref" href="sql-rollback-prepared.html" title="ROLLBACK PREPARED"><span class="refentrytitle">ROLLBACK PREPARED</span></a></span></div></div></div></body></html>