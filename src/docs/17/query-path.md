---
title: "50.1. Chemin d'une requête"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="overview.html">Présentation des mécanismes internes de PostgreSQL</a></span> » <span class="breadcrumb-node">Chemin d'une requête</span><div class="supported-versions">Supported Versions: <a href="../18/query-path.html">18</a> / <strong>17</strong> / <a href="../16/query-path.html">16</a> / <a href="../15/query-path.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="overview.html" title="Chapitre 50. Présentation des mécanismes internes de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 50. Présentation des mécanismes internes de PostgreSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="overview.html" title="Chapitre 50. Présentation des mécanismes internes de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/query-path.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="connect-estab.html" title="50.2. Établissement des connexions">50.2. Établissement des connexions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 50\.1\. Chemin d'une requête { id="QUERY-PATH" }

<div class="pgContent"><p>
   Ceci est un rapide aperçu des étapes franchies par une requête pour obtenir un résultat.
  </p><div class="procedure"><ol class="procedure" type="1"><li class="step"><p>
     Une connexion au serveur est établie par une application. Elle transmet
     une requête et attend le retour des résultats.
    </p></li><li class="step"><p>
     L'<em class="firstterm">étape d'analyse</em>
     (<span class="foreignphrase"><em class="foreignphrase">parser stage</em></span>)
     vérifie la syntaxe de la requête et crée un <em class="firstterm">arbre de
      requête</em> (<span class="foreignphrase"><em class="foreignphrase">query tree</em></span>).
    </p></li><li class="step"><p>
     Le <em class="firstterm">système de réécriture</em> (<span class="foreignphrase"><em class="foreignphrase">rewrite
      system</em></span>) recherche les <em class="firstterm">règles</em>
     (stockées dans les <em class="firstterm">catalogues système</em>) à appliquer
     à l'arbre de requête. Il exécute les transformations indiquées dans le
     <em class="firstterm">corps des règles</em> (<span class="foreignphrase"><em class="foreignphrase">rule
      bodies</em></span>).
    </p><p>
     La réalisation des <em class="firstterm">vues</em> est une application du
     système de réécriture. Toute requête utilisateur impliquant une vue
     (c'est-à-dire une <em class="firstterm">table virtuelle</em>), est réécrite
     en une requête qui accède aux <em class="firstterm">tables de base</em>, en
     fonction de la <em class="firstterm">définition de la vue</em>.
    </p></li><li class="step"><p>
     Le <em class="firstterm">planificateur/optimiseur</em>
     (<span class="foreignphrase"><em class="foreignphrase">planner/optimizer</em></span>)
     transforme l'arbre de requête (réécrit) en un <em class="firstterm">plan de
      requête</em> (<span class="foreignphrase"><em class="foreignphrase">query plan</em></span>) passé
     en entrée de l'<em class="firstterm">exécuteur</em>.
    </p><p>
     Il crée tout d'abord tous les <em class="firstterm">chemins</em>
     possibles conduisant aux résultats. Ainsi, s'il existe un index sur
     une relation à parcourir, il existe deux chemins pour le parcours.
     Le premier consiste en un simple parcours séquentiel, le second
     utilise l'index. Le coût d'exécution de chaque chemin est estimé ;
     le chemin le moins coûteux est alors choisi. Ce dernier est étendu en
     un plan complet que l'exécuteur peut utiliser.
    </p></li><li class="step"><p>
     L'exécuteur traverse récursivement les étapes de l'<em class="firstterm">arbre de
      planification</em> (<span class="foreignphrase"><em class="foreignphrase">plan tree</em></span>) et
     retrouve les lignes en fonction de ce plan. L'exécuteur utilise le
     <em class="firstterm">système de stockage</em> lors du parcours des relations,
     exécute les <em class="firstterm">tris</em> et <em class="firstterm">jointures</em>,
     évalue les <em class="firstterm">qualifications</em> et retourne finalement
     les lignes concernées.
    </p></li></ol></div><p>
   Les sections suivantes présentent en détail les éléments
   brièvement décrits ci-dessus.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="overview.html" title="Chapitre 50. Présentation des mécanismes internes de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 50. Présentation des mécanismes internes de PostgreSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="overview.html" title="Chapitre 50. Présentation des mécanismes internes de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/query-path.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="connect-estab.html" title="50.2. Établissement des connexions">50.2. Établissement des connexions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/query-path.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/arch-dev.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
