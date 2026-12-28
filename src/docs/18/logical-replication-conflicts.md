---
title: "29.7. Conflits"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Conflits</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/logical-replication-conflicts.html">17</a> / <a href="../16/logical-replication-conflicts.html">16</a> / <a href="../15/logical-replication-conflicts.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="logical-replication-gencols.html" title="29.6. Réplication d&#x27;une colonne générée"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 29.6. Réplication d&#x27;une colonne générée</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/logical-replication-conflicts.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logical-replication-restrictions.html" title="29.8. Restrictions">29.8. Restrictions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 29\.7\. Conflits { id="LOGICAL-REPLICATION-CONFLICTS" }

<div class="pgContent"><p>
   La réplication logique se comporte de la même manière pour les opérations DML
   dans le sens où les données seront mises à jour même si la modification a été
   faite en local sur la base abonnée. Si les données entrantes entrainent des
   violations de contrainte d'intégrité, la réplication s'arrête. Cela sera
   référencé comme un <em class="firstterm">conflit</em>. Lorsque l'on réplique des
   opérations <code class="command">UPDATE</code> ou <code class="command">DELETE</code>, les
   données manquantes sont aussi considérées comme un
   <em class="firstterm">conflit</em>, mais cela ne se termine pas avec une erreur
   et de telles opérations seront simplement ignorées.
  </p><p>
  Une trace supplémentaire est déclenchée et les statistiques sur les conflits
  sont enregistrées (disponibles dans la vue
   <a class="link" href="monitoring-stats.html#MONITORING-PG-STAT-SUBSCRIPTION-STATS" title="27.2.9. pg_stat_subscription_stats"><code class="structname">pg_stat_subscription_stats</code></a>)
   dans les cas suivants <em class="firstterm">conflict</em> :
   </p><div class="variablelist"><dl class="variablelist"><dt id="CONFLICT-INSERT-EXISTS"><span class="term"><code class="literal">insert_exists</code></span> <a href="#CONFLICT-INSERT-EXISTS" class="id_link">#</a></dt><dd><p>
       Insérer une ligne qui viole une contrainte d'unicité <code class="literal">NOT
       DEFERRABLE</code>. Notez que pour tracer des détails comme l'origine
       et la date et heure de validation de la clé en conflit,
       <a class="link" href="runtime-config-replication.html#GUC-TRACK-COMMIT-TIMESTAMP"><code class="varname">track_commit_timestamp</code></a>
       doit être activé sur l'abonné. Dans ce cas, une erreur sera levée
       jusqu'à ce que le conflit soit résolu manuellement.
      </p></dd><dt id="CONFLICT-UPDATE-ORIGIN-DIFFERS"><span class="term"><code class="literal">update_origin_differs</code></span> <a href="#CONFLICT-UPDATE-ORIGIN-DIFFERS" class="id_link">#</a></dt><dd><p>
       Mettre à jour une ligne qui a été précédemment modifiée par une autre
       origine. Notez que ce conflit peut seulement être détecté quand
       <a class="link" href="runtime-config-replication.html#GUC-TRACK-COMMIT-TIMESTAMP"><code class="varname">track_commit_timestamp</code></a>
       est activé sur l'abonné. Actuellement, une mise à jour est toujours
       appliquée quelque soit l'origine de la ligne locale.
      </p></dd><dt id="CONFLICT-UPDATE-EXISTS"><span class="term"><code class="literal">update_exists</code></span> <a href="#CONFLICT-UPDATE-EXISTS" class="id_link">#</a></dt><dd><p>
       La valeur mise à jour d'une ligne viole la contrainte d'unicité
       <code class="literal">NOT DEFERRABLE</code>. Notez que pour tracer des détails
       comme l'origine et la date et heure de validation de la clé en conflit,
       <a class="link" href="runtime-config-replication.html#GUC-TRACK-COMMIT-TIMESTAMP"><code class="varname">track_commit_timestamp</code></a>
       doit être activé sur l'abonné. Dans ce cas, une erreur sera levée
       jusqu'à ce que le conflit soit résolu manuellement. Notez que lors de la
       mise à jour d'une table partitionnée, si la valeur de la ligne mise à
       jour satisfait une autre contrainte de partitionnement résultant en
       l'insertion de la ligne dans une nouvelle partition, le conflit
       <code class="literal">insert_exists</code> peut survenir si la nouvelle ligne viole
       la contrainte d'unicité <code class="literal">NOT DEFERRABLE</code>.
      </p></dd><dt id="CONFLICT-UPDATE-MISSING"><span class="term"><code class="literal">update_missing</code></span> <a href="#CONFLICT-UPDATE-MISSING" class="id_link">#</a></dt><dd><p>
       La ligne à mettre à jour n'a pas été trouvée. La mise à jour sera
       simplement ignorée dans ce scénario.
      </p></dd><dt id="CONFLICT-DELETE-ORIGIN-DIFFERS"><span class="term"><code class="literal">delete_origin_differs</code></span> <a href="#CONFLICT-DELETE-ORIGIN-DIFFERS" class="id_link">#</a></dt><dd><p>
       Supprimer une ligne qui a été modifiée précédemment par une autre
       origine. Notez que ce conflit peut seulement être détecté quand
       <a class="link" href="runtime-config-replication.html#GUC-TRACK-COMMIT-TIMESTAMP"><code class="varname">track_commit_timestamp</code></a>
       est activé sur l'abonné. Actuellement, la suppression est toujours
       appliquée quelque soit l'origine de la ligne locale.
      </p></dd><dt id="CONFLICT-DELETE-MISSING"><span class="term"><code class="literal">delete_missing</code></span> <a href="#CONFLICT-DELETE-MISSING" class="id_link">#</a></dt><dd><p>
       La ligne à supprimer n'a pas été trouvée. La suppression sera simplement
       ignorée dans ce scénario.
      </p></dd><dt id="CONFLICT-MULTIPLE-UNIQUE-CONFLICTS"><span class="term"><code class="literal">multiple_unique_conflicts</code></span> <a href="#CONFLICT-MULTIPLE-UNIQUE-CONFLICTS" class="id_link">#</a></dt><dd><p>
       Insérer ou mettre à jour une ligne viole plusieurs contraintes d'unicité
       <code class="literal">NOT DEFERRABLE</code>. Notez que pour tracer des détails
       comme l'origine et la date et heure des clés en conflit, il faut
       s'assurer que
       <a class="link" href="runtime-config-replication.html#GUC-TRACK-COMMIT-TIMESTAMP"><code class="varname">track_commit_timestamp</code></a>
       est activé sur l'abonné. Dans ce cas, une erreur sera levée jusqu'à ce
       que le conflit soit résolu manuellement.
      </p></dd></dl></div><p>
    Notez qu'il y a d'autres scénarios de conflit comme par exemple les
    violations de contraintes d'exclusion. Actuellement, nous ne fournissons
    pas de détails supplémentaires dans les traces pour ces scénarios.
  </p><p>
   Le format de la trace pour les conflits de réplication logique ressemble à
   ceci :
