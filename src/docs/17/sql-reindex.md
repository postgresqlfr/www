---
title: "REINDEX"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">REINDEX</span><div class="supported-versions">Supported Versions: <a href="../18/sql-reindex.html">18</a> / <strong>17</strong> / <a href="../16/sql-reindex.html">16</a> / <a href="../15/sql-reindex.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-refreshmaterializedview.html" title="REFRESH MATERIALIZED VIEW"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> REFRESH MATERIALIZED VIEW</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-reindex.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-release-savepoint.html" title="RELEASE SAVEPOINT">RELEASE SAVEPOINT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-REINDEX"></a><div class="titlepage"></div><a id="id-1.9.3.163.1" class="indexterm"></a></div>

## <span class="refentrytitle">REINDEX</span>

<div class="pgContent"><p>REINDEX — reconstruit les index</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
REINDEX [ ( <em class="replaceable"><code>option</code></em> [, ...] ) ] { INDEX | TABLE | SCHEMA } [ CONCURRENTLY ] <em class="replaceable"><code>nom</code></em>
REINDEX [ ( <em class="replaceable"><code>option</code></em> [, ...] ) ] { DATABASE | SYSTEM } [ CONCURRENTLY ] [ <em class="replaceable"><code>nom</code></em> ]

<span class="phrase">où <em class="replaceable"><code>option</code></em> peut faire
partie de :</span>

    CONCURRENTLY [ <em class="replaceable"><code>boolean</code></em> ]
    TABLESPACE <em class="replaceable"><code>new_tablespace</code></em>
    VERBOSE [ <em class="replaceable"><code>boolean</code></em> ]
  </pre></div>

## Description { id="id-1.9.3.163.5" }

<div class="pgContent"><p>
   <code class="command">REINDEX</code> reconstruit un index en utilisant les données
   stockées dans la table, remplaçant l'ancienne copie de l'index. Il y a
   plusieurs raisons pour utiliser <code class="command">REINDEX</code> :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Un index a été corrompu et ne contient plus de données valides. Bien
      qu'en théorie, ceci ne devrait jamais arriver, en pratique, les index
      peuvent se corrompre à cause de bogues dans le logiciel ou d'échecs
      matériels. <code class="command">REINDEX</code> fournit une méthode de récupération.
     </p></li><li class="listitem"><p>
      L'index en question a <span class="quote">« <span class="quote">explosé</span> »</span>, c'est-à-dire qu'il contient
      beaucoup de pages d'index mortes ou presque mortes. Ceci peut arriver
      avec des index B-tree dans <span class="productname">PostgreSQL</span> sous
      certains modèles d'accès inhabituels.
      <code class="command">REINDEX</code> fournit un moyen de réduire la consommation
      d'espace de l'index en écrivant une nouvelle version de l'index sans les
      pages mortes. Voir <a class="xref" href="routine-reindex.html" title="24.2. Ré-indexation régulière">Section 24.2</a> pour plus
      d'informations.
     </p></li><li class="listitem"><p>
      Vous avez modifié un paramètre de stockage (par exemple, fillfactor) pour
      un index et vous souhaitez vous assurer que la modification a été prise en
      compte.
     </p></li><li class="listitem"><p>
      Si la création d'un index échoue avec l'option <code class="literal">CONCURRENTLY</code>,
      cet index est laissé comme <span class="quote">« <span class="quote">invalide</span> »</span>. De tels index sont
      inutilisables mais il peut être pratique d'utiliser alors
      <code class="command">REINDEX</code> pour les reconstruire. Il est à noter que seul
      <code class="command">REINDEX INDEX</code> peut reconstruire un index invalide en
      parallèle.
     </p></li></ul></div><p>
  </p></div>

