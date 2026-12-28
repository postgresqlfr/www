---
title: "SET TRANSACTION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SET TRANSACTION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-set-transaction.html">18</a> / <strong>17</strong> / <a href="../16/sql-set-transaction.html">16</a> / <a href="../15/sql-set-transaction.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-set-session-authorization.html" title="SET SESSION AUTHORIZATION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SET SESSION AUTHORIZATION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-set-transaction.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-show.html" title="SHOW">SHOW <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-SET-TRANSACTION"></a><div class="titlepage"></div><a id="id-1.9.3.178.1" class="indexterm"></a><a id="id-1.9.3.178.2" class="indexterm"></a><a id="id-1.9.3.178.3" class="indexterm"></a></div>

## <span class="refentrytitle">SET TRANSACTION</span>

<div class="pgContent"><p>SET TRANSACTION — initialise les caractéristiques de la transaction
   actuelle</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">SET TRANSACTION <em class="replaceable"><code>mode_transaction</code></em> [, ...]
SET TRANSACTION SNAPSHOT <em class="replaceable"><code>id_snapshot</code></em>
SET SESSION CHARACTERISTICS AS TRANSACTION <em class="replaceable"><code>mode_transaction</code></em> [, ...]

<span class="phrase">où <em class="replaceable"><code>mode_transaction</code></em> fait
partie de :</span>

    ISOLATION LEVEL { SERIALIZABLE | REPEATABLE READ | READ COMMITTED | READ UNCOMMITTED }
    READ WRITE | READ ONLY
    [ NOT ] DEFERRABLE
  </pre></div>

## Description { id="id-1.9.3.178.7" }