</p><pre class="synopsis">
LOG:  conflict detected on relation "<em class="replaceable"><code>nom_schéma</code></em>.<em class="replaceable"><code>nom_table</code></em>": conflict=<em class="replaceable"><code>type_conflit</code></em>
DETAIL:  <em class="replaceable"><code>explication_détaillée</code></em>.
{<em class="replaceable"><code>informations_supplémentaires</code></em> [; ... ]}.

<span class="phrase">où <em class="replaceable"><code>informations_supplémentaires</code></em> fait partie de :</span>

    <code class="literal">Key</code> (<em class="replaceable"><code>nom_colonne</code></em> [<span class="optional">, ...</span>])=(<em class="replaceable"><code>valeur_colonne</code></em> [<span class="optional">, ...</span>])
    <code class="literal">existing local row</code> [<span class="optional">(<em class="replaceable"><code>column_name</code></em> [<span class="optional">, ...</span>])=</span>](<em class="replaceable"><code>column_value</code></em> [<span class="optional">, ...</span>])
    <code class="literal">remote row</code> [<span class="optional">(<em class="replaceable"><code>column_name</code></em> [<span class="optional">, ...</span>])=</span>](<em class="replaceable"><code>column_value</code></em> [<span class="optional">, ...</span>])
    <code class="literal">replica identity</code> {(<em class="replaceable"><code>nom_colonne</code></em> [<span class="optional">, ...</span>])=(<em class="replaceable"><code>valeur_colonne</code></em> [<span class="optional">, ...</span>]) | full [<span class="optional">(<em class="replaceable"><code>nom_colonne</code></em> [<span class="optional">, ...</span>])=</span>](<em class="replaceable"><code>valeur_colonne</code></em> [<span class="optional">, ...</span>])}