## Paramètres { id="id-1.9.3.163.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">INDEX</code></span></dt><dd><p>
      Recrée l'index spécifié. Cette forme de <code class="command">REINDEX</code>
      ne peut pas être exécutée à l'intérieur d'un bloc de transaction quand
      elle est utilisée avec un index partitionné.
     </p></dd><dt><span class="term"><code class="literal">TABLE</code></span></dt><dd><p>
      Recrée tous les index de la table spécifiée. Si la table a une seconde
      table <span class="quote">« <span class="quote">TOAST</span> »</span>, elle est aussi ré-indexée. Cette forme de
      <code class="command">REINDEX</code> ne peut pas être exécutée à l'intérieur d'un
      bloc de transaction quand elle est utilisée avec un index partitionné.
     </p></dd><dt><span class="term"><code class="literal">SCHEMA</code></span></dt><dd><p>
      Recrée tous les index du schéma spécifié. Si une table de ce schéma a
      une table secondaire (<span class="quote">« <span class="quote">TOAST</span> »</span>), elle est aussi ré-indexée.
      Les index sur les catalogues systèmes partagés sont aussi traités.
      Cette forme de <code class="command">REINDEX</code> ne peut pas être exécutée dans
      un bloc de transaction.
     </p></dd><dt><span class="term"><code class="literal">DATABASE</code></span></dt><dd><p>
      Recrée tous les index de la base de données en cours, sauf les catalogues
      systèmes. Les index des catalogues systèmes ne sont pas traités. Cette
      forme de <code class="command">REINDEX</code>
      ne peut pas être exécutée à l'intérieur d'un bloc de transaction.
     </p></dd><dt><span class="term"><code class="literal">SYSTEM</code></span></dt><dd><p>
      Recrée tous les index des catalogues système à l'intérieur de la base de
      données en cours. Les index sur les catalogues système partagés sont aussi
      inclus. Les index des tables utilisateur ne sont pas traités. Cette forme
      de <code class="command">REINDEX</code> ne peut pas être exécutée à l'intérieur d'un
      bloc de transaction.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de l'index, de la table ou de la base de données spécifique à
      ré-indexer. Les noms de table et d'index peuvent être qualifiés du nom du
      schéma. Actuellement, <code class="command">REINDEX DATABASE</code> et
      <code class="command">REINDEX SYSTEM</code> ne peuvent ré-indexer que la base de
      données en cours. Leur paramètre est optionnel, et, s'il est donné, il
      doit correspondre au nom de la base actuelle.
     </p></dd><dt><span class="term"><code class="literal">CONCURRENTLY</code></span></dt><dd><p>
      Lorsque cette option est utilisée, <span class="productname">PostgreSQL</span>
      va reconstruire l'index sans prendre de verrou pouvant empêcher les
      insertions, mises à jour et suppressions en parallèle sur la table ;
      alors qu'une réindexation standard empêche les écritures (mais pas les
      lectures) sur la table jusqu'à ce qu'elle soit terminée. Certaines mises
      en garde sont à prendre en compte lors de l'utilisation de cette option
       --  voir <a class="xref" href="sql-reindex.html#SQL-REINDEX-CONCURRENTLY" title="Reconstruire des index en parallèle">Reconstruire des index en parallèle</a>.
     </p><p>
      Pour les tables temporaires, <code class="command">REINDEX</code> est toujours non
      concurrent car aucune autre session ne peut y accéder, et qu'une
      réindexation non concurrente est moins coûteuse.
     </p></dd><dt><span class="term"><code class="literal">TABLESPACE</code></span></dt><dd><p>
      Spécifie le nouveau tablespace des index une fois reconstruits.
     </p></dd><dt><span class="term"><code class="literal">VERBOSE</code></span></dt><dd><p>
      Affiche un message de progression à chaque index traité.
     </p></dd><dt><span class="term"><em class="replaceable"><code>boolean</code></em></span></dt><dd><p>
      Indique si l'option sélectionnée doit être activée ou désactivée. Vous
      pouvez écrire <code class="literal">TRUE</code>, <code class="literal">ON</code>, ou
      <code class="literal">1</code> pour activer l'option, et <code class="literal">FALSE</code>,
      <code class="literal">OFF</code> ou <code class="literal">0</code> pour la désactiver. La
      valeur <em class="replaceable"><code>boolean</code></em> peut aussi
      être omise, auquel cas <code class="literal">TRUE</code> esy supposée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_tablespace</code></em></span></dt><dd><p>
      Le tablespace où les index seront reconstruits.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.163.7" }

