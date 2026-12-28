---
title: "NOTIFY"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">NOTIFY</span><div class="supported-versions">Supported Versions: <a href="../18/sql-notify.html">18</a> / <strong>17</strong> / <a href="../16/sql-notify.html">16</a> / <a href="../15/sql-notify.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-move.html" title="MOVE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> MOVE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-notify.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-prepare.html" title="PREPARE">PREPARE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-NOTIFY"></a><div class="titlepage"></div><a id="id-1.9.3.158.1" class="indexterm"></a></div>

## <span class="refentrytitle">NOTIFY</span>

<div class="pgContent"><p>NOTIFY — engendrer une notification</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">NOTIFY <em class="replaceable"><code>canal</code></em> [ , <em class="replaceable"><code>charge</code></em> ]
  </pre></div>

## Description { id="id-1.9.3.158.5" }

<div class="pgContent"><p>
   La commande <code class="command">NOTIFY</code> envoie une notification avec une
   chaîne de <span class="quote">« <span class="quote">charge</span> »</span> supplémentaire
   à chaque application cliente qui a exécuté précédemment la commande
   <code class="command">LISTEN <em class="replaceable"><code>canal</code></em></code>
   dans la base de données courante pour le nom du canal indiqué.
   Les notifications sont visibles par tous les utilisateurs.
  </p><p>
   <code class="command">NOTIFY</code> fournit un mécanisme simple
   de communication interprocessus pour tout ensemble de processus accédant à
   la même base de données <span class="productname">PostgreSQL</span>.
   Une chaîne de charge peut être envoyée avec la notification, et des
   mécanismes de plus haut niveau permettant de passer des données structurées
   peuvent être construits en utilisant les tables de la base de données.
  </p><p>
   L'information passée au client pour une notification inclut le nom de la
   notification et le <acronym class="acronym">PID</acronym> du processus serveur de la session
   le notifiant.
  </p><p>
   C'est au concepteur de la base de données de définir les noms
   de notification utilisés dans une base de données précise et la
   signification de chacun.
   Habituellement, le nom du canal correspond au nom d'une table
   dans la base de données. L'événement notify signifie
   essentiellement <span class="quote">« <span class="quote">J'ai modifié cette table, jetez-y un œil pour
    vérifier ce qu'il y a de nouveau</span> »</span>. Mais cette association n'est
   pas contrôlée par les commandes <code class="command">NOTIFY</code> et
   <code class="command">LISTEN</code>. Un concepteur de bases de données
   peut, par exemple, utiliser plusieurs noms de canal différents pour signaler
   différentes sortes de modifications au sein d'une même table. Sinon, la
   chaîne de charge peut être utilisée pour différencier plusieurs cas.
  </p><p>
   Lorsque <code class="command">NOTIFY</code> est utilisé pour signaler des
   modifications sur une table particulière, une technique de programmation
   utile est de placer le <code class="command">NOTIFY</code> dans un trigger sur instruction
   déclenchée par les mises à jour de la table. De cette façon, la notification
   est automatique lors d'une modification de la table et le programmeur
   de l'application ne peut accidentellement oublier de le faire.
  </p><p>
   <code class="command">NOTIFY</code> interagit fortement avec les transactions SQL.
   Primo, si un <code class="command">NOTIFY</code> est exécuté
   à l'intérieur d'une transaction, les événements notify ne sont pas délivrés
   avant que la transaction ne soit validée, et à cette condition uniquement.
   En effet, si la transaction est annulée, les commandes qu'elle
   contient n'ont aucun effet, y compris <code class="command">NOTIFY</code>.
   Cela peut toutefois s'avérer déconcertant pour quiconque s'attend à une
   délivrance immédiate des notifications.
  </p><p>
   Secondo, si une session à l'écoute reçoit un signal de notification alors
   qu'une transaction y est active, la notification n'est pas délivrée au client
   connecté avant la fin de cette transaction (par validation ou annulation).
   Là encore, si une notification est délivrée à l'intérieur d'une transaction
   finalement annulée, on pourrait espérer annuler cette notification par
   quelque moyen  -- 
   mais le serveur ne peut pas <span class="quote">« <span class="quote">reprendre</span> »</span> une notification déjà
   envoyée au client. C'est pourquoi les notifications ne sont
   délivrés qu'entre les transactions. Il est, de ce fait, important que les
   applications qui utilisent <code class="command">NOTIFY</code> pour l'envoi de signaux
   en temps réel conservent des transactions courtes.
  </p><p>
   Si le même nom de canal est signalé plusieurs fois à partir de la même
   transaction avec des chaînes de charge identiques, seule une instance de
   la notification est délivrée aux processus en écoute. Par contre, les
   notifications avec des chaînes de charges distinctes seront toujours
   délivrées par des notifications distinctes. De façon similaire, les
   notifications provenant de différentes transactions ne seront jamais
   regroupées en une seule notification. Sauf pour supprimer des instances
   ultérieures de notifications dupliquées, la commande
   <code class="command">NOTIFY</code> garantie que les notifications de la même
   transaction seront délivrées dans l'ordre où elles ont été envoyées. Il
   est aussi garantie que les messages de transactions différentes seront
   délivrées dans l'ordre dans lequel les transactions ont été validées.
  </p><p>
   Il est courant qu'un client qui exécute <code class="command">NOTIFY</code>
   écoute lui-même des notifications de même canal. Dans ce cas, il récupère une
   notification, comme toutes les autres sessions en écoute.
   Suivant la logique de l'application, cela peut engendre un travail
   inutile, par exemple lire une table de la base de données pour trouver les
   mises à jour que cette session a elle-même écrites. Il est possible d'éviter
   ce travail supplémentaire en vérifiant si le <acronym class="acronym">PID</acronym> du processus
   serveur de la session notifiante (fourni dans le message d'événement de la
   notification) est le même que le <acronym class="acronym">PID</acronym> de la session
   courante (disponible à partir de <span class="application">libpq</span>).
   S'ils sont identiques, la notification est le retour du travail actuel et
   peut être ignorée.
  </p></div>