</pre><p>

   La trace fournit les informations suivantes :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">LOG</code></span></dt><dd><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
          <em class="replaceable"><code>nom_schéma</code></em>.<em class="replaceable"><code>nom_table</code></em>
          identifie la relation locale impliquée dans le conflit.
         </p></li><li class="listitem"><p>
          <em class="replaceable"><code>type_conflit</code></em> est le type de conflit
          survenu (par exemple <code class="literal">insert_exists</code>,
          <code class="literal">update_exists</code>).
         </p></li></ul></div></dd><dt><span class="term"><code class="literal">DETAIL</code></span></dt><dd><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
         <em class="replaceable"><code>explication_détaillée</code></em>
         inclut l'origine, l'identifiant de transaction et les date et heure
         de la transaction qui a modifié la ligne locale existante, si
         disponible.
        </p></li><li class="listitem"><p>
         La section <code class="literal">Key</code> inclut les valeurs de la clé de la
         ligne locale qui a violé une contrainte d'unicité pour les conflits
         <code class="literal">insert_exists</code>, <code class="literal">update_exists</code> ou
         <code class="literal">multiple_unique_conflicts</code>.
        </p></li><li class="listitem"><p>
         La section <code class="literal">existing local tuple</code> inclut la ligne
         locale si son origine diffère de la ligne distante pour les conflits
         <code class="literal">update_origin_differs</code> ou
         <code class="literal">delete_origin_differs</code>, ou si la valeur de la clé
         entre en conflit avec la ligne distante pour les conflits
         <code class="literal">insert_exists</code>, <code class="literal">update_exists</code> ou
         <code class="literal">multiple_unique_conflicts</code>.
        </p></li><li class="listitem"><p>
         La section <code class="literal">remote tuple</code> inclut la nouvelle ligne
         de l'opération distante d'insertion ou de mise à jour qui a causé le
         conflit. Notez que pour une opération de mise à jour, la valeur de la
         colonne de la nouvelle ligne sera NULL si la valeur n'est pas modifiée
         ou placée dans un TOAST.
        </p></li><li class="listitem"><p>
         La section <code class="literal">replica identity</code> inclut les valeurs de
         la clé d'identité de réplicat qui ont été utilisé pour la ligne locale
         existante qui doit être mise à jour ou supprimée. Cela peut inclure
         la valeur complète de la ligne si la relation locale est marquée avec
         <a class="link" href="sql-altertable.html#SQL-ALTERTABLE-REPLICA-IDENTITY-FULL"><code class="literal">REPLICA
         IDENTITY FULL</code></a>.
        </p></li><li class="listitem"><p>
         <em class="replaceable"><code>nom_colonne</code></em> est le nom
         de la colonne. Pour les cas <code class="literal">existing local tuple</code>,
         <code class="literal">remote tuple</code> et <code class="literal">replica identity
         full</code>, les noms de colonne sont tracés uniquement si
         l'utilisateur n'a pas le droit d'accéder à toutes les colonnes de la
         table. Si les noms de colonne sont présents, ils apparaissent dans le
         même ordre que les valeurs correspondantes.
        </p></li><li class="listitem"><p>
         <em class="replaceable"><code>valeur_colonne</code></em> est la
         valeur de la colonne. Les valeurs volumineuses sont tronquées à
         64 octets.
        </p></li><li class="listitem"><p>
         Notez que dans le cas d'un conflit
         <code class="literal">multiple_unique_conflicts</code>, plusieurs lignes
         <em class="replaceable"><code>explication_détaillée</code></em>
         et <em class="replaceable"><code>informations_supplémentaires</code></em>
         seront générées, chacune détaillant l'information de conflit associée
         à des contraintes d'unicité distinctes.
        </p></li></ul></div></dd></dl></div><p>
  </p><p>
   Les opérations de réplication logique sont réalisées avec les droits du
   propriétaire de la souscription. Les échecs de droit sur les tables cibles
   causeront des conflits de réplication, tout autant que l'activation de <a class="link" href="ddl-rowsecurity.html" title="5.9. Politiques de sécurité niveau ligne">politiques de sécurité au niveau ligne</a> sur
   des tables cibles et pour lesquels le propriétaire de la souscription est
   sujet des politiques de sécurité, sans chercher si une politique rejetterait
   habituellement les opérations <code class="command">INSERT</code>,
   <code class="command">UPDATE</code>, <code class="command">DELETE</code> ou
   <code class="command">TRUNCATE</code> en cours de réplication. Cette restriction sur
   les politiques de sécurité niveau ligne pourrait être supprimée dans une
   prochaine version de <span class="productname">PostgreSQL</span>.
  </p><p>
   Lorsqu'un conflit entraine une erreur, cela stoppe la réplication ; Le
   conflit devra être résolu manuellement par un utilisateur. Des informations
   détaillées concernant le conflit seront disponibles dans les journaux
   applicatifs de l'instance abonnée.
  </p><p>
   La résolution peut être réalisée, soit en changeant les données ou les droits
   sur la base abonnée pour qu'elles ne soient plus en conflit avec les données
   entrantes ou en évitant les transactions qui sont en conflit avec les données
   existantes. Quand un conflit produit une erreur, la réplication ne peut pas
   continuer et le processus worker de la réplication logique émet un message du
   type suivant dans les journaux applicatifs de l'abonné :
