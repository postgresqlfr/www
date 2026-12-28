---
title: "TRUNCATE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">TRUNCATE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-truncate.html">18</a> / <strong>17</strong> / <a href="../16/sql-truncate.html">16</a> / <a href="../15/sql-truncate.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-start-transaction.html" title="START TRANSACTION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> START TRANSACTION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-truncate.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-unlisten.html" title="UNLISTEN">UNLISTEN <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-TRUNCATE"></a><div class="titlepage"></div><a id="id-1.9.3.181.1" class="indexterm"></a></div>

## <span class="refentrytitle">TRUNCATE</span>

<div class="pgContent"><p>TRUNCATE — vide une table ou un ensemble de tables</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">TRUNCATE [ TABLE ] [ ONLY ] <em class="replaceable"><code>nom</code></em> [ * ] [, ... ]
    [ RESTART IDENTITY | CONTINUE IDENTITY ] [ CASCADE | RESTRICT ]
  </pre></div>

## Description { id="id-1.9.3.181.5" }

<div class="pgContent"><p>
   La commande <code class="command">TRUNCATE</code> supprime rapidement toutes les
   lignes d'un ensemble de tables. Elle a le même effet qu'un
   <code class="command">DELETE</code> non qualifié sur chaque table, mais comme elle ne
   parcourt par la table, elle est plus rapide. De plus, elle récupère
   immédiatement l'espace disque, évitant ainsi une opération
   <code class="command">VACUUM</code>. Cette commande est particulièrement utile pour
   les tables volumineuses.
  </p></div>

## Paramètres { id="id-1.9.3.181.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'une table à vider (pouvant être qualifié par le schéma). Si la
      clause <code class="literal">ONLY</code> est précisée avant le nom de la table,
      seule cette table est tronquée. Dans le cas contraire, la table et toutes
      ses tables filles (si elle en a) sont tronquées. En option,
      <code class="literal">*</code> peut être ajouté après le nom de la table pour
      indiquer explicitement que les tables filles sont inclues.
     </p></dd><dt><span class="term"><code class="literal">RESTART IDENTITY</code></span></dt><dd><p>
      Redémarre les séquences intégrées aux colonnes des tables tronquées.
     </p></dd><dt><span class="term"><code class="literal">CONTINUE IDENTITY</code></span></dt><dd><p>
      Ne change pas la valeur des séquences. C'est la valeur par défaut.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Vide toutes les tables qui ont des références de clés étrangères sur une
      des tables nommées et sur toute table ajoutée au groupe à cause du
      <code class="literal">CASCADE</code>.
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse le vidage si une des tables a des références de clés étrangères
      sur une table qui ne sont pas listées dans la commande. Cette option est
      active par défaut.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.181.7" }