## Paramètres { id="id-1.9.3.158.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>canal</code></em></span></dt><dd><p>
      Nom du canal à signaler (identifiant quelconque).
     </p></dd><dt><span class="term"><em class="replaceable"><code>charge</code></em></span></dt><dd><p>
      La chaîne de <span class="quote">« <span class="quote">charge</span> »</span> à communiquer avec la notification.
      Elle doit être spécifiée comme une chaîne litérale. Dans la configuration
      par défaut, elle doit avoir une taille inférieure à 8000 octets. (Si
      des données binaires ou de tailles plus importantes doivent être
      communiquées, il est mieux de les placer dans une table de la base et
      d'envoyer la clé correspondant à l'enregistrement.)
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.158.7" }

<div class="pgContent"><p>
   Il existe une queue qui récupère les notifications qui ont été envoyées
   mais pas encore traitées par les sessions en écoute. Si la queue est
   remplie, les transactions appelant <code class="command">NOTIFY</code> échoueront à
   la validation. La queue est assez large (8 Go dans une installation
   standard) et devrait être suffisamment bien taillée dans la majorité des
   cas. Néanmoins, aucun nettoyage ne peut se faire si une session exécute
   <code class="command">LISTEN</code> puis entre en transaction pendant une longue
   période. Une fois qu'une queue est à moitié pleine, des messages
   d'avertissements seront envoyés dans les traces indiquant la session qui
   empêche le nettoyage. Dans ce cas, il faut s'assurer que la session termine
   sa transaction en cours pour que le nettoyage puisse se faire.
  </p><p>
   La fonction <code class="function">pg_notification_queue_usage</code> renvoie la
   fraction de queue actuellement occupée par des notifications en attente.
   Voir <a class="xref" href="functions-info.html" title="9.27. Fonctions et opérateurs d'information sur le système">Section 9.27</a> pour plus d'informations.
  </p><p>
   Une transaction qui a exécuté <code class="command">NOTIFY</code> ne peut pas être
   préparée pour une validation en deux phases.
  </p></div>

### pg\_notify { id="id-1.9.3.158.7.5" }

<div class="pgContent"><a id="id-1.9.3.158.7.5.2" class="indexterm"></a><p>
    Pour envoyer une notification, vous pouvez aussi utiliser la fonction
    <code class="literal"><code class="function">pg_notify</code>(<code class="type">text</code>,
     <code class="type">text</code>)</code>. La fonction prend en premier argument le
    nom du canal et en second la charge. La fonction est bien plus simple à
    utiliser que la commande <code class="command">NOTIFY</code> si vous avez besoin de
    travailler avec des noms de canaux et des charges non constants.
   </p></div>

## Exemples { id="id-1.9.3.158.8" }

<div class="pgContent"><p>
   Configurer et exécuter une séquence listen/notify à partir de
   <span class="application">psql</span> :

   </p></div>

```sql
LISTEN virtual;
NOTIFY virtual;
Asynchronous notification "virtual" received from server process with PID 8448.
NOTIFY virtual, 'This is the payload';
Asynchronous notification "virtual" with payload "This is the payload" received from server process with PID 8448.

LISTEN foo;
SELECT pg_notify('fo' || 'o', 'pay' || 'load');
Asynchronous notification "foo" with payload "payload" received from server process with PID 14728.

   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.158.9" }

<div class="pgContent"><p>
   Il n'y a pas d'instruction <code class="command">NOTIFY</code> dans le standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.158.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-listen.html" title="LISTEN"><span class="refentrytitle">LISTEN</span></a>, <a class="xref" href="sql-unlisten.html" title="UNLISTEN"><span class="refentrytitle">UNLISTEN</span></a>, <a class="xref" href="runtime-config-resource.html#GUC-MAX-NOTIFY-QUEUE-PAGES">max_notify_queue_pages</a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-move.html" title="MOVE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> MOVE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-notify.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-prepare.html" title="PREPARE">PREPARE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-notify.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/notify.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
