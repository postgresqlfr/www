---
title: "29.11. Sécurité"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Sécurité</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/logical-replication-security.html">17</a> / <a href="../16/logical-replication-security.html">16</a> / <a href="../15/logical-replication-security.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="logical-replication-monitoring.html" title="29.10. Supervision"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 29.10. Supervision</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/logical-replication-security.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logical-replication-config.html" title="29.12. Paramètres de configuration">29.12. Paramètres de configuration <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 29\.11\. Sécurité { id="LOGICAL-REPLICATION-SECURITY" }

<div class="pgContent"><p>
   Le rôle utilisée pour la réplication doit avoir l'attribut
   <code class="literal">REPLICATION</code> (ou être un superutilisateur). Si le rôle ne
   dispose pas des attributs <code class="literal">SUPERUSER</code> et
   <code class="literal">BYPASSRLS</code>, les politiques de sécurité niveau ligne du
   publieur peuvent s'exécuter. Si le rôle n'a pas confiance en tous les
   propriétaires de tables, incluez
   <code class="literal">options=-crow_security=off</code> dans la chaîne de
   connexion ;: si un propriétaire de table ajoute ensuite une politique de
   sécurité de ligne, cette configuration imposera un arrêt de la réplication
   plutôt qu'une exécution de la politique. L'accès de ce rôle à l'instance doit
   avoir été déclaré dans <code class="filename">pg_hba.conf</code> et ce rôle doit avoir
   l'attribut <code class="literal">LOGIN</code>.
  </p><p>
   Le nom du plugin en sortie utilisé par la connexion de réplication doit être
   inclus dans le paramètre <a class="xref" href="runtime-config-replication.html#GUC-OUTPUT-PLUGIN-LIBRARIES">output_plugin_libraries</a> du
   serveur. (Pour les abonnés, le nom du plugin qui est utilisé est
   <code class="literal">pgoutput</code>.) Les super-utilisateurs peuvent modifier la
   liste de confiance par-connexion, en incluant
   <code class="literal">options=-coutput_plugin_libraries=...</code> dans la chaîne de
   connexion.
  </p><p>
   Pour être capable de copier les données originales de la table, le rôle
   utilisé pour la connexion de réplication doit avoir le droit
   <code class="literal">SELECT</code> sur une table publiée (ou être un
   superutilisateur).
  </p><p>
   Pour créer une publication, l'utilisateur doit avoir le droit
   <code class="literal">CREATE</code> pour la base de données.
  </p><p>
   Pour ajouter des tables à une publication, l'utilisateur doit être
   propriétaire de ces tables. Pour ajouter toutes les tables d'un schéma dans
   une publication, l'utilisateur doit avoir l'attribut
   <code class="literal">SUPERUSER</code>. Pour créer une publication qui publie toutes
   les tables ou toutes les tables d'un schéma automatiquement, l'utilisateur
   doit avoir l'attribut <code class="literal">SUPERUSER</code>.
  </p><p>
   Actuellement, il n'y a aucun droit sur les abonnements. Tout abonnement (qui
   est capable de se connecter) peut accéder à n'importe quelle publication. Ainsi,
   si vous avez l'intention de cacher certaines informations à certains abonnés, en utilisant
   le filtrage de ligne ou les listes de colonnes, ou en n'ajoutant pas la totalité de la table
   à la publication, soyez averti que les autres publications dans la même base de données
   pourront exposer les mêmes informations. Les droits de publication pourront être
   ajoutés à <span class="productname">PostgreSQL</span> dans le futur pour permettre un
   contrôle d'accès plus fin.
  </p><p>
   Pour créer un abonnement, l'utilisateur doit avoir les droits du
   rôle <code class="literal">pg_create_subscription</code> ainsi que le droit
   <code class="literal">CREATE</code> sur la base de données.
  </p><p>
   Le processus d'application de l'abonnement va, au niveau de la session, s'exécuter
   avec les droits du propriétaire de l'abonnement. Cependant, quand une opération
   d'insertion, de mise à jour, de suppression ou de troncation est effectuée sur
   un table donnée, le rôle sera interverti avec celui du propriétaire de la table
   et l'opération effectuée avec les droits du propriétaire de la table.
   Cela signifie que le propriétaire de l'abonnement doit pouvoir faire un
   <code class="literal">SET ROLE</code> sur chacun des rôles propriétaires des tables répliquées.
  </p><p>
   Si l'abonnement a été configuré avec <code class="literal">run_as_owner = true</code>,
   alors aucun changement d'utilisateur ne sera possible. À la place,
   les opérations seront effectuées avec les droits du propriétaire de l'abonnement.
   Dans ce cas, le propriétaire de l'abonnement nécessite seulement des droits
   pour <code class="literal">SELECT</code>, <code class="literal">INSERT</code>,
   <code class="literal">UPDATE</code> et <code class="literal">DELETE</code> sur les tables cibles,
   et n'a pas besoin de droits pour faire un <code class="literal">SET ROLE</code> sur
   les propriétaires des tables. Cependant, cela implique aussi que n'importe
   quel utilisateur propriétaire de table sur laquelle la réplication s'applique,
   pourra exécuter du code arbitrairement avec les droits du propriétaire de
   l'abonnement. Par exemple, ils pourront effectuer cela simplement en
   attachant un trigger à une des tables dont ils sont propriétaires.
   Parce qu'il est fortement indésirable de permettre à un rôle d'assumer librement
   les droits d'un autre, cette option devrait être évitée sauf si la sécurité
   de la base de données n'est pas un problème.
  </p><p>
   Sur le publieur, les droits sont vérifiés uniquement au démarrage de la
   connexion de réplication et ne sont pas vérifiés de nouveau à chaque fois
   qu'un enregistrement de changement est lu.
  </p><p>
   Sur l'abonné, les droits du propriétaire de la souscription sont vérifiés à
   chaque application d'une transaction. Si un processus worker est en cours de
   traitement pour appliquer une transaction au moment où le propriétaire de la
   souscription est changé dans une transaction concurrente, l'application de la
   transaction en cours continuera sous les droits de l'ancien propriétaire.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="logical-replication-monitoring.html" title="29.10. Supervision"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 29.10. Supervision</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/logical-replication-security.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logical-replication-config.html" title="29.12. Paramètres de configuration">29.12. Paramètres de configuration <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/logical-replication-security.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/logical-replication.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
