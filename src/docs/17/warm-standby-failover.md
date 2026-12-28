---
title: "26.3. Bascule (Failover)"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="high-availability.html">Haute disponibilité, répartition de charge et réplication</a></span> » <span class="breadcrumb-node">Bascule (<span class="foreignphrase"><em class="foreignphrase">Failover</em></span>)</span><div class="supported-versions">Supported Versions: <a href="../18/warm-standby-failover.html">18</a> / <strong>17</strong> / <a href="../16/warm-standby-failover.html">16</a> / <a href="../15/warm-standby-failover.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="warm-standby.html" title="26.2. Serveurs secondaires par transfert de journaux"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 26.2. Serveurs secondaires par transfert de journaux</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="high-availability.html" title="Chapitre 26. Haute disponibilité, répartition de charge et réplication"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/warm-standby-failover.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="hot-standby.html" title="26.4. Hot Standby">26.4. Hot Standby <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 26\.3\. Bascule (<span class="foreignphrase"><em class="foreignphrase">Failover</em></span>) { id="WARM-STANDBY-FAILOVER" }

<div class="pgContent"><p>
   Si le serveur primaire plante alors le serveur secondaire devrait commencer
   les procédures de failover.
  </p><p>
   Si le serveur secondaire plante alors il n'est pas nécessaire d'effectuer un failover. Si le
   serveur secondaire peut être redémarré, même plus tard, alors le processus de récupération
   peut aussi être redémarré au même moment, en bénéficiant du fait que la récupération sait reprendre
   où elle en était. Si le serveur secondaire ne peut pas être redémarré, alors
   une nouvelle instance secondaire complète devrait être créée.
  </p><p>
   Si le serveur primaire plante, que le serveur secondaire devient le
   nouveau primaire, et que l'ancien primaire redémarre, vous devez avoir
   un mécanisme pour informer l'ancien primaire qu'il n'est plus primaire. C'est aussi
   quelquefois appelé <acronym class="acronym">STONITH</acronym> (Shoot The Other Node In The Head, ou
   Tire Dans La Tête De L'Autre Nœud), qui est nécessaire pour éviter les situations où
   les deux systèmes pensent qu'ils sont le primaire, ce qui amènerait de la confusion, et
   finalement de la perte de données.
  </p><p>
   Beaucoup de systèmes de failover n'utilisent que deux systèmes, le primaire et le secondaire,
   connectés par un mécanisme de type ligne de vie (heartbeat) pour vérifier continuellement la
   connexion entre les deux et la viabilité du primaire. Il est aussi
   possible d'utiliser un troisième système (appelé un serveur témoin) pour éviter
   certains cas de bascule inappropriés, mais la complexité supplémentaire
   peut ne pas être justifiée à moins d'être mis en place avec suffisamment
   de précautions et des tests rigoureux.
  </p><p>
   <span class="productname">PostgreSQL</span> ne fournit pas le logiciel
   système nécessaire pour identifier un incident sur le primaire et notifier
   le serveur de bases de données secondaire. De nombreux outils de ce genre existent et sont bien
   intégrés avec les fonctionnalités du système d'exploitation nécessaires à la bascule,
   telles que la migration d'adresse IP.
  </p><p>
   Une fois que la bascule vers le secondaire se produit, il n'y a plus qu'un
   seul serveur en fonctionnement. C'est ce qu'on appelle un état dégradé.
   L'ancien secondaire est maintenant le primaire, mais l'ancien primaire est arrêté
   et pourrait rester arrêté. Pour revenir à un fonctionnement normal, un serveur
   secondaire doit être recréé,
   soit sur l'ancien système primaire quand il redevient disponible, ou sur un troisième,
   peut-être nouveau, système. L'utilitaire <a class="xref" href="app-pgrewind.html" title="pg_rewind"><span class="refentrytitle"><span class="application">pg_rewind</span></span></a> peut être utilisé
   pour accélérer ce processus sur de gros clusters. Une fois que ceci est
   effectué, le primaire et le secondaire peuvent
   être considérés comme ayant changé de rôle. Certaines personnes choisissent d'utiliser un troisième
   serveur pour fournir une sauvegarde du nouveau primaire jusqu'à ce que le nouveau serveur
   secondaire soit recréé,
   bien que ceci complique visiblement la configuration du système et les procédures d'exploitation.
  </p><p>
   Par conséquent, basculer du primaire vers le serveur secondaire peut être rapide mais requiert
   du temps pour re-préparer le cluster de failover. Une bascule régulière du
   primaire vers le secondaire est utile, car cela permet une période d'interruption de production sur
   chaque système pour maintenance. Cela vous permet aussi pour vous assurer que
   votre mécanisme de bascule fonctionnera réellement quand vous en aurez besoin.
   Il est conseillé que les procédures d'administration soient écrites.
  </p><p>
   Si vous avez opté pour la synchronisation du slot de réplication logique
   (voir
   <a class="xref" href="logicaldecoding-explanation.html#LOGICALDECODING-REPLICATION-SLOTS-SYNCHRONIZATION" title="47.2.3. Synchronisation du slot de réplication">Section 47.2.3</a>),
   alors avant de basculer vers le serveur secondaire, il est recommandé
   de vérifier si les slots de réplication synchronisés sur le serveur
   secondaire sont prêts pour basculer. Ceci peut se faire en suivant les
   étapes décrites dans
   <a class="xref" href="logical-replication-failover.html" title="29.3. Failover en réplication logique">Section 29.3</a>.
  </p><p>
   Pour déclencher une bascule failover sur un serveur secondaire en log-shipping,
   exécutez <code class="command">pg_ctl promote</code> ou appelez <code class="function">pg_promote()</code>.
   Si vous configurez des serveurs utilisés uniquement pour décharger le primaire
   des requêtes en lecture seule, et donc pas pour de la haute disponibilité,
   vous n'avez pas besoin de promouvoir un secondaire.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="warm-standby.html" title="26.2. Serveurs secondaires par transfert de journaux"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 26.2. Serveurs secondaires par transfert de journaux</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="high-availability.html" title="Chapitre 26. Haute disponibilité, répartition de charge et réplication"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/warm-standby-failover.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="hot-standby.html" title="26.4. Hot Standby">26.4. Hot Standby <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/warm-standby-failover.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/high-availability.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
