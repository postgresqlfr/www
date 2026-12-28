---
title: "LISTEN"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">LISTEN</span><div class="supported-versions">Supported Versions: <a href="../18/sql-listen.html">18</a> / <strong>17</strong> / <a href="../16/sql-listen.html">16</a> / <a href="../15/sql-listen.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-insert.html" title="INSERT"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> INSERT</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-listen.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-load.html" title="LOAD">LOAD <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-LISTEN"></a><div class="titlepage"></div><a id="id-1.9.3.153.1" class="indexterm"></a></div>

## <span class="refentrytitle">LISTEN</span>

<div class="pgContent"><p>LISTEN — Attendre une notification</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">LISTEN <em class="replaceable"><code>canal</code></em>
  </pre></div>

## Description { id="id-1.9.3.153.5" }

<div class="pgContent"><p>
   <code class="command">LISTEN</code> enregistre la session courante comme listener du
   canal de notification <em class="replaceable"><code>canal</code></em>.
   Si la session courante est déjà enregistrée comme listener de ce canal de
   notification, il ne se passe rien de plus.
  </p><p>
   À chaque appel de la commande <code class="command">NOTIFY <em class="replaceable"><code>canal</code></em></code>, que ce soit par cette
   session ou par une autre connectée à la même base de données, toutes les
   sessions attendant sur ce canal en sont avisées et chacune en avise en
   retour son client. Voir <code class="command">NOTIFY</code> pour plus d'informations.
  </p><p>
   La commande <code class="command">UNLISTEN</code> permet d'annuler l'enregistrement
   d'une session comme listener d'un canal de notification. Les
   enregistrements d'écoute d'une session sont automatiquement effacés lorsque
   la session se termine.
  </p><p>
   La méthode utilisé par un client pour détecter les événements de
   notification dépend de l'interface de programmation
   <span class="productname">PostgreSQL</span> qu'il utilise. Avec la bibliothèque
   <span class="application">libpq</span>, l'application exécute
   <code class="command">LISTEN</code> comme une commande SQL ordinaire, puis appelle
   périodiquement la fonction <code class="function">PQnotifies</code> pour savoir si
   un événement de notification est reçu. Les autres interfaces, telle
   <span class="application">libpgtcl</span>, fournissent des méthodes de plus haut
   niveau pour gérer les événements de notification ; en fait, avec
   <span class="application">libpgtcl</span>, le développeur de l'application n'a
   même pas à lancer <code class="command">LISTEN</code> ou <code class="command">UNLISTEN</code>
   directement. Tous les détails se trouvent dans la documentation de
   l'interface utilisée.
  </p></div>

## Paramètres { id="id-1.9.3.153.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>canal</code></em></span></dt><dd><p>
      Le nom d'un canal de notification (tout identifiant).
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.153.7" }

<div class="pgContent"><p>
   <code class="command">LISTEN</code> prend effet à la validation de la transaction. Si
   <code class="command">LISTEN</code> ou <code class="command">UNLISTEN</code> est exécuté dans
   une transaction qui sera ensuite annulée, l'ensemble des canaux de
   notification écoutés sera inchangé.
  </p><p>
   Une transaction qui a exécuté <code class="command">LISTEN</code> ne peut pas être
   préparée pour la validation en deux phases.
  </p><p>
   Il existe une fenêtre de vulnérabilité lors de la mise en place d'une
   session d'écoute : si des transactions validant en concurrence
   envoient des notifications, quels sont celles que la nouvelle session
   en écoute va recevoir ?
   La réponse est que la session recevra tous les événements validés après un
   instant lors de l'étape de validation de la transaction. Mais c'est
   légèrement plus tard que n'importe quel état de base de données qu'aurait pu
   observer une transaction avec des requêtes. Cela conduit à la règle suivante
   pour l'utilisation de <code class="command">LISTEN</code> : exécutez d'abord
   (et validez !) cette commande, puis dans une nouvelle transaction, inspectez
   l'état de la base de données selon les besoins de la logique de
   l'application. Ensuite, utilisez les notifications pour connaître les
   modifications ultérieures de l'état de la base de données. Les premières
   notifications reçues peuvent faire référence à des mises à jour déjà
   constatées lors de l'inspection initiale de la base de données, mais cela est
   généralement sans conséquence.
  </p><p>
   <a class="xref" href="sql-notify.html" title="NOTIFY"><span class="refentrytitle">NOTIFY</span></a> contient une discussion plus étendue sur
   l'utilisation de <code class="command">LISTEN</code> et <code class="command">NOTIFY</code>.
  </p></div>

## Exemples { id="id-1.9.3.153.8" }

<div class="pgContent"><p>
   Configurer et exécuter une séquence listen/notify à partir de
   <span class="application">psql</span> :

   </p></div>

```sql
LISTEN virtual;
NOTIFY virtual;
Notification asynchrone "virtual" reçue en provenance du processus serveur de PID 8448.
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.153.9" }

<div class="pgContent"><p>
   Il n'existe pas d'instruction <code class="command">LISTEN</code> dans le standard
   SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.153.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-notify.html" title="NOTIFY"><span class="refentrytitle">NOTIFY</span></a>, <a class="xref" href="sql-unlisten.html" title="UNLISTEN"><span class="refentrytitle">UNLISTEN</span></a>, <a class="xref" href="runtime-config-resource.html#GUC-MAX-NOTIFY-QUEUE-PAGES">max_notify_queue_pages</a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-insert.html" title="INSERT"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> INSERT</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-listen.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-load.html" title="LOAD">LOAD <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-listen.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/listen.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
