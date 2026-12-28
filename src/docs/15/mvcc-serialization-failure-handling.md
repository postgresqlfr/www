---
title: "13.5. Gestion des échecs de sérialisation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="mvcc.html">Contrôle d'accès simultané</a></span> » <span class="breadcrumb-node">Gestion des échecs de sérialisation</span><div class="supported-versions">Supported Versions: <a href="../18/mvcc-serialization-failure-handling.html">18</a> / <a href="../17/mvcc-serialization-failure-handling.html">17</a> / <a href="../16/mvcc-serialization-failure-handling.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="applevel-consistency.html" title="13.4. Vérification de cohérence des données au niveau de l&#x27;application"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 13.4. Vérification de cohérence des données au niveau de l&#x27;application</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="mvcc.html" title="Chapitre 13. Contrôle d&#x27;accès simultané"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/mvcc-serialization-failure-handling.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="mvcc-caveats.html" title="13.6. Avertissements">13.6. Avertissements <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 13\.5\. Gestion des échecs de sérialisation { id="MVCC-SERIALIZATION-FAILURE-HANDLING" }

<div class="pgContent"><a id="id-1.5.12.8.2" class="indexterm"></a><a id="id-1.5.12.8.3" class="indexterm"></a><p>
   Les niveaux d'isolation Repeatable Read et Serializable peuvent produire des
   erreurs conçues pour empêcher des anomalies de sérialisation.  Comme indiqué
   précédemment, les applications utilisant ces niveaux doivent être préparées
   pour tenter de nouveau les transactions qui échouent suite à des erreurs de
   sérialisation. Ce type de message d'erreur variera suivant les circonstances
   précises, mais il y aura toujours le code SQLSTATE <code class="literal">40001</code>
   (<code class="literal">serialization_failure</code>).
  </p><p>
   Il pourrait aussi être conseillé de reprendre les échecs de deadlock. Ils
   ont le code SQLSTATE <code class="literal">40P01</code>
   (<code class="literal">deadlock_detected</code>).
  </p><p>
   Dans certains cas, il est aussi approprié de tenter de nouveau après des
   échecs d'unicité, qui ont le code SQLSTATE <code class="literal">23505</code>
   (<code class="literal">unique_violation</code>), et des échecs de contrainte
   d'exclusion qui ont le code SQLSTATE <code class="literal">23P01</code>
   (<code class="literal">exclusion_violation</code>). Par exemple, si l'application
   sélectionne une nouvelle valeur pour une clé primaire après l'inspection les
   clés stockées enregistrées, elle pourrait obtenir un échec d'unicité parce
   qu'une autre application a sélectionné la même nouvelle clé en même temps.
   Ceci est en réalité un échec de sérialisation mais le serveur ne le détectera
   pas ainsi parce qu'il ne peut pas <span class="quote">« <span class="quote">voir</span> »</span> la connexion entre la
   valeur insérée et les lectures précédentes. Il existe aussi quelques cas
   spécifiques pour lesquels le serveur renverra une erreur d'unicité ou de
   contrainte d'exclusion même si, en principe, il a suffisamment d'informations
   pour déterminer qu'un problème de sérialisation en est la cause sous-jacente.
   Alors qu'il est recommendable de seulement tester de nouveau les erreurs
   <code class="literal">serialization_failure</code> de façon inconditionnelle, plus
   d'attention est nécessaire lors de nouvelles tentatives avec ces autres codes
   d'erreur car ils pourraient représenter des conditions d'erreur persistentes
   plutôt que des échecs temporaires.
  </p><p>
   Il est important de ré-essayer la transaction complète, incluant toute la
   logique qui décide quel SQL envoyer et/ou quelles valeurs utiliser.  De ce
   fait, <span class="productname">PostgreSQL</span> n'offre pas une capacité de
   tentatives automatiques car il ne peut le faire sans garantie d'exactitude.
  </p><p>
   Une nouvelle tentative ne garantit pas que la transaction nouvellement
   essayée se termine ; plusieurs essais pourraient se révéler nécessaires.
   Dans les cas avec une contention très haute, il est possible que la fin d'une
   transaction demande de nombreuses tentatives. Dans les cas impliquant une
   transaction préparée en conflit, il pourrait être impossible de progresser
   jusqu'à ce que la transaction préparée soit validée ou annulée.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="applevel-consistency.html" title="13.4. Vérification de cohérence des données au niveau de l&#x27;application"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 13.4. Vérification de cohérence des données au niveau de l&#x27;application</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="mvcc.html" title="Chapitre 13. Contrôle d&#x27;accès simultané"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/mvcc-serialization-failure-handling.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="mvcc-caveats.html" title="13.6. Avertissements">13.6. Avertissements <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/mvcc-serialization-failure-handling.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/mvcc.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
