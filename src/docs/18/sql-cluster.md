---
title: "CLUSTER"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CLUSTER</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-cluster.html">17</a> / <a href="../16/sql-cluster.html">16</a> / <a href="../15/sql-cluster.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-close.html" title="CLOSE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CLOSE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-cluster.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-comment.html" title="COMMENT">COMMENT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CLUSTER"></a><div class="titlepage"></div><a id="id-1.9.3.51.1" class="indexterm"></a></div>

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
   </p></div>

```sql
CLUSTER employes ON employes_ind;
   
```

<div class="pgContent"><p>
  </p><p>
   Réorganiser la relation <code class="literal">employes</code> en utilisant le même
   index que précédemment :
   </p></div>

```sql
CLUSTER employes;
   
```

<div class="pgContent"><p>
  </p><p>
   Réorganiser toutes les tables de la base de données qui ont déjà été
   préalablement réorganisées :
   </p></div>

```sql
CLUSTER;
   
```

<div class="pgContent"><p>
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

<div class="pgContent"><span class="simplelist"><a class="xref" href="app-clusterdb.html" title="clusterdb"><span class="refentrytitle"><span class="application">clusterdb</span></span></a>, <a class="xref" href="progress-reporting.html#CLUSTER-PROGRESS-REPORTING" title="27.4.2. Rapporter la progression de CLUSTER">Section 27.4.2</a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-close.html" title="CLOSE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CLOSE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-cluster.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-comment.html" title="COMMENT">COMMENT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-cluster.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/cluster.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