<div class="pgContent"><p>
   Si vous suspectez la corruption d'un index sur une table utilisateur, vous
   pouvez simplement reconstruire cet index, ou tous les index de la table, en
   utilisant <code class="command">REINDEX INDEX</code> ou <code class="command">REINDEX
    TABLE</code>.
  </p><p>
   Les choses sont plus difficiles si vous avez besoin de récupérer la
   corruption d'un index sur une table système. Dans ce cas, il est important
   pour le système de ne pas avoir utilisé lui-même un des index suspects. (En
   fait, dans ce type de scénario, vous pourriez constater que les processus
   serveur s'arrêtent brutalement au lancement du service, mettant en cause l'utilisation
   des index corrompus.) Pour récupérer proprement, le serveur doit être lancé
   avec l'option <code class="option">-P</code>, qui inhibe l'utilisation des index pour
   les recherches dans les catalogues système.
  </p><p>
   Une autre façon est d'arrêter le serveur et de relancer le serveur
   <span class="productname">PostgreSQL</span> en mode simple utilisateur avec l'option
   <code class="option">-P</code> placée sur la ligne de commande. Ensuite,
   <code class="command">REINDEX DATABASE</code>, <code class="command">REINDEX SYSTEM</code>,
   <code class="command">REINDEX TABLE</code> ou <code class="command">REINDEX INDEX</code> peuvent être lancés
   suivant ce que vous souhaitez reconstruire. En
   cas de doute, utilisez la commande <code class="command">REINDEX SYSTEM</code> pour activer la
   reconstruction de tous les index système de la base de données. Enfin,
   quittez la session simple utilisateur du serveur et relancez le serveur en mode normal. Voir
   la page de référence de <a class="xref" href="app-postgres.html" title="postgres"><span class="refentrytitle"><span class="application">postgres</span></span></a> pour plus
   d'informations sur l'interaction avec l'interface du serveur en mode simple utilisateur.
  </p><p>
   Une session standard du serveur peut aussi être lancée avec
   <code class="option">-P</code> dans les options de la ligne de commande. La
   méthode pour ce faire varie entre les clients mais dans tous les clients
   basés sur <span class="application">libpq</span>, il est possible de configurer la variable
   d'environnement <code class="envar">PGOPTIONS</code> à <code class="literal">-P</code> avant de lancer le
   client. Notez que, bien que cette méthode ne verrouille
   pas les autres clients, il est conseillé d'empêcher les autres
   utilisateurs de se connecter à la base de données endommagée jusqu'à la fin
   des réparations.
  </p><p>
   <code class="command">REINDEX</code> est similaire à une suppression et à une nouvelle
   création de l'index. Dans les faits, le contenu de l'index est complètement
   recréé. Néanmoins, les considérations de verrouillage sont assez différentes.
   <code class="command">REINDEX</code> verrouille les écritures mais pas les lectures de
   la table mère de l'index. Il positionne également un verrou de type
   <code class="literal">ACCESS EXCLUSIVE</code> sur l'index en cours de traitement, ce
   qui bloque les lectures qui tentent de l'utiliser.  En particulier,
   l'optimiseur de requêtes essaie de prendre un verrou <code class="literal">ACCESS
   SHARE</code> sur chaque index de la table, quelque soit la requête, et de
   ce fait, <code class="command">REINDEX</code> bloque virtuellement toute requête sauf
   certaines requêtes préparées dont le plan a été mis en cache et qui n'utilise
   pas cet index.  Au contraire, <code class="command">DROP INDEX</code> prends
   temporairement un verrou de type <code class="literal">ACCESS EXCLUSIVE</code> sur la
   table parent, bloquant ainsi écritures et lectures.  Le <code class="command">CREATE
   INDEX</code> qui suit verrouille les écritures mais pas les
   lectures ; comme l'index n'existe pas, aucune lecture ne peut être
   tentée, signifiant qu'il n'y a aucun blocage et que les lectures sont
   probablement forcées de réaliser des parcours séquentiels complets.
  </p><p>
   Lors de l'exécution de <code class="command">REINDEX</code>, le paramètre <a class="xref" href="runtime-config-client.html#GUC-SEARCH-PATH">search_path</a> est modifié temporairement en
   <code class="literal">pg_catalog, pg_temp</code>.
  </p><p>
   Réindexer un seul index ou une table nécessite d'avoir le droit
   <code class="literal">MAINTAIN</code> sur la table. Notez que, bien qu'exécuter
   <code class="command">REINDEX</code> sur un index ou une table partitionné
   nécessite d'avoir le droit <code class="literal">MAINTAIN</code> sur la table
   partitionnée, de telles commandes ignorent la vérification du droit lors
   du traitement des partitions individuelles. Réindex un schéma ou une base
   nécessite d'être le propriétaire du schéma ou de la base, ou d'avoir les
   droits du rôle <a class="link" href="predefined-roles.html#PREDEFINED-ROLES-TABLE" title="Tableau 21.1. Rôles prédéfinis"><code class="literal">pg_maintain</code></a>.
   Notez
   que, du coup, il est parfois possible pour des utilisateurs standards de
   reconstruire les index de tables dont ils ne sont pas propriétaires
   Néanmoins, une exception spéciale ;
   <code class="command">REINDEX DATABASE</code>, <code class="command">REINDEX SCHEMA</code>,
   et <code class="command">REINDEX SYSTEM</code> ignoreront les index des catalogues
   partagés sauf si l'utilisateur a le droit <code class="literal">MAINTAIN</code> sur
   le catalogue.
  </p><p>
   Réindexer des index partitionnés ou des tables partitionnées est supporté
   avec les commandes respectives <code class="command">REINDEX INDEX</code> et
   <code class="command">REINDEX TABLE</code>. Chaque partition de la relation
   partitionnée est réindexée dans une transaction séparée. Ces commandes ne
   peuvent pas être utilisées à l'intérieur d'un bloc de transaction lors
   d'un travail sur une table partitionnée ou sur un index partitionnée.
  </p><p>
   Lors de l'utilisation de la clause <code class="literal">TABLESPACE</code> avec
   <code class="command">REINDEX</code> sur une table ou un index partitionné, seules
   les références du tablespace des partitions feuilles sont mises à jour.
   Comme les index partitionnées ne sont pas mis à jour, il est recommandé
   d'utiliser séparément <code class="command">ALTER TABLE ONLY</code> sur celles-ci
   pour que toute nouvelle partition attachée hérite du nouveau tablespace.
   En cas d'échec, il pourrait ne pas avoir déplacer tous les index vers le
   nouveau tablespace. Ré-exécuter la commande reconstruira les partitions
   feuilles et déplacera les index non traités précédemment vers le nouveau
   tablespace.
  </p><p>
   Si <code class="literal">SCHEMA</code>, <code class="literal">DATABASE</code> ou
   <code class="literal">SYSTEM</code> sont utilisés avec
   <code class="literal">TABLESPACE</code>, les relations systèmes sont ignorés et un
   simple message <code class="literal">WARNING</code> sera généré. Les index sur les
   tables TOAST sont reconstruits, mais pas déplacés dans le nouveau
   tablespace.
  </p></div>

