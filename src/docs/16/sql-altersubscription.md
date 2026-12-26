<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER SUBSCRIPTION</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-alterstatistics.html" title="ALTER STATISTICS" /><link rel="next" href="sql-altersystem.html" title="ALTER SYSTEM" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER SUBSCRIPTION</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterstatistics.html" title="ALTER STATISTICS">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altersystem.html" title="ALTER SYSTEM">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER STATISTICS </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER SYSTEM</td></tr></table></div><div class="refentry" id="SQL-ALTERSUBSCRIPTION"><div class="titlepage"></div><a id="id-1.9.3.33.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER SUBSCRIPTION</span></h2><p>ALTER SUBSCRIPTION — modifier la définition d'une souscription</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
ALTER SUBSCRIPTION <em class="replaceable"><code>nom</code></em> CONNECTION '<em class="replaceable"><code>conninfo</code></em>'
ALTER SUBSCRIPTION <em class="replaceable"><code>nom</code></em> SET PUBLICATION <em class="replaceable"><code>nom_publication</code></em> [, ...] [ WITH ( <em class="replaceable"><code>option_publication</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] ) ]
ALTER SUBSCRIPTION <em class="replaceable"><code>nom</code></em> ADD PUBLICATION <em class="replaceable"><code>nom_publication</code></em> [, ...] [ WITH ( <em class="replaceable"><code>option_publication</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] ) ]
ALTER SUBSCRIPTION <em class="replaceable"><code>nom</code></em> DROP PUBLICATION <em class="replaceable"><code>nom_publication</code></em> [, ...] [ WITH ( <em class="replaceable"><code>option_publication</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] ) ]
ALTER SUBSCRIPTION <em class="replaceable"><code>nom</code></em> REFRESH PUBLICATION [ WITH ( <em class="replaceable"><code>option_rafraichissement</code></em> [= <em class="replaceable"><code>value</code></em>] [, ... ] ) ]
ALTER SUBSCRIPTION <em class="replaceable"><code>nom</code></em> ENABLE
ALTER SUBSCRIPTION <em class="replaceable"><code>nom</code></em> DISABLE
ALTER SUBSCRIPTION <em class="replaceable"><code>nom</code></em> SET ( <em class="replaceable"><code>subscription_parameter</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )
ALTER SUBSCRIPTION <em class="replaceable"><code>nom</code></em> SKIP ( <em class="replaceable"><code>option_ignore</code></em> = <em class="replaceable"><code>valeur</code></em> )
ALTER SUBSCRIPTION <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_proprietaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER SUBSCRIPTION <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.33.5"><h2>Description</h2><p>
   <code class="command">ALTER SUBSCRIPTION</code> peut changer la plupart des propriétés
   d'une souscription pouvant être spécifiées dans <a class="xref" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><span class="refentrytitle">CREATE SUBSCRIPTION</span></a>.
  </p><p>
   Vous devez être le propriétaire de la souscription pour utiliser
   <code class="command">ALTER SUBSCRIPTION</code>.
   Pour renommer une souscription ou modifier son propriétaire, vous devez
   avoir le droit <code class="literal">CREATE</code> sur la base de données. De plus,
   pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire. Si la
   souscription a <code class="literal">password_required=false</code>, seuls les
   superutilisateurs peuvent la modifier.
  </p><p>
   Lors du rafraichissement d'une publication, nous supprimons les relations qui
   ne font plus partie de la publication, et nous supprimons aussi les slots de
   synchronisation de table s'il en existe. Il est nécessaire de supprimer ces
   slots pour que les ressources allouées à la souscription sur l'hôte distant
   soient rendues. Si à cause d'erreurs réseau ou autres,
   <span class="productname">PostgreSQL</span> est incapable de supprimer les slots,
   un message d'erreur sera renvoyé. Pour continuer, l'utilisateur doit soit
   tenter une nouvelle fois l'opération, soit dissocier le slot de la
   souscription et supprimer la souscription comme expliquée dans <a class="xref" href="sql-dropsubscription.html" title="DROP SUBSCRIPTION"><span class="refentrytitle">DROP SUBSCRIPTION</span></a>.
  </p><p>
   Les commandes <code class="command">ALTER SUBSCRIPTION ... REFRESH PUBLICATION</code>
   et <code class="command">ALTER SUBSCRIPTION ...{SET|ADD|DROP} PUBLICATION ...</code>
   avec l'option <code class="literal">refresh</code> activée ne peuvent pas être
   exécutées dans un bloc de transaction. Ces commandes ne peuvent pas non plus
   être exécutées quand la souscription a l'option <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-WITH-TWO-PHASE"><code class="literal">two_phase</code></a>
   activée, sauf si <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-WITH-COPY-DATA"><code class="literal">copy_data</code></a>
   vaut <code class="literal">false</code>.
   Voir la colonne <code class="structfield">subtwophasestate</code> de <a class="link" href="catalog-pg-subscription.html" title="53.54. pg_subscription"><code class="structname">pg_subscription</code></a>
   pour connaître l'état actuel de la validation en deux phases.
  </p></div><div class="refsect1" id="id-1.9.3.33.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la souscription dont la propriété doit être modifiée.
     </p></dd><dt><span class="term"><code class="literal">CONNECTION '<em class="replaceable"><code>conninfo</code></em>'</code></span></dt><dd><p>
      Cette clause remplace la propriété de connexion positionnée à l'origine
      par <a class="xref" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><span class="refentrytitle">CREATE SUBSCRIPTION</span></a>. S'y référer pour plus
      d'informations.
     </p></dd><dt><span class="term"><code class="literal">SET PUBLICATION <em class="replaceable"><code>nom_publication</code></em></code><br /></span><span class="term"><code class="literal">ADD PUBLICATION <em class="replaceable"><code>nom_publication</code></em></code><br /></span><span class="term"><code class="literal">DROP PUBLICATION <em class="replaceable"><code>nom_publication</code></em></code></span></dt><dd><p>
      Ces syntaxes changent la liste des publications souscrites.
      <code class="literal">SET</code> remplace la liste entière des publications avec une
      nouvelle liste, <code class="literal">ADD</code> ajoute des publications
      supplémentaires à la liste de publications, et <code class="literal">DROP</code>
      supprime des publications de la liste des publications.  Nous permettons
      aux publications inexistantes d'être indiquées dans les variantes
      <code class="literal">ADD</code> et <code class="literal">SET</code> pour que les utilisateurs
      puissent les ajouter après. Voir <a class="xref" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><span class="refentrytitle">CREATE SUBSCRIPTION</span></a>
      pour plus d'informations. Par défaut, cette commande agira aussi comme
      <code class="literal">REFRESH PUBLICATION</code>.
     </p><p>
      <em class="replaceable"><code>option_publication</code></em> indique des options
      supplémentaires pour cette opération. Les options supportées sont :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">refresh</code> (<code class="type">boolean</code>)</span></dt><dd><p>
          Si false, la commande n'essaiera pas de rafraichir des informations
          des tables. <code class="literal">REFRESH PUBLICATION</code> devrait alors être
          exécutée séparément. La valeur par défaut est <code class="literal">true</code>.
         </p></dd></dl></div><p>

      De plus, les options décrites sous <code class="literal">REFRESH PUBLICATION</code>
      peuvent être spécifiées pour contrôler l'opération implicite de
      rafraichissement.
     </p></dd><dt><span class="term"><code class="literal">REFRESH PUBLICATION</code></span></dt><dd><p>
      Récupère les informations de table manquante depuis la publication. Cela
      commencera la réplication des tables qui avaient été ajoutées en tant que
      souscriptions aux publications depuis <code class="command">CREATE
      SUBSCRIPTION</code> ou depuis la dernière exécution de <code class="command">REFRESH
      PUBLICATION</code>.
     </p><p>
      <em class="replaceable"><code>option_rafraichissement</code></em> spécifie les options
      supplémentaires pour l'opération de rafraîchissement. Les options
      supportées sont :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">copy_data</code> (<code class="type">boolean</code>)</span></dt><dd><p>
          Indique de copier les données pré-existantes dans la publication en
          cours de souscription quand la réplication démarre. La valeur par
          défaut est <code class="literal">true</code>.
         </p><p>
          Les tables précédemment souscrites ne sont pas copiées, même si la
          clause <code class="literal">WHERE</code> de filtre de lignes d'une table a
          depuis été modifiée.
         </p><p>
          Voir <a class="xref" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-NOTES" title="Notes">Notes</a> pour des détails
          sur comment <code class="literal">copy_data = true</code> peut interagir avec
          le paramètre <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-WITH-ORIGIN"><code class="literal">origin</code></a>.
         </p><p>
          Voir le paramètre <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-WITH-BINARY"><code class="literal">binary</code></a>
          de <code class="command">CREATE SUBSCRIPTION</code> pour des détails sur la
          copie de données pré-existantes dans un format binaire.
         </p></dd></dl></div><p>
     </p></dd><dt><span class="term"><code class="literal">ENABLE</code></span></dt><dd><p>
      Active une souscription précédemment désactivée, démarrant le worker de
      réplication logique à la fin de la transaction.
     </p></dd><dt><span class="term"><code class="literal">DISABLE</code></span></dt><dd><p>
      Désactive une souscription en cours d'exécution, arrêtant le worker de
      réplication logique à la fin de la transaction.
     </p></dd><dt><span class="term"><code class="literal">SET ( <em class="replaceable"><code>subscription_parameter</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )</code></span></dt><dd><p>
      Cette clause change les paramètres initialement positionnés par <a class="xref" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><span class="refentrytitle">CREATE SUBSCRIPTION</span></a>. S'y référer pour plus d'informations.
      Les paramètres modifiables sont
      <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-WITH-SLOT-NAME"><code class="literal">slot_name</code></a>,
      <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-WITH-SYNCHRONOUS-COMMIT"><code class="literal">synchronous_commit</code></a>,
      <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-WITH-BINARY"><code class="literal">binary</code></a>,
      <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-WITH-STREAMING"><code class="literal">streaming</code></a>,
      <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-WITH-DISABLE-ON-ERROR"><code class="literal">disable_on_error</code></a>,
      <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-WITH-PASSWORD-REQUIRED"><code class="literal">password_required</code></a>,
      <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-WITH-RUN-AS-OWNER"><code class="literal">run_as_owner</code></a>, and
      <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-WITH-ORIGIN"><code class="literal">origin</code></a>.
      Seul un superutilisateur peut configurer <code class="literal">password_required = false</code>.
     </p></dd><dt><span class="term"><code class="literal">SKIP ( <em class="replaceable"><code>skip_option</code></em> = <em class="replaceable"><code>valeur</code></em> )</code></span></dt><dd><p>
      Ignore l'application de tous les changements de la transaction distante.
      Si des données entrantes violent des contraintes, la réplication logique
      s'arrêtera jusqu'à ce que le problème soit résolu. En utilisant la
      commande <code class="command">ALTER SUBSCRIPTION ... SKIP</code>, le processus
      worker de réplication logique ignore tous les changements de modification
      de données dans la transaction. Cette option n'a pas d'effet sur les
      transactions qui sont déjà préparées en activant l'option
      <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-WITH-TWO-PHASE"><code class="literal">two_phase</code></a>
      sur le souscripteur. Après que le processus
      worker de la réplication logique ait ignoré avec succès la transaction ou
      ait terminé une transaction, le LSN, enregistré dans
      <code class="structname">pg_subscription</code>.<code class="structfield">subskiplsn</code>)
      est effacé. Voir <a class="xref" href="logical-replication-conflicts.html" title="31.5. Conflits">Section 31.5</a> pour les
      détails des conflits sur la réplication logique.
     </p><p>
      <em class="replaceable"><code>skip_option</code></em> précise les options pour cette
      opération. La seule option acceptée est :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">lsn</code> (<code class="type">pg_lsn</code>)</span></dt><dd><p>
          Indique le LSN de fin de la transaction distante dont les changements
          doivent être ignorés par le processus worker de réplication logique.
          Le LSN de fin est le LSN pour lequel la transaction est soit validée
          soit préparée. Ignorer les sous-transactions individuelles n'est pas
          supportée. Configurer à <code class="literal">NONE</code> réinitialise le LSN.
         </p></dd></dl></div></dd><dt><span class="term"><em class="replaceable"><code>nouveau_proprietaire</code></em></span></dt><dd><p>
      Le nom d'utilisateur du nouveau propriétaire de la souscription.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la souscription.
     </p></dd></dl></div><p>
   Lors de l'utilisation d'un paramètre de type <code class="type">boolean</code>, la partie
   <code class="literal">=</code> <em class="replaceable"><code>valeur</code></em>
   peut être omise, ce qui est équivalent à indiquer <code class="literal">TRUE</code>.
  </p></div><div class="refsect1" id="id-1.9.3.33.7"><h2>Exemples</h2><p>
   Changer la publicatio souscrites par une publication en
   <code class="literal">insert_only</code> :
   </p><pre class="programlisting">
ALTER SUBSCRIPTION mysub SET PUBLICATION insert_only;
   </pre><p>
  </p><p>
   Désactive (stoppe) la souscription :
   </p><pre class="programlisting">
ALTER SUBSCRIPTION mysub DISABLE;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.33.8"><h2>Compatibilité</h2><p>
   <code class="command">ALTER SUBSCRIPTION</code> est une extension
   <span class="productname">PostgreSQL</span> au standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.33.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><span class="refentrytitle">CREATE SUBSCRIPTION</span></a>, <a class="xref" href="sql-dropsubscription.html" title="DROP SUBSCRIPTION"><span class="refentrytitle">DROP SUBSCRIPTION</span></a>, <a class="xref" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="refentrytitle">CREATE PUBLICATION</span></a>, <a class="xref" href="sql-alterpublication.html" title="ALTER PUBLICATION"><span class="refentrytitle">ALTER PUBLICATION</span></a></span></div></div></div></body></html>