<div class="pgContent"><a id="id-1.9.3.178.7.2" class="indexterm"></a><p>
   La commande <code class="command">SET TRANSACTION</code> initialise les
   caractéristiques de la transaction courante. Elle est sans effet sur les
   transactions suivantes. <code class="command">SET SESSION CHARACTERISTICS</code>
   positionne les caractéristiques par défaut pour toutes les
   transactions à venir d'une session. Ces valeurs peuvent ensuite être surchargées
   par <code class="command">SET TRANSACTION</code> pour une transaction particulière.
  </p><p>
   Les caractéristiques de transaction disponibles sont le niveau
   d'isolation, le mode d'accès de la transaction
   (lecture/écriture ou lecture seule) et le mode différable.
   De plus, un snapshot peut être sélectionné, bien que pour la transaction
   en cours, et non pas pour la session.
  </p><p>
   Le niveau d'isolation détermine les données que la
   transaction peut voir quand d'autres transactions fonctionnent
   concurrentiellement :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">READ COMMITTED</code></span></dt><dd><p>
       Une instruction ne peut voir que les lignes validées avant qu'elle ne
       commence. C'est la valeur par défaut.
      </p></dd><dt><span class="term"><code class="literal">REPEATABLE READ</code></span></dt><dd><p>
       Toute instruction de la transaction en cours ne peut voir
       que les lignes validées avant que la première requête ou
       instruction de modification de données soit exécutée dans cette
       transaction.
      </p></dd><dt><span class="term"><code class="literal">SERIALIZABLE</code></span></dt><dd><p>
       Toutes les requêtes de la transaction en cours peuvent seulement voir
       les lignes validées avant l'exécution de la première requête ou
       instruction de modification de données de cette transaction. Si un
       ensemble de lectures et écritures parmi les transactions sérialisables
       concurrentes créait une situation impossible à obtenir avec une
       exécution en série (une à la fois) de ces transactions, l'une d'entre
       elles sera annulée avec une erreur
       <code class="literal">serialization_failure</code>.
      </p></dd></dl></div><p>

   Le standard SQL définit un niveau supplémentaire, <code class="literal">READ
    UNCOMMITTED</code>.
   Dans <span class="productname">PostgreSQL</span>, <code class="literal">READ
    UNCOMMITTED</code> est traité comme
   <code class="literal">READ COMMITTED</code>.
  </p><p>
   Le niveau d'isolation de la transaction ne peut plus être modifié après
   l'exécution de la première requête ou instruction de modification de données
   (<code class="command">SELECT</code>, <code class="command">INSERT</code>,
   <code class="command">DELETE</code>, <code class="command">UPDATE</code>, <code class="command">MERGE</code>,
   <code class="command">FETCH</code> ou <code class="command">COPY</code>) d'une transaction.
   Voir <a class="xref" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">Chapitre 13</a> pour plus d'informations sur
   l'isolation et le contrôle de concurrence.
  </p><p>
   La méthode d'accès de la transaction détermine si elle est en
   lecture/écriture ou en lecture seule. Lecture/écriture est la valeur par
   défaut. Quand une transaction est en lecture seule, les commandes SQL
   suivantes sont interdites : <code class="literal">INSERT</code>,
   <code class="literal">UPDATE</code>, <code class="literal">DELETE</code>, <code class="command">MERGE</code> et <code class="literal">COPY
   FROM</code> si la table modifiée n'est pas temporaire ;
   toutes les commandes <code class="literal">CREATE</code>,
   <code class="literal">ALTER</code> et <code class="literal">DROP</code> ;
   <code class="literal">COMMENT</code>, <code class="literal">GRANT</code>,
   <code class="literal">REVOKE</code>, <code class="literal">TRUNCATE</code> ;
   <code class="literal">EXPLAIN ANALYZE</code> et <code class="literal">EXECUTE</code> si la
   commande exécutée figure parmi celles listées plus haut. C'est une notion
   de haut niveau de lecture seule qui n'interdit pas toutes les écritures sur
   disque.
  </p><p>
   La propriété <code class="literal">DEFERRABLE</code> d'une transaction n'a pas
   d'effet tant que la transaction est aussi <code class="literal">SERIALIZABLE</code>
   et <code class="literal">READ ONLY</code>. Quand ces trois propriétés sont
   sélectionnées pour une transaction, la transaction pourrait bloquer lors de
   la première acquisition de son image de la base, après quoi il est possible
   de fonctionner sans la surcharge normale d'une transaction
   <code class="literal">SERIALIZABLE</code> et sans risque de contribuer ou d'être
   annulé par un échec de sérialisation. Ce mode convient bien à l'exécution
   de longs rapports ou à la création de sauvegardes.
  </p><p>
   La commande <code class="literal">SET TRANSACTION SNAPSHOT</code> permet à une nouvelle
   transaction de s'exécuter avec le même <em class="firstterm">snapshot</em> que
   celle d'une transaction existante. La transaction pré-existante doit avoir
   exportée son snapshot avec la fonction <code class="literal">pg_export_snapshot</code>
   (voir <a class="xref" href="functions-admin.html#FUNCTIONS-SNAPSHOT-SYNCHRONIZATION" title="9.28.5. Fonctions de synchronisation d'image">Section 9.28.5</a>). Cette fonction
   renvoie un identifiant de snapshot, qui doit être fourni à <code class="literal">SET
    TRANSACTION SNAPSHOT</code> pour indiquer le snapshot à importer.
   L'identifiant doit être écrit sous la forme d'une chaîne litérale dans cette
   commande, par exemple <code class="literal">'00000003-0000001B-1'</code>.
   <code class="literal">SET TRANSACTION SNAPSHOT</code> peut seulement être exécuté au
   début d'une transaction, avant la première requête ou la première instruction
   de modification de données (<code class="command">SELECT</code>,
   <code class="command">INSERT</code>, <code class="command">DELETE</code>,
   <code class="command">UPDATE</code>, <code class="command">MERGE</code>, <code class="command">FETCH</code> ou
   <code class="command">COPY</code>) de la transaction. De plus, la transaction doit déjà
   être configurée au niveau d'isolation <code class="literal">SERIALIZABLE</code> ou
   <code class="literal">REPEATABLE READ</code> (sinon le snapshot sera immédiatement
   annulé car le mode <code class="literal">READ COMMITTED</code> prend un nouveau
   snapshot pour chaque commande). Si la transaction d'import utilise le niveau
   d'isolation <code class="literal">SERIALIZABLE</code>, la transaction qui a exporté le
   snapshot doit aussi utiliser ce niveau d'isolation. De plus, une transaction
   sérialisable en lecture/écriture ne peut pas importer un snapshot à partir
   d'une transaction en lecture seule.
  </p></div>

## Notes { id="id-1.9.3.178.8" }