### Reconstruire des index en parallèle { id="SQL-REINDEX-CONCURRENTLY" }

<div class="pgContent"><a id="id-1.9.3.163.7.12.2" class="indexterm"></a><p>
    Recréer un index peut interférer avec les opérations normales d'une base de
    données. Habituellement, <span class="productname">PostgreSQL</span> verrouille
    la table dont dépend l'index à reconstruire pour la protéger des écritures
    et reconstruit l'index complet avec un seul parcours de la table. Les autres
    transactions peuvent toujours lire la table mais si elles essaient d'insérer,
    mettre à jour ou supprimer des lignes dans la table, elles seront bloquées
    jusqu'à la fin de la reconstruction de l'index. Ceci peut avoir un effet
    sérieux si le système est une base en production. Les très grosses tables
    peuvent demander plusieurs heures pour être indexées. Même pour les petites
    tables, une reconstruction d'index peut bloquer les processus qui
    voudraient écrire dans la table pendant des périodes longues inacceptables
    sur un système de production.
   </p><p>
    <span class="productname">PostgreSQL</span> supporte la reconstruction des index
    sans verrouillage des écritures. Cette méthode est appelée en précisant
    l'option <code class="literal">CONCURRENTLY</code> de <code class="command">REINDEX</code>.
    Quand cette option est utilisée, <span class="productname">PostgreSQL</span>
    doit réaliser deux parcours de table pour chaque index à reconstruire et
    doit attendre la fin de toutes les transactions existantes qui
    peuvent utiliser cet index. Du coup, cette méthode requiert
    plus de travail qu'une reconstruction standard de l'index et est bien plus
    longue à se terminer puisqu'elle doit également attendre la fin des
    transactions en cours qui pourraient modifier cet index. Néanmoins, comme
    cela autorise la poursuite des opérations pendant la reconstruction de
    l'index, cette méthode est utile pour reconstruire des index dans un
    environnement en production. Bien sûr, la charge CPU et I/O supplémentaire
    imposée par la recréation de l'index peut ralentir les autres opérations.
   </p><p>
    Les étapes suivantes interviennent dans la ré-indexation en parallèle.
    Chaque étape se déroule dans une transaction séparée. Si plusieurs index
    doivent être reconstruits, alors chaque étape itérera sur l'ensemble des
    index avant de passer à l'étape suivante.

    </p><div class="orderedlist"><ol class="orderedlist" type="1"><li class="listitem"><p>
       Une nouvelle définition transitoire de l'index est ajoutée au catalogue
       <code class="literal">pg_index</code>. Cette définition sera utilisée pour
       remplacer celle de l'ancien index. Un verrou
       <code class="literal">SHARE UPDATE EXCLUSIVE</code> est posé au niveau de la
       session sur les index reconstruits ainsi que sur les tables qui leurs
       sont associées pour éviter toute modification de structure pendant le
       processus.
      </p></li><li class="listitem"><p>
       Une première itération de construction de l'index est réalisée pour
       chaque nouvel index. Dès que l'index est construit, son marqueur
       <code class="literal">pg_index.indisready</code> est positionné à
       <span class="quote">« <span class="quote">true</span> »</span> pour le rendre disponible aux insertions et visible
       aux autres transactions dès que la session ayant procédé à la
       construction est terminée. Cette étape est réalisée dans une transaction
       séparée pour chaque index.
      </p></li><li class="listitem"><p>
       Ensuite, une seconde itération est réalisée pour ajouter les
       enregistrements qui ont été créés pendant que la première itération
       était exécutée. Cette étape est également réalisée dans une transaction
       séparée pour chaque index.
      </p></li><li class="listitem"><p>
       Toutes les contraintes qui font référence à l'index reconstruit sont
       changées pour pointer sur la nouvelle définition d'index, et le nom
       des index sont également changés. À ce stade,
       <code class="literal">pg_index.indisvalid</code> est positionné à <span class="quote">« <span class="quote">true</span> »</span>
       pour le nouvel index et à <span class="quote">« <span class="quote">false</span> »</span> pour l'ancien. Une
       invalidation de cache est alors demandée entraînant l'annulation de
       toutes les sessions référençant l'ancien index.
      </p></li><li class="listitem"><p>
       Les anciens index voient leurs marqueurs
       <code class="literal">pg_index.indisready</code> positionnés à <span class="quote">« <span class="quote">false</span> »</span>
       pour y empêcher tout nouvel ajout d'enregistrement, après avoir attendu
       que les requêtes en cours qui pourraient faire référence à ces index se
       terminent.
      </p></li><li class="listitem"><p>
       Les anciens index sont supprimés. Les verrous de session <code class="literal">SHARE
        UPDATE EXCLUSIVE</code> pour les index et leurs tables sont relâchés.
      </p></li></ol></div><p>
   </p><p>
    Si un problème survient pendant la recréation des index, comme une
    violation d'unicité dans un index unique par exemple, la commande
    <code class="command">REINDEX</code> va échouer mais laisser le nouvel index
    <span class="quote">« <span class="quote">invalide</span> »</span> en plus de celui qui existait déjà. L'index sera
    ignoré par les requêtes car il pourrait être incomplet ; cependant, il
    entraînera encore un surcoût lors des mises à jour. La commande
    <span class="application">psql</span> <code class="command">\d</code> rapportera un tel
    index comme <code class="literal">INVALID</code> :

    </p><pre class="programlisting">
