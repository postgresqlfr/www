<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CLUSTER</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-close.html" title="CLOSE" /><link rel="next" href="sql-comment.html" title="COMMENT" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CLUSTER</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-close.html" title="CLOSE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-comment.html" title="COMMENT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CLOSE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> COMMENT</td></tr></table></div><div class="refentry" id="SQL-CLUSTER"><div class="titlepage"></div><a id="id-1.9.3.51.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CLUSTER</span></h2><p>CLUSTER — Réorganiser une table en fonction d'un index</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">CLUSTER [VERBOSE] <em class="replaceable"><code>nom_table</code></em> [ USING <em class="replaceable"><code>nom_index</code></em> ]
CLUSTER ( <em class="replaceable"><code>option</code></em> [, ...] ) <em class="replaceable"><code>nom_table</code></em> [ USING <em class="replaceable"><code>nom_index</code></em> ]
CLUSTER [VERBOSE]

<span class="phrase">où <em class="replaceable"><code>option</code></em> peut faire partie de :</span>

    VERBOSE [ <em class="replaceable"><code>boolean</code></em> ]
  </pre></div><div class="refsect1" id="id-1.9.3.51.5"><h2>Description</h2><p>
   <code class="command">CLUSTER</code> réorganise (trie) la table <em class="replaceable"><code>nom_table</code></em> en fonction de l'index <em class="replaceable"><code>nom_index</code></em>. L'index doit avoir été
   préalablement défini sur <em class="replaceable"><code>nom_table</code></em>.
  </p><p>
   Une table réorganisée est physiquement triée en fonction des informations de
   l'index.  Ce tri est une opération ponctuelle : les actualisations
   ultérieures ne sont pas triées. C'est-à-dire qu'aucune tentative n'est
   réalisée pour stocker les nouvelles lignes ou les lignes mises à jour d'après
   l'ordre de l'index. (Une réorganisation périodique peut être obtenue en
   relançant la commande aussi souvent que souhaité. De plus, configurer le
   paramètre <code class="literal">FILLFACTOR</code> à moins de 100% peut aider à
   préserver l'ordre du tri lors des mises à jour car les lignes mises à jour
   sont conservées dans la même page si suffisamment d'espace est disponible
   ici.)
  </p><p>
   Quand une table est réorganisée, <span class="productname">PostgreSQL</span>
   enregistre l'index utilisé à cet effet. La forme <code class="command">CLUSTER
   <em class="replaceable"><code>nom_table</code></em></code> réorganise
   la table en utilisant le même index que la dernière fois. Vous pouvez aussi
   utiliser les formes <code class="literal">CLUSTER</code> ou <code class="literal">SET WITHOUT
   CLUSTER</code> de <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER
   TABLE</code></a> pour initialiser l'index de façon à ce qu'il soit
   intégré aux prochaines opérations CLUSTER ou pour supprimer tout précédent
   paramètre.
  </p><p>
   <code class="command">CLUSTER</code>, sans <em class="replaceable"><code>nom_table</code></em>,
   réorganise toutes les tables de
   la base de données courante qui ont déjà été réorganisées et dont
   l'utilisateur est propriétaire, ou toutes les tables s'il s'agit d'un
   superutilisateur. Cette forme de <code class="command">CLUSTER</code> ne peut pas être
   exécutée à l'intérieur d'une transaction.
  </p><p>
   Quand une table est en cours de réorganisation, un verrou <code class="literal">ACCESS
   EXCLUSIVE</code> est acquis. Cela empêche toute opération sur la table (à
   la fois en lecture et en écriture) pendant l'exécution de
   <code class="command">CLUSTER</code>.
  </p></div><div class="refsect1" id="id-1.9.3.51.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom d'une table (éventuellement qualifié du nom du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_index</code></em></span></dt><dd><p>
      Le nom d'un index.
     </p></dd><dt><span class="term"><code class="literal">VERBOSE</code></span></dt><dd><p>
      Affiche la progression pour chaque table traitée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>boolean</code></em></span></dt><dd><p>
      Indique si l'option sélectionnée doit être activée ou non. Vous pouvez
      écrire <code class="literal">TRUE</code>, <code class="literal">ON</code> ou
      <code class="literal">1</code> pour activer l'option, et <code class="literal">FALSE</code>,
      <code class="literal">OFF</code> ou <code class="literal">0</code> pour la désactiver. La
      valeur <em class="replaceable"><code>boolean</code></em> peut aussi
      être omise, auquel cas <code class="literal">TRUE</code> est supposé.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.51.7"><h2>Notes</h2><p>
   Lorsque les lignes d'une table sont accédées aléatoirement et unitairement,
   l'ordre réel des données dans la table n'a que peu d'importance.  Toutefois,
   si certaines données sont plus accédées que d'autres, et qu'un index les
   regroupe, l'utilisation de <code class="command">CLUSTER</code> peut s'avérer
   bénéfique. Si une requête porte sur un ensemble de valeurs indexées ou sur
   une seule valeur pour laquelle plusieurs lignes de la table correspondent,
   <code class="command">CLUSTER</code> est utile. En effet, lorsque l'index identifie la
   page de la table pour la première ligne correspondante, toutes les autres
   lignes correspondantes sont déjà probablement sur la même page de table, ce
   qui diminue les accès disque et accélère la requête.
  </p><p>
   <code class="command">CLUSTER</code> peut trier de nouveau en utilisant soit un
   parcours de l'index spécifié soit (si l'index est un Btree) un parcours
   séquentiel suivi d'un tri. Il choisira la méthode qui lui semble la plus
   rapide, en se basant sur les paramètres de coût du planificateur et sur les
   statistiques disponibles.
  </p><p>
   Quand un parcours d'index est utilisé, une copie temporaire de la table est
   créée. Elle contient les données de la table dans l'ordre de l'index.  Des
   copies temporaires de chaque index sur la table sont aussi créées. De ce
   fait, vous devez disposer d'un espace libre sur le disque d'une taille au
   moins égale à la somme de la taille de la table et des index.
  </p><p>
   Quand un parcours séquentiel suivi d'un tri est utilisé, un fichier de tri
   temporaire est aussi créé. Donc l'espace temporaire requis correspond à au
   maximum le double de la taille de la table et des index. Cette méthode est
   généralement plus rapide que le parcours d'index mais si le besoin en espace
   disque est trop important, vous pouvez désactiver ce choix en désactivant
   temporairement <a class="xref" href="runtime-config-query.html#GUC-ENABLE-SORT">enable_sort</a> (<code class="literal">off</code>).
  </p><p>
   Il est conseillé de configurer <a class="xref" href="runtime-config-resource.html#GUC-MAINTENANCE-WORK-MEM">maintenance_work_mem</a> à
   une valeur suffisamment large (mais pas plus importante que la quantité de
   mémoire que vous pouvez dédier à l'opération <code class="command">CLUSTER</code>)
   avant de lancer la commande.
  </p><p>
   Puisque l'optimiseur enregistre les statistiques d'ordonnancement des tables,
   il est conseillé de lancer <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a> sur la table
   nouvellement réorganisée. Dans le cas contraire, les plans de requêtes
   peuvent être mal choisis par l'optimiseur.
  </p><p>
   Comme <code class="command">CLUSTER</code> se rappelle les index utilisés pour cette
   opération, un utilisateur peut exécuter manuellement des commandes
   <code class="command">CLUSTER</code> une première fois, puis configurer un script de
   maintenance périodique qui n'exécutera qu'un <code class="command">CLUSTER</code> sans
   paramètres, pour que les tables soient fréquemment triées physiquement.
  </p><p>
   Chaque processus exécutant <code class="command">CLUSTER</code> indiquera sa
   progression dans la vue <code class="structname">pg_stat_progress_cluster</code>.
   Voir <a class="xref" href="progress-reporting.html#CLUSTER-PROGRESS-REPORTING" title="28.4.2. Rapporter la progression de CLUSTER">Section 28.4.2</a> pour les détails.
  </p><p>
   Exécuter la commande <code class="command">CLUSTER</code> sur une table partitionnée va
   exécuter <code class="command">CLUSTER</code> sur chacune de ses partitions en
   utilisant la partition de l'index partitionné indiqué. Dans ce cas, l'index
   ne peut pas être omis. <code class="command">CLUSTER</code> sur une table partitionnée
   ne peut pas être exécutée dans un bloc de transaction.
  </p></div><div class="refsect1" id="id-1.9.3.51.8"><h2>Exemples</h2><p>
   Réorganiser la table <code class="literal">employes</code> sur la base de son index
   <code class="literal">employes_ind</code> :
   </p><pre class="programlisting">CLUSTER employes ON employes_ind;
   </pre><p>
  </p><p>
   Réorganiser la relation <code class="literal">employes</code> en utilisant le même
   index que précédemment :
   </p><pre class="programlisting">CLUSTER employes;
   </pre><p>
  </p><p>
   Réorganiser toutes les tables de la base de données qui ont déjà été
   préalablement réorganisées :
   </p><pre class="programlisting">CLUSTER;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.51.9"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">CLUSTER</code> dans le standard
   SQL.
  </p><p>
   La syntaxe
   </p><pre class="synopsis">
CLUSTER <em class="replaceable"><code>nom_index</code></em> ON <em class="replaceable"><code>nom_table</code></em>
   </pre><p>
   est aussi supportée pour la compatibilité avec les versions de
   <span class="productname">PostgreSQL</span> antérieures à la 8.3.
  </p></div><div class="refsect1" id="id-1.9.3.51.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="app-clusterdb.html" title="clusterdb"><span class="refentrytitle"><span class="application">clusterdb</span></span></a>, <a class="xref" href="progress-reporting.html#CLUSTER-PROGRESS-REPORTING" title="28.4.2. Rapporter la progression de CLUSTER">Section 28.4.2</a></span></div></div></div></body></html>