<div class="pgContent"><p>
   Vous devez avoir le droit <code class="literal">TRUNCATE</code> sur la table que vous
   voulez tronquer.
  </p><p>
   <code class="command">TRUNCATE</code> nécessite un verrou d'accès exclusif
   (<code class="literal">ACCESS EXCLUSIVE</code>) sur chaque table qu'il traite, ce qui
   bloque toutes les autres opérations en parallèle sur cette table. Quand
   <code class="literal">RESTART IDENTITY</code> est spécifié, toutes les séquences qui
   doivent être réinitialisées ont un verrou exclusif. Si un
   accès concurrent est nécessaire, alors la commande
   <code class="command">DELETE</code> doit être utilisée.
  </p><p>
   <code class="command">TRUNCATE</code> ne peut pas être utilisé sur une table
   référencée par d'autres tables au travers de clés étrangères, sauf si ces
   tables sont aussi comprises dans la commande. Dans le cas contraire, la
   vérification nécessiterait des parcours complets de tables, ce qui n'est pas
   le but de la commande <code class="command">TRUNCATE</code>. L'option
   <code class="literal">CASCADE</code> est utilisable pour inclure automatiquement
   toutes les tables dépendantes  --  faites attention lorsque vous utilisez
   cette option parce que vous pourriez perdre des données que vous auriez
   souhaitez conserver ! Notez en particulier que, quand la table à
   tronquer est une partition, les partitions filles ne sont pas touchées mais
   la cascade survient pour toutes les tables référencées et toutes leurs
   partitions sans distinction.
  </p><p>
   <code class="command">TRUNCATE</code> ne déclenchera aucun trigger <code class="literal">ON
    DELETE</code> qui pourrait exister sur les tables. Par contre, il
   déclenchera les triggers <code class="literal">ON TRUNCATE</code>. Si des triggers
   <code class="literal">ON TRUNCATE</code> sont définis sur certaines des tables,
   alors tous les triggers <code class="literal">BEFORE TRUNCATE</code> sont déclenchés
   avant que le troncage n'intervienne, et tous les triggers <code class="literal">AFTER
    TRUNCATE</code> sont déclenchés après la réalisation du dernier
   troncage et toutes les séquences sont réinitialisées. Les triggers se
   déclencheront dans l'ordre de traitement des
   tables (tout d'abord celles listées dans la commande, puis celles ajoutées
   à cause des cascades).
  </p><p>
   <code class="command">TRUNCATE</code> n'est pas sûre au niveau MVCC. Après la
   troncature, la table apparaîtra vide aux transactions concurrentes si elles
   utilisent une image prise avant la troncature. Voir <a class="xref" href="mvcc-caveats.html" title="13.6. Avertissements">Section 13.6</a> pour plus de détails.
  </p><p>
   <code class="command">TRUNCATE</code> est compatible avec le système des transactions.
   Les données seront toujours disponibles si la transaction est annulée.
  </p><p>
   Quand <code class="literal">RESTART IDENTITY</code> est spécifié, les opérations
   <code class="command">ALTER SEQUENCE RESTART</code> impliquées sont aussi réalisées
   de façon transactionnelles. Autrement dit, elles seront annulées si la
   transaction n'est pas validée. Faites attention au fait que si
   des opérations supplémentaires sur les séquences impliquées est faite avant
   l'annulation de la transaction, les effets de ces opérations sur les
   séquences seront aussi annulés mais pas les effets sur
   <code class="function">currval()</code> ; autrement dit, après la transaction,
   <code class="function">currval()</code> continuera à refléter la dernière valeur de
   la séquence obtenue au sein de la transaction échouée, même si la séquence
   elle-même pourrait ne plus être en adéquation avec cela. C'est similaire
   au comportement habituel de <code class="function">currval()</code> après une
   transaction échouée.
  </p><p>
   <code class="command">TRUNCATE</code> peut être utilisé pour les tables distantes si
   c'est supporté par le <span class="quote">« <span class="quote">Foreign Data Wrapper</span> »</span>. Voir, par exemple,
   <a class="xref" href="postgres-fdw.html" title="F.36. postgres_fdw -- accéder à des données enregistrées dans des serveurs PostgreSQL externes">postgres_fdw</a>.
  </p></div>

## Exemples { id="id-1.9.3.181.8" }

<div class="pgContent"><p>
   Vider les tables <code class="literal">grossetable</code> et
   <code class="literal">grandetable</code> :

   </p></div>

```sql
TRUNCATE grossetable, grandetable;
   
```

<div class="pgContent"><p>
  </p><p>
   La même chose, en réinitialisant les générateurs des séquences
   associées :

   </p></div>

```sql
TRUNCATE bigtable, fattable RESTART IDENTITY;
   
```

<div class="pgContent"><p>
  </p><p>
   Vide la table <code class="literal">uneautretable</code>, et cascade cela à toutes
   les tables qui référencent <code class="literal">uneautretable</code> via des
   contraintes de clés étrangères :

   </p></div>

```sql
TRUNCATE uneautretable CASCADE;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.181.9" }

<div class="pgContent"><p>
   Le standard SQL:2008 inclut une commande <code class="command">TRUNCATE</code> avec la
   syntaxe <code class="literal">TRUNCATE TABLE <em class="replaceable"><code>nom_table</code></em></code>.
   Les clauses <code class="literal">CONTINUE IDENTITY</code>/<code class="literal">RESTART IDENTITY</code>
   font aussi partie du standard mais ont une signification légèrement différente,
   quoique en rapport. Certains des comportements de concurrence de cette commande
   sont laissés au choix de l'implémentation par le standard, donc les notes
   ci-dessus doivent être comprises et comparées avec les autres implémentations
   si nécessaire.
  </p></div>

## Voir également { id="id-1.9.3.181.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-delete.html" title="DELETE"><span class="refentrytitle">DELETE</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-start-transaction.html" title="START TRANSACTION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> START TRANSACTION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-truncate.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-unlisten.html" title="UNLISTEN">UNLISTEN <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-truncate.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/truncate.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