postgres=# \d tab
       Table "public.tab"
 Column |  Type   | Modifiers
--------+---------+-----------
 col    | integer |
Indexes:
    "idx" btree (col)
    "idx_ccnew" btree (col) INVALID
    </pre><p>

    Si l'index marqué <code class="literal">INVALID</code> a pour suffixe
    <code class="literal">_ccnew</code>, alors il correspond à l'index transitoire créé
    pendant l'opération concurrente, et la méthode de récupération recommandée
    est de le supprimer en utilisant <code class="literal">DROP INDEX</code>, puis de
    tenter de nouveau un <code class="command">REINDEX CONCURRENTLY</code>. Si l'index
    invalide a pour suffixe <code class="literal">_ccold</code>, il correspond à l'index
    original qui n'a pas pu être supprimé ; la méthode de récupération
    recommandé est de seulement supprimer l'index car la reconstruction a
    réussi.
    Un nombre différent de zéro peut être ajouté au suffixe des noms d'index invalides
    pour qu'ils restent uniques, par exemple <code class="literal">_ccnew1</code>,
    <code class="literal">_ccold2</code>, etc.
   </p><p>
    La construction normale d'index permet d'autres constructions d'index sur
    la même table simultanément, mais uniquement une seule création d'index en
    parallèle peut être réalisée sur une table à la fois. Dans les deux cas,
    il n'est pas permis de procéder à une modification de structure de la table
    pendant l'opération. Une autre différence est que les commandes
    <code class="command">REINDEX TABLE</code> ou <code class="command">REINDEX INDEX</code>
    classiques peuvent être exécutées à l'intérieur d'un bloc de transaction,
    alors que ce n'est pas le cas avec <code class="command">REINDEX CONCURRENTLY</code>.
   </p><p>
    Comme toute transaction longue, <code class="command">REINDEX</code> sur une table
    peut affecter les lignes supprimables par un <code class="command">VACUUM</code>
    concurrent sur toute autre table.
   </p><p>
    <code class="command">REINDEX SYSTEM</code> ne supporte pas
    <code class="command">CONCURRENTLY</code> puisque les catalogues systèmes ne peuvent
    pas être re-indexés en parallèle.
   </p><p>
    En outre, les index des contraintes d'exclusion ne peuvent pas être
    reconstruits en parallèle. Si un tel index est appelé directement dans
    cette commande, une erreur est soulevée. Si une table ou base de données
    avec des index de contraintes d'exclusion est ré-indexée en parallèle, ces
    index seront ignorés. (Il est toutefois possible de reconstruire de tels
    index sans l'option <code class="command">CONCURRENTLY</code>.)
   </p><p>
     Chaque processus exécutant <code class="command">REINDEX</code> indiquera sa
     progression dans la vue
     <code class="structname">pg_stat_progress_create_index</code>. Voir
     <a class="xref" href="progress-reporting.html#CREATE-INDEX-PROGRESS-REPORTING" title="27.4.4. Rapporter la progression du CREATE INDEX">Section 27.4.4</a> pour les détails.
   </p></div>

## Exemples { id="id-1.9.3.163.8" }

<div class="pgContent"><p>
   Reconstruit un index simple :

   </p></div>

```sql
REINDEX INDEX my_index;
   
```

<div class="pgContent"><p>
  </p><p>
   Recrée les index sur la table <code class="literal">ma_table</code> :

   </p></div>

```sql
REINDEX TABLE ma_table;
   
```

<div class="pgContent"><p>
  </p><p>
   Reconstruit tous les index d'une base de données particulière sans
   faire confiance à la validité des index système :

   </p><pre class="programlisting">$ <strong class="userinput"><code>export PGOPTIONS="-P"</code></strong>
$ <strong class="userinput"><code>psql broken_db</code></strong>
...
broken_db=&gt; REINDEX DATABASE broken_db;
broken_db=&gt; \q
   </pre><p>
   Reconstruit les index d'une table tout en ne bloquant pas les opérations de
   lectures et d'écriture sur les relations impliquées lors de la
   réindexation :

   </p></div>

```sql
REINDEX TABLE CONCURRENTLY my_broken_table;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.163.9" }

<div class="pgContent"><p>
   Il n'existe pas de commande <code class="command">REINDEX</code> dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.163.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createindex.html" title="CREATE INDEX"><span class="refentrytitle">CREATE INDEX</span></a>, <a class="xref" href="sql-dropindex.html" title="DROP INDEX"><span class="refentrytitle">DROP INDEX</span></a>, <a class="xref" href="app-reindexdb.html" title="reindexdb"><span class="refentrytitle" id="APP-REINDEXDB-TITLE"><span class="application">reindexdb</span></span></a>, <a class="xref" href="progress-reporting.html#CREATE-INDEX-PROGRESS-REPORTING" title="27.4.4. Rapporter la progression du CREATE INDEX">Section 27.4.4</a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-refreshmaterializedview.html" title="REFRESH MATERIALIZED VIEW"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> REFRESH MATERIALIZED VIEW</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-reindex.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-release-savepoint.html" title="RELEASE SAVEPOINT">RELEASE SAVEPOINT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-reindex.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/reindex.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
