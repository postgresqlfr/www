---
title: "15.2. Quand la parallélisation des requêtes peut-elle être utilisée ?"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="parallel-query.html">Requêtes parallélisées</a></span> » <span class="breadcrumb-node">Quand la parallélisation des requêtes peut-elle être utilisée ?</span><div class="supported-versions">Supported Versions: <a href="../18/when-can-parallel-query-be-used.html">18</a> / <a href="../17/when-can-parallel-query-be-used.html">17</a> / <strong>16</strong> / <a href="../15/when-can-parallel-query-be-used.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="how-parallel-query-works.html" title="15.1. Comment fonctionne la parallélisation des requêtes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 15.1. Comment fonctionne la parallélisation des requêtes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/when-can-parallel-query-be-used.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="parallel-plans.html" title="15.3. Plans parallélisés">15.3. Plans parallélisés <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 15\.2\. Quand la parallélisation des requêtes peut\-elle être utilisée ? { id="WHEN-CAN-PARALLEL-QUERY-BE-USED" }

<div class="pgContent"><p>
   Il existe plusieurs paramètres pouvant empêcher le planificateur
   de la requête de générer un plan parallélisé quelles que soient les
   circonstances. Pour faire en sorte que des plans parallélisés puissent
   être générés, les paramètres suivants doivent être configurés ainsi :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     <a class="xref" href="runtime-config-resource.html#GUC-MAX-PARALLEL-WORKERS-PER-GATHER">max_parallel_workers_per_gather</a> doit être
     configuré à une valeur strictement positive. Ceci est un cas spécial
     du principe plus général qu'il n'y aura pas plus de
     <span class="foreignphrase"><em class="foreignphrase">workers</em></span> que le nombre configuré via
     <code class="varname">max_parallel_workers_per_gather</code>.
    </p></li></ul></div><p>
   De plus, le système ne doit pas fonctionner en mode mono-utilisateur.
   Comme le système de bases de données entier fonctionne alors avec un seul
   processus, aucun <span class="foreignphrase"><em class="foreignphrase">background
    worker</em></span> ne sera disponible.
  </p><p>
   Même quand il est possible, dans l'absolu, de générer des plans pour
   des requêtes parallélisées, le planificateur n'en générera pas
   pour une requête donnée si une des conditions suivantes se vérifie :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     La requête écrit des données ou verrouille des lignes de la base. Si une
     requête contient une opération de modification de données, soit au
     niveau supérieur, soit dans une CTE, aucun plan parallèle ne peut être
     généré pour cette requête. Il existe des exceptions : les commandes
     suivantes qui créent une nouvelle table et la remplissent. Un plan
     parallélisé peut être utilisé pour le <code class="literal">SELECT</code>
     sous-jacent de la requête :

     </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: circle; "><li class="listitem"><p><code class="command">CREATE TABLE ... AS</code></p></li><li class="listitem"><p><code class="command">SELECT INTO</code></p></li><li class="listitem"><p><code class="command">CREATE MATERIALIZED VIEW</code></p></li><li class="listitem"><p><code class="command">REFRESH MATERIALIZED VIEW</code></p></li></ul></div><p>
    </p></li><li class="listitem"><p>
     La requête est susceptible d'être suspendue durant l'exécution. Dans des
     situations où le système pense qu'une exécution pourrait être partielle ou
     incrémentale, aucun plan parallèle n'est généré.
     Par exemple, un curseur créé avec <a class="link" href="sql-declare.html" title="DECLARE">DECLARE CURSOR</a> n'utilisera jamais un plan
     parallélisé. De façon similaire, une boucle PL/pgSQL de la forme
     <code class="literal">FOR x IN query LOOP .. END LOOP</code> n'utilisera jamais
     un plan parallélisé, car le système est incapable de vérifier que le
     code dans la boucle peut s'exécuter en toute sécurité avec une requête
     parallélisée.
    </p></li><li class="listitem"><p>
     La requête utilise une fonction marquée
     <code class="literal">PARALLEL UNSAFE</code> (à parallélisation non sûre).
     La plupart des fonctions systèmes sont
     <code class="literal">PARALLEL SAFE</code> (à parallélisation sûre),
     mais les fonctions utilisateurs sont marquées
     <code class="literal">PARALLEL UNSAFE</code> par défaut. Voir la discussion
     de <a class="xref" href="parallel-safety.html" title="15.4. Sécurité de la parallélisation">Section 15.4</a>.
    </p></li><li class="listitem"><p>
     La requête est exécutée à l'intérieur d'une autre requête qui est déjà
     parallélisée. Par exemple, si une fonction appelée par une requête
     parallélisée exécute elle-même une requête SQL, celle-ci
     n'utilisera jamais un plan parallélisé. Ceci est une limitation de
     l'implémentation actuelle, mais il ne serait pas forcément souhaitable de la
     supprimer, car cela pourrait mener à ce qu'une seule requête
     utilise un très grand nombre de processus.
    </p></li></ul></div><p>
   Même quand un plan parallélisé est généré pour une requête donnée,
   certaines circonstances rendront impossible l'exécution en
   parallèle. Si cela arrive, le
   <span class="foreignphrase"><em class="foreignphrase">leader</em></span> exécutera tout seul la portion du
   plan sous le nœud <code class="literal">Gather</code>, pratiquement comme s'il
   n'était pas là. Ceci
   surviendra si une des conditions suivantes est vérifiée :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Aucun <span class="foreignphrase"><em class="foreignphrase">background worker</em></span> ne peut être
     obtenu à cause de la limitation sur le nombre total de
     <span class="foreignphrase"><em class="foreignphrase">background workers</em></span>, due au paramètre
     <a class="xref" href="runtime-config-resource.html#GUC-MAX-WORKER-PROCESSES">max_worker_processes</a>.
    </p></li><li class="listitem"><p>
     Aucun background worker ne peut être obtenu à cause de la limitation
     sur le nombre total de <span class="foreignphrase"><em class="foreignphrase">background workers</em></span>,
     démarrés dans le cadre de requêtes parallèles,
     qui ne peut pas dépasser <a class="xref" href="runtime-config-resource.html#GUC-MAX-PARALLEL-WORKERS">max_parallel_workers</a>.
    </p></li><li class="listitem"><p>
     Le client envoie un message Execute avec un nombre de lignes à récupérer
     différent de zéro. Voir la discussion sur le <a class="link" href="protocol-flow.html#PROTOCOL-FLOW-EXT-QUERY" title="55.2.3. Requête étendue">protocole de requête étendu</a>.
     Comme la bibliothèque <a class="link" href="libpq.html" title="Chapitre 34. libpq -- Bibliothèque C">libpq</a> ne fournit
     actuellement aucun moyen pour envoyer ce type de message, cela ne peut
     survenir qu'en utilisant un client qui ne se base
     pas sur la libpq. Si cela arrive fréquemment, ce pourrait être une
     bonne idée de configurer <a class="xref" href="runtime-config-resource.html#GUC-MAX-PARALLEL-WORKERS-PER-GATHER">max_parallel_workers_per_gather</a> à zéro pour les
     sessions concernées, pour éviter de générer des plans
     de requêtes non optimaux s'ils sont exécutés de façon sérialisée.
    </p></li></ul></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="how-parallel-query-works.html" title="15.1. Comment fonctionne la parallélisation des requêtes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 15.1. Comment fonctionne la parallélisation des requêtes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/when-can-parallel-query-be-used.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="parallel-plans.html" title="15.3. Plans parallélisés">15.3. Plans parallélisés <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/when-can-parallel-query-be-used.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/parallel.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
