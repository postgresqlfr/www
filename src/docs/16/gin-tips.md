---
title: "70.5. Conseils et astuces sur GIN"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="gin.html">Index GIN</a></span> » <span class="breadcrumb-node">Conseils et astuces sur GIN</span><div class="supported-versions">Supported Versions: <strong>16</strong> / <a href="../15/gin-tips.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="gin-implementation.html" title="70.4. Implantation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 70.4. Implantation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="gin.html" title="Chapitre 70. Index GIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/gin-tips.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="gin-limit.html" title="70.6. Limitations">70.6. Limitations <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 70\.5\. Conseils et astuces sur GIN { id="GIN-TIPS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term">Création vs insertion</span></dt><dd><p>
      L'insertion dans un index <acronym class="acronym">GIN</acronym> peut être lente du fait
      de la probabilité d'insertion de nombreuses clés pour chaque élément.
      C'est pourquoi, pour les chargements massifs dans une table, il est
      conseillé de supprimer l'index GIN et de le re-créer après le
      chargement.
     </p><p>
      Quand <code class="literal">fastupdate</code> est activé pour
      <acronym class="acronym">GIN</acronym>(voir <a class="xref" href="gin-implementation.html#GIN-FAST-UPDATE" title="70.4.1. Technique GIN de mise à jour rapide">Section 70.4.1</a> pour les
      détails), la pénalité est moindre que quand il n'est pas activé. Mais
      pour les très grosses mises à jour, il peut toujours être plus efficace
      de détruire et recréer l'index.
     </p></dd><dt><span class="term"><a class="xref" href="runtime-config-resource.html#GUC-MAINTENANCE-WORK-MEM">maintenance_work_mem</a></span></dt><dd><p>
      Le temps de construction d'un index <acronym class="acronym">GIN</acronym> dépend
      grandement du paramètre <code class="varname">maintenance_work_mem</code> ;
      il est contre-productif de limiter la mémoire de travail lors de la
      création d'un index.
     </p></dd><dt><span class="term"><a class="xref" href="runtime-config-client.html#GUC-GIN-PENDING-LIST-LIMIT">gin_pending_list_limit</a></span></dt><dd><p>
      Durant une série d'insertions dans un index <acronym class="acronym">GIN</acronym>
      existant pour lequel l'option <code class="literal">fastupdate</code> est activé,
      le système nettoiera la liste d'entrées en attente dès qu'elle
      deviendra plus grosse que la limite indiquée par
      <code class="varname">gin_pending_list_limit</code>. Afin d'éviter des
      fluctuations mesurables de temps de réponse, il est souhaitable d'avoir
      un nettoyage de la liste d'attente en arrière-plan (c'est-à-dire via
      autovacuum). Les opérations de nettoyage en avant-plan peuvent être
      évitées en augmentant <code class="varname">gin_pending_list_limit</code> ou en
      rendant le processus autovacuum plus aggressif. Toutefois, augmenter la
      limite de l'opération de nettoyage implique que si un nettoyage en
      avant-plan se produit, il prendra encore plus de temps.
     </p><p>
      <code class="varname">gin_pending_list_limit</code> peut être surchargé sur
      certains index en modifiant les paramètres de stockage, ce qui permet à
      chaque index d'avoir sa propre limite de nettoyage. Par exemple, il est
      possible d'augmenter la limite uniquement pour un index GIN fortement
      mis à jour ou de la diminuer dans le cas contraire.
     </p></dd><dt><span class="term"><a class="xref" href="runtime-config-client.html#GUC-GIN-FUZZY-SEARCH-LIMIT">gin_fuzzy_search_limit</a></span></dt><dd><p>
      La raison principale qui a poussé le développement des index
      <acronym class="acronym">GIN</acronym> a été la volonté d'ajouter les recherches plein
      texte dans <span class="productname">PostgreSQL</span> et il arrive
      fréquemment qu'une recherche de ce type renvoie un ensemble volumineux
      de résultats. Cela arrive d'autant plus fréquemment que la requête
      contient des mots très fréquents, auquel cas l'ensemble de résultats
      n'est même pas utile. Puisque la lecture des lignes sur disque et leur
      tri prend beaucoup de temps, cette situation est inacceptable en
      production. (La recherche dans l'index est, elle, très rapide.)
     </p><p>
      Pour faciliter l'exécution contrôlée de telles requêtes,
      <acronym class="acronym">GIN</acronym> dispose d'une limite supérieure souple
      configurable du nombre de lignes renvoyées, le paramètre de
      configuration <code class="varname">gin_fuzzy_search_limit</code>. Par défaut, il
      est positionné à 0 (c'est-à-dire sans limite). Si une limite différente
      de 0 est choisie, alors l'ensemble renvoyé est un sous-ensemble du
      résultat complet, choisi aléatoirement.
     </p><p>
      <span class="quote">« <span class="quote">Souple</span> »</span> signifie que le nombre réel de résultats renvoyés
      peut différer légèrement de la limite indiquée, en fonction de la
      requête et de la qualité du générateur de nombres aléatoires du
      système.
     </p><p>
      D'expérience, des valeurs de l'ordre de quelques milliers
      (5000  --  20000) fonctionnent bien.
     </p></dd></dl></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="gin-implementation.html" title="70.4. Implantation"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 70.4. Implantation</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="gin.html" title="Chapitre 70. Index GIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/gin-tips.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="gin-limit.html" title="70.6. Limitations">70.6. Limitations <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/gin-tips.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/gin.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