</p><pre class="screen">
ERROR:  conflict detected on relation "public.test": conflict=insert_exists
DETAIL:  Key already exists in unique index "t_pkey", which was modified locally in transaction 740 at 2024-06-26 10:47:04.727375+08.
Key (c)=(1); existing local row (1, 'local'); remote tuple (1, 'remote').
CONTEXT:  processing remote data for replication origin "pg_16395" during "INSERT" for replication target relation "public.test" in transaction 725 finished at 0/14C0378
</pre><p>
   Le LSN de la transaction qui contient le changement violant la contrainte et
   le nom d'origine de réplication peuvent être trouvés à partir du journal
   applicatif du serveur (LSN 0/14C0378 et origine de réplication
   <code class="literal">pg_16395</code> dans le cas ci-dessus). La transaction qui a
   produit le conflit peut être ignorée en utilisant l'instruction
   <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-SKIP"><code class="command">ALTER SUBSCRIPTION
    ... SKIP</code></a> avec le LSN final (LSN
   0/14C0378). Le LSN final pourrait être un LSN sur lequel la transaction est
   validée ou préparée sur le publieur. La transaction peut aussi être ignorée
   en appelant la fonction <a class="link" href="functions-admin.html#PG-REPLICATION-ORIGIN-ADVANCE"><code class="function">pg_replication_origin_advance()</code></a>.
   Avant d'utiliser cette fonction, la souscription doit être désactivée
   temporairement soit par <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-DISABLE">
   <code class="command">ALTER SUBSCRIPTION ... DISABLE</code></a>
   soit en utilisant l'option <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-PARAMS-WITH-DISABLE-ON-ERROR"><code class="literal">disable_on_error</code></a>
   de la souscription. Ensuite, vous pouvez utiliser la fonction
   <code class="function">pg_replication_origin_advance()</code> avec
   <em class="parameter"><code>node_name</code></em> (<code class="literal">pg_16395</code>) et le LSN
   suivant du LSN final (0/14C0379). La position actuelle des origines peut être
   trouvée dans la vue système <a class="link" href="view-pg-replication-origin-status.html" title="53.19. pg_replication_origin_status"><code class="structname">pg_replication_origin_status</code></a>.
   Merci de noter qu'ignorer la transaction complète inclut d'ignorer des
   changements qui pourraient ne pas violer des contraintes. Ceci peut rendre
   l'abonné incohérent très facilement.
   Les détails supplémentaires concernant les lignes en conflit, comme leur
   origine et l'horodatage de la validation sont disponibles dans la ligne
   <code class="literal">DETAIL</code> de la trace. Mais notez que cette information est
   uniquement disponible quand
   <a class="link" href="runtime-config-replication.html#GUC-TRACK-COMMIT-TIMESTAMP"><code class="varname">track_commit_timestamp</code></a>
   est activé sur l'abonné. Les utilisateurs peuvent utiliser cette information
   pour décider s'il faut conserver la modification locale ou adopter la
   modification distante. Par exemple, la ligne <code class="literal">DETAIL</code> dans
   la trace ci-dessus indique que la ligne existante a été modifiée localement.
   Les utilisateurs peuvent réaliser manuellement un
   <span class="foreignphrase"><em class="foreignphrase"></em></span>.
  </p><p>
   Quand le mode <a class="link" href="sql-createsubscription.html#SQL-CREATESUBSCRIPTION-PARAMS-WITH-STREAMING"><code class="literal">streaming</code></a>
   vaut <code class="literal">parallel</code>, le LSN final des transactions en échec peut ne pas être
   journalisé. Dans ce cas, il peut être nécessaire de changer le mode
   de flux (streaming) à <code class="literal">on</code> ou <code class="literal">off</code> et provoquer
   les même conflits encore pour que le LSN final des transactions échouées soit écrit dans
   le journal du serveur. Pour l'utilisation du LSN final, veuillez vous reférer à
   <a class="link" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION"><code class="command">ALTER SUBSCRIPTION ... SKIP</code></a>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="logical-replication-gencols.html" title="29.6. Réplication d&#x27;une colonne générée"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 29.6. Réplication d&#x27;une colonne générée</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/logical-replication-conflicts.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logical-replication-restrictions.html" title="29.8. Restrictions">29.8. Restrictions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/logical-replication-conflicts.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/logical-replication.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
