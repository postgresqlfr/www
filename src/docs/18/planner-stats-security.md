---
title: "69.3. Statistiques de l'optimiseur et sécurité"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="planner-stats-details.html">Comment le planificateur utilise les statistiques</a></span> » <span class="breadcrumb-node">Statistiques de l'optimiseur et sécurité</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/planner-stats-security.html">17</a> / <a href="../16/planner-stats-security.html">16</a> / <a href="../15/planner-stats-security.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="multivariate-statistics-examples.html" title="69.2. Exemples de statistiques multivariées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 69.2. Exemples de statistiques multivariées</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="planner-stats-details.html" title="Chapitre 69. Comment le planificateur utilise les statistiques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/planner-stats-security.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="backup-manifest-format.html" title="Chapitre 70. Format de manifeste de sauvegarde">Chapitre 70. Format de manifeste de sauvegarde <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 69\.3\. Statistiques de l'optimiseur et sécurité { id="PLANNER-STATS-SECURITY" }

<div class="pgContent"><p>
   L'accès à la table <code class="structname">pg_statistic</code> est restreint aux
   superutilisateurs pour que les autres utilisateurs ne puissent apprendre le
   contenu des tables des autres utilisateurs. Certaines fonctions
   d'estimation de la sélectivité utiliseront un opérateur fourni par
   l'utilisateur (soit l'opérateur apparaissant dans la requête, soit un
   opérateur lié) pour analyser les statistiques enregistrées. Par exemple,
   pour déterminer si la valeur la plus commune est applicable, l'estimateur
   de sélectivité devra exécuter l'opérateur <code class="literal">=</code> approprié
   pour comparer la constante de la requête avec la valeur enregistrée. De ce
   fait, la donnée dans <code class="structname">pg_statistic</code> est
   potentielement fournie aux opérateurs définis par l'utilisateur. Un
   opérateur créé de façon approprié peut intentionnellement donner les
   opérandes fournis (par exemple en les enregistrant ou en les écrivant dans
   une table différente) ou en les exposant par erreur en affichant leur
   valeurs dans des messages d'erreur, auxquels cas il pourrait exposer les
   données provenant de <code class="structname">pg_statistic</code> à un utilisateur
   qui ne devrait pas être capable de les voir.
  </p><p>
   Pour empêcher cela, ce qui suit s'applique à toute fonction interne
   d'estimation de la sélectivité. Lors de la planification d'une requête,
   pour pouvoir utiliser les statistiques enregistrées, soit l'utilisateur
   actuel doit avoir le droit <code class="literal">SELECT</code> sur la table ou les
   colonnes impliquées, columns, soit l'opérateur utilisé doit être
   <code class="literal">LEAKPROOF</code> (plus exactement, la fonction utilisée par cet
   opérateur). Dans le cas contraire, l'estimateur de la sélectivité se
   comportera comme si aucune statistique n'était disponible, et le
   planificateur procédera avec les informations par défaut.
   La méta-commande
   <code class="command"><a class="link" href="app-psql.html#APP-PSQL-META-COMMAND-DO-LC">\do+</a></code>
   de <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle"><span class="application">psql</span></span></a> est utile pour déterminer les opérateurs
   marqués comme <span class="foreignphrase"><em class="foreignphrase">leakproof</em></span>.
  </p><p>
   Si un utilisateur n'a pas le droit requis pour la table ou les colonnes,
   alors dans de nombreux cas, la requête renverra une erreur pour refus de
   droit, auquel cas ce mécanisme est invisible en pratique. Mais si
   l'utilisateur est en train de lire une vue avec une barrière de sécurité,
   alors le planificateur pourrait souhaiter de vérifier les statistiques de
   la table sous-jacente qui n'est normalement pas accessible par
   l'utilisateur. Dans ce cas, l'opérateur devra être sans fuite. Dans le cas
   contraire, les statistiques ne seront pas utilisées. Il n'y a pas de retour
   direct sur cela, en dehors du fait que le plan pourrait être non optimal.
   Si un utilisateur suspecte que cela lui arrive, il pourrait exécuter la
   requête avec un utilisateur disposant de plus de droits pour voir si cela
   cause la génération d'un autre plan.
  </p><p>
   Cette restriction s'applique seulement aux cas où le planificateur aurait
   besoin d'exécuter un opérateur défini par un utilisateur sur une ou
   plusieurs valeurs de <code class="structname">pg_statistic</code>. De ce fait, le
   planificateur a l'autorisation d'utiliser des informations statistiques
   génériques, telles que la fraction de valeurs nulles ou le nombre de
   valeurs distinctes dans une colonne, quelque soit les droits d'accès.
  </p><p>
   Les fonctions d'estimation de la sélectivité contenues dans des extensions
   de tierces parties qui opèrent potentiellement sur des statistiques avec
   des opérateurs définis par les utilisateurs devraient suivre les mêmes
   règles de sécurité. Consultez le code source de PostgreSQL pour des
   exemples.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="multivariate-statistics-examples.html" title="69.2. Exemples de statistiques multivariées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 69.2. Exemples de statistiques multivariées</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="planner-stats-details.html" title="Chapitre 69. Comment le planificateur utilise les statistiques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/planner-stats-security.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="backup-manifest-format.html" title="Chapitre 70. Format de manifeste de sauvegarde">Chapitre 70. Format de manifeste de sauvegarde <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/planner-stats-security.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/planstats.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
