---
title: "PREPARE TRANSACTION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">PREPARE TRANSACTION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-prepare-transaction.html">18</a> / <a href="../17/sql-prepare-transaction.html">17</a> / <a href="../16/sql-prepare-transaction.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-prepare.html" title="PREPARE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> PREPARE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-prepare-transaction.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-reassign-owned.html" title="REASSIGN OWNED">REASSIGN OWNED <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-PREPARE-TRANSACTION"></a><div class="titlepage"></div><a id="id-1.9.3.160.1" class="indexterm"></a></div>

## <span class="refentrytitle">PREPARE TRANSACTION</span>

<div class="pgContent"><p>PREPARE TRANSACTION — prépare la transaction en cours pour une validation en deux phases</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">PREPARE TRANSACTION <em class="replaceable"><code>id_transaction</code></em>
  </pre></div>

## Description { id="id-1.9.3.160.5" }

<div class="pgContent"><p>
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
  </p></div>

## Paramètres { id="id-1.9.3.160.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>id_transaction</code></em></span></dt><dd><p>
      Un identifiant arbitraire de la transaction pour les
      commandes <code class="command">COMMIT PREPARED</code> et <code class="command">ROLLBACK PREPARED</code>.
      L'identifiant, obligatoirement de type chaîne littérale, doit être
      d'une longueur inférieure à 200 octets. Il ne peut être identique à un autre
      identifiant de transaction préparée.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.160.7" }

<div class="pgContent"><p>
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
   </p></div></div>

## Exemples { id="SQL-PREPARE-TRANSACTION-EXAMPLES" }

<div class="pgContent"><p>
   Préparer la transaction en cours pour une validation en deux phases en
   utilisant <code class="literal">foobar</code> comme identifiant de transaction :

   </p></div>

```sql
PREPARE TRANSACTION 'foobar';
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.160.9" }

<div class="pgContent"><p>
   <code class="command">PREPARE TRANSACTION</code> est une extension
   <span class="productname">PostgreSQL</span>.  Elle est conçue pour être utilisée
   par des systèmes extérieurs de gestion des transactions. Certains de
   ceux-là sont couverts par des standards (tels que X/Open XA),
   mais la partie SQL de ces systèmes n'est pas standardisée.
  </p></div>

## Voir aussi { id="id-1.9.3.160.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-commit-prepared.html" title="COMMIT PREPARED"><span class="refentrytitle">COMMIT PREPARED</span></a>, <a class="xref" href="sql-rollback-prepared.html" title="ROLLBACK PREPARED"><span class="refentrytitle">ROLLBACK PREPARED</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-prepare.html" title="PREPARE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> PREPARE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-prepare-transaction.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-reassign-owned.html" title="REASSIGN OWNED">REASSIGN OWNED <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/sql-prepare-transaction.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/prepare_transaction.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