<div class="pgContent"><p>
   Si <code class="command">SET TRANSACTION</code> est exécuté sans
   <code class="command">START TRANSACTION</code> ou <code class="command">BEGIN</code> préalable,
   il n'a aucun effet et un avertissement est renvoyé.
  </p><p>
   Il est possible de se dispenser de <code class="command">SET TRANSACTION</code> en
   spécifiant le <em class="replaceable"><code>mode_transaction</code></em>
   désiré dans <code class="command">BEGIN</code> ou <code class="command">START TRANSACTION</code>.
   Mais cette option n'est pas disponible pour <code class="command">SET TRANSACTION
    SNAPSHOT</code>.
  </p><p>
   Les modes de transaction par défaut d'une session peuvent aussi être
   configurés ou examinés en initialisant les paramètres de configuration <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TRANSACTION-ISOLATION">default_transaction_isolation</a>, <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TRANSACTION-READ-ONLY">default_transaction_read_only</a> et
   <a class="xref" href="runtime-config-client.html#GUC-DEFAULT-TRANSACTION-DEFERRABLE">default_transaction_deferrable</a>. (En fait, <code class="command">SET SESSION
    CHARACTERISTICS</code> est un équivalent verbeux de la configuration de
   ces variables avec <code class="command">SET</code>.) Les valeurs par défaut
   peuvent ainsi être initialisées dans le fichier de configuration, via
   <code class="command">ALTER DATABASE</code>, etc. <a class="xref" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Chapitre 19</a>
   fournit de plus amples informations.
  </p><p>
   Les modes de la transaction en cours peuvent similairement être configurés
   ou examinés via les paramètres de configuration <a class="xref" href="runtime-config-client.html#GUC-TRANSACTION-ISOLATION">transaction_isolation</a>, <a class="xref" href="runtime-config-client.html#GUC-TRANSACTION-READ-ONLY">transaction_read_only</a> et <a class="xref" href="runtime-config-client.html#GUC-TRANSACTION-DEFERRABLE">transaction_deferrable</a>. Configurer un de ces paramètres
   agit de la même façon que l'option <code class="command">SET TRANSACTION</code>
   correspondante, avec les mêmes restrictions quand cela peut se faire.
   Néanmoins, ces paramètres ne peuvent pas être configurés dans le fichier
   de configuration ou dans tout autre source que du SQL direct.
  </p></div>

## Exemples { id="id-1.9.3.178.9" }

<div class="pgContent"><p>
   Pour commencer une nouvelle transaction avec le même snapshot qu'une
   autre transaction en cours d'exécution, commencez par exporter le
   snapshot de la transaction existante. Cela renvoie un identifiant de
   snapshot, par exemple :

   </p></div>

```sql
BEGIN TRANSACTION ISOLATION LEVEL REPEATABLE READ;
SELECT pg_export_snapshot();
 pg_export_snapshot
--------------------
 00000003-0000001B-1
(1 row)
   
```

<div class="pgContent"><p>

   Ensuite, donnez l'identifiant de snapshot dans une commande
   <code class="command">SET TRANSACTION SNAPSHOT</code> au début de la nouvelle
   transaction :

   </p></div>

```sql
BEGIN TRANSACTION ISOLATION LEVEL REPEATABLE READ;
SET TRANSACTION SNAPSHOT '00000003-0000001B-1';
   
```

## Compatibilité { id="R1-SQL-SET-TRANSACTION-3" }

<div class="pgContent"><p>
   Ces commandes sont définies dans le standard <acronym class="acronym">SQL</acronym>,
   sauf en ce qui concerne le mode de transaction
   <code class="literal">DEFERRABLE</code> et la forme <code class="command">SET TRANSACTION
    SNAPSHOT</code>, qui sont des extensions de
   <span class="productname">PostgreSQL</span>.
  </p><p>
   <code class="literal">SERIALIZABLE</code> est le niveau d'isolation par défaut
   dans le standard. Dans <span class="productname">PostgreSQL</span>, le niveau
   par défaut est d'habitude <code class="literal">READ COMMITTED</code> mais il
   est possible de le modifier comme indiqué ci-dessus.
  </p><p>
   Dans le standard SQL, il existe une autre caractéristique de transaction
   pouvant être configurée avec ces commandes : la taille de l'aire de
   diagnostic. Ce concept est spécifique au SQL embarqué et, du coup,
   n'est pas implémenté dans <span class="productname">PostgreSQL</span>.
  </p><p>
   Le standard SQL requiert des virgules entre des <em class="replaceable"><code>transaction_modes</code></em> successifs mais, pour
   des raisons historiques, <span class="productname">PostgreSQL</span> autorise
   de ne pas mettre de virgules.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-set-session-authorization.html" title="SET SESSION AUTHORIZATION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> SET SESSION AUTHORIZATION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-set-transaction.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-show.html" title="SHOW">SHOW <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-set-transaction.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/set_transaction.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
