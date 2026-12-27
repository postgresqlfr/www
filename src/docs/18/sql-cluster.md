---
title: "CLUSTER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CLUSTER</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-cluster.html">17</a> / <a href="../16/sql-cluster.html">16</a> / <a href="../15/sql-cluster.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-close.html" title="CLOSE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-comment.html" title="COMMENT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CLOSE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> COMMENT</td></tr></table></div><a id="SQL-CLUSTER"></a><div class="titlepage"></div><a id="id-1.9.3.51.1" class="indexterm"></a></div>

## <span class="refentrytitle">CLUSTER</span>

<div class="pgContent"><p>CLUSTER — Réorganiser une table en fonction d'un index</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CLUSTER [ ( <em class="replaceable"><code>option</code></em> [, ...] ) ] [ <em class="replaceable"><code>nom_table</code></em> [ USING <em class="replaceable"><code>nom_index</code></em> ] ]


<span class="phrase">où <em class="replaceable"><code>option</code></em> peut faire partie de :</span>

    VERBOSE [ <em class="replaceable"><code>boolean</code></em> ]
  </pre></div>

## Description { id="id-1.9.3.51.5" }

<div class="pgContent"><p>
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
   l'utilisateur a le droit. Cette forme de <code class="command">CLUSTER</code> ne peut pas être
   exécutée à l'intérieur d'une transaction.
  </p><p>
   Quand une table est en cours de réorganisation, un verrou <code class="literal">ACCESS
   EXCLUSIVE</code> est acquis. Cela empêche toute opération sur la table (à
   la fois en lecture et en écriture) pendant l'exécution de
   <code class="command">CLUSTER</code>.
  </p></div>

## Paramètres { id="id-1.9.3.51.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Le nom d'une table (éventuellement qualifié du nom du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_index</code></em></span></dt><dd><p>
      Le nom d'un index.
     </p></dd><dt><span class="term"><code class="literal">VERBOSE</code></span></dt><dd><p>
      Affiche la progression pour chaque table traitée au niveau
      <code class="literal">INFO</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>boolean</code></em></span></dt><dd><p>
      Indique si l'option sélectionnée doit être activée ou non. Vous pouvez
      écrire <code class="literal">TRUE</code>, <code class="literal">ON</code> ou
      <code class="literal">1</code> pour activer l'option, et <code class="literal">FALSE</code>,
      <code class="literal">OFF</code> ou <code class="literal">0</code> pour la désactiver. La
      valeur <em class="replaceable"><code>boolean</code></em> peut aussi
      être omise, auquel cas <code class="literal">TRUE</code> est supposé.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.51.7" }

<div class="pgContent"><p>
   Pour réorganiser une table, l'utilisateur doit avoir le droit
   <code class="literal">MAINTAIN</code> sur cette table.
  </p><p>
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
   Lors de l'exécution de <code class="command">CLUSTER</code>, le paramètre <a class="xref" href="runtime-config-client.html#GUC-SEARCH-PATH">search_path</a> est modifié temporairement en
   <code class="literal">pg_catalog, pg_temp</code>.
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
   Voir <a class="xref" href="progress-reporting.html#CLUSTER-PROGRESS-REPORTING" title="27.4.2. Rapporter la progression de CLUSTER">Section 27.4.2</a> pour les détails.
  </p><p>
   Exécuter la commande <code class="command">CLUSTER</code> sur une table partitionnée va
   exécuter <code class="command">CLUSTER</code> sur chacune de ses partitions en
   utilisant la partition de l'index partitionné indiqué. Dans ce cas, l'index
   ne peut pas être omis. <code class="command">CLUSTER</code> sur une table partitionnée
   ne peut pas être exécutée dans un bloc de transaction.
  </p></div>

## Exemples { id="id-1.9.3.51.8" }

<div class="pgContent"><p>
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
  </p></div>

## Compatibilité { id="id-1.9.3.51.9" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">CLUSTER</code> dans le standard
   SQL.
  </p><p>
   La syntaxe suivante était utilisée avant la version 17 de
   <span class="productname">PostgreSQL</span> et est toujours acceptée :
</p><pre class="synopsis">
CLUSTER [ VERBOSE ] [ <em class="replaceable"><code>nom_table</code></em> [ USING <em class="replaceable"><code>nom_index</code></em> ] ]
</pre><p>
  </p><p>
   La syntaxe suivante était utilisée avant la version 8.3 de
   <span class="productname">PostgreSQL</span> et est toujours acceptée :
   </p><pre class="synopsis">
CLUSTER <em class="replaceable"><code>nom_index</code></em> ON <em class="replaceable"><code>nom_table</code></em>
   </pre><p>
  </p></div>

## Voir aussi { id="id-1.9.3.51.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-clusterdb.html" title="clusterdb"><span class="refentrytitle"><span class="application">clusterdb</span></span></a>, <a class="xref" href="progress-reporting.html#CLUSTER-PROGRESS-REPORTING" title="27.4.2. Rapporter la progression de CLUSTER">Section 27.4.2</a></span></div>
