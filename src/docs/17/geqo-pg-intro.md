---
title: "60.3. Optimisation génétique des requêtes (GEQO) dans PostgreSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="geqo.html">Optimiseur génétique de requêtes
  (<span class="foreignphrase"><em class="foreignphrase">Genetic Query Optimizer</em></span>)</a></span> » <span class="breadcrumb-node">Optimisation génétique des requêtes (<acronym class="acronym">GEQO</acronym>) dans
   PostgreSQL</span><div class="supported-versions">Supported Versions: <a href="../18/geqo-pg-intro.html">18</a> / <strong>17</strong> / <a href="../16/geqo-pg-intro.html">16</a> / <a href="../15/geqo-pg-intro.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="geqo-intro2.html" title="60.2. Algorithmes génétiques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 60.2. Algorithmes génétiques</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="geqo.html" title="Chapitre 60. Optimiseur génétique de requêtes
  (Genetic Query Optimizer)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/geqo-pg-intro.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="geqo-biblio.html" title="60.4. Lectures supplémentaires">60.4. Lectures supplémentaires <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 60\.3\. Optimisation génétique des requêtes (<acronym class="acronym">GEQO</acronym>) dans PostgreSQL { id="GEQO-PG-INTRO" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="geqo-pg-intro.html#GEQO-PG-INTRO-GEN-POSSIBLE-PLANS">60.3.1. Génération par le <acronym class="acronym">GEQO</acronym> des plans envisageables</a></span></dt><dt><span class="sect2"><a href="geqo-pg-intro.html#GEQO-FUTURE">60.3.2. Tâches à réaliser pour la future implantation du <acronym class="acronym">GEQO</acronym>
   </a></span></dt></dl></div><p>
   Le module <acronym class="acronym">GEQO</acronym> utilise une approche du problème
   d'optimisation des requêtes similaire à celui du voyageur
   de commerce (<acronym class="acronym">TSP</acronym>). Les plans de requêtes possibles sont
   codés comme des chaînes d'entiers. Chaque chaîne représente l'ordre de
   jointure d'une relation de la requête à une autre. Par exemple, l'arbre de
   jointure
   </p><pre class="literallayout">
    /\
    /\ 2
    /\ 3
    4  1
   </pre><p>
   est codé avec la chaîne d'entiers '4-1-3-2', ce qui signifie :
   première jointure entre les relations '4' et '1', puis '3' et enfin
   '2', avec 1, 2, 3, 4 les identifiants des relations pour l'optimiseur de
   <span class="productname">PostgreSQL</span>.
  </p><p>
   Les caractéristiques spécifiques de l'implantation du
   <acronym class="acronym">GEQO</acronym> sont :

   </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
      
      l'utilisation d'un algorithme génétique monostable (ou à état stable)
      (remplacement des individus les moins ciblés au lieu d'un remplacement
      global de génération) permet une convergence rapide vers des plans de
      requêtes améliorés ; c'est indispensable au traitement des requêtes dans un
      temps raisonnable ;
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      
      
      l'utilisation de croisements (recombinaisons) aux limites est particulièrement
      adapté pour la restriction des pertes aux limites lors de la résolution
      du problème du voyageur de commerce par un algorithme génétique ;
     </p></li><li class="listitem" style="list-style-type: disc"><p>
      la mutation en tant qu'opérateur génétique est rendue obsolète afin
      d'éviter la nécessité de mécanismes de réparation lors de la génération
      de tournées valides du problème du voyageur de commerce.
     </p></li></ul></div><p>
  </p><p>
   Diverses parties du module <acronym class="acronym">GEQO</acronym> sont adaptées de l'algorithme
   Genitor de D. Whitley.
  </p><p>
   Le module <acronym class="acronym">GEQO</acronym> permet à l'optimiseur de requêtes de
   <span class="productname">PostgreSQL</span> de supporter les requêtes disposant
   de jointures importantes de manière efficace via une recherche non
   exhaustive.
  </p></div>

### 60\.3\.1\. Génération par le <acronym class="acronym">GEQO</acronym> des plans envisageables { id="GEQO-PG-INTRO-GEN-POSSIBLE-PLANS" }

<div class="pgContent"><p>
    Le processus de planification du <acronym class="acronym">GEQO</acronym> utilise le code
    standard du planificateur pour créer les plans de parcours des relations
    individuelles. Les plans de jointure sont alors développés à l'aide de
    l'approche génétique. Comme décrit plus bas, chaque plan de jointure
    candidat est représenté par une séquence à laquelle joindre les relations
    de base. Lors de l'étape initiale, l'algorithme produit simplement quelques
    séquences de jointure aléatoirement. Pour chaque séquence considérée, le
    code du planificateur standard est invoqué pour estimer le coût de la
    requête à l'aide de cette séquence. (Pour chaque étape de la séquence, les
    trois stratégies de jointure sont considérées ; et tous les plans de
    parcours initiaux sont disponibles. Le coût estimé est le moins coûteux.)
    Les séquences dont le coût est moindre sont considérées <span class="quote">« <span class="quote">plus
     adaptées</span> »</span> que celle de coût plus élevé. L'algorithme génétique
    élimine les candidats les moins adaptés. De nouveaux candidats sont alors
    engendrés par combinaison de gènes de candidats à forte valeur
    d'adaptation  --  par l'utilisation de portions aléatoires de plans
    peu coûteux pour créer de nouvelles séquences. Ce processus est répété
    jusqu'à ce qu'un nombre prédéterminé de séquences aient été considérées ;
    la meilleure séquence rencontrée pendant la recherche est utilisée pour
    produire le plan final.
   </p><p>
    Ce processus est intrinsèquement non-déterministe, du fait des choix
    aléatoires effectués lors de la sélection initiale de la population et lors des
    <span class="quote">« <span class="quote">mutations</span> »</span> des meilleurs candidats qui s'en suivent. Pour
    éviter des modifications surprenantes du plan sélectionné, chaque exécution
    de l'algorithme relance son générateur aléatoire de numéros avec le
    paramètre <a class="xref" href="runtime-config-query.html#GUC-GEQO-SEED">geqo_seed</a>. Tant que
    <code class="varname">geqo_seed</code> et les autres paramètres GEQO sont fixes, le
    même plan sera généré pour une même requête (ainsi que pour certaines
    informations du planificateur comme les statistiques). Pour expérimenter
    différents chemins de recherche, modifiez <code class="varname">geqo_seed</code>.
   </p></div>

### 60\.3\.2\. Tâches à réaliser pour la future implantation du <acronym class="acronym">GEQO</acronym> { id="GEQO-FUTURE" }

<div class="pgContent"><p>
    Un gros travail est toujours nécessaire pour améliorer les paramètres de
    l'algorithme génétique.
    Dans le fichier
    <code class="filename">src/backend/optimizer/geqo/geqo_main.c</code>,
    pour les routines <code class="function">gimme_pool_size</code> et
    <code class="function">gimme_number_generations</code>, il faut trouver un
    compromis pour que les paramètres satisfassent deux besoins
    concurrents :
    </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: disc; "><li class="listitem"><p>
       l'optimisation du plan de requête ;
      </p></li><li class="listitem"><p>
       le temps de calcul.
      </p></li></ul></div><p>
   </p><p>
    Dans l'implantation courante, l'adaptation de chaque séquence de jointure
    candidate est estimée par l'exécution ab-initio du code standard de
    sélection de jointure et d'estimation de coût utilisé par le planificateur.
    Avec l'hypothèse que différents candidats utilisent des sous-séquences de
    jointure similaires, une grande partie du travail est répétée. Ce
    processus peut être grandement accéléré en retenant les estimations de
    coût des sous-jointures. Le problème consiste à éviter d'étendre
    inutilement la mémoire en mémorisant ces états.
   </p><p>
    À un niveau plus basique, il n'est pas certain qu'optimiser
    une requête avec un algorithme génétique conçu pour le problème du
    voyageur de commerce soit approprié. Dans le cas du voyageur de commerce, le
    coût associé à une sous-chaîne quelconque (tour partiel) est
    indépendant du reste du tour, mais cela n'est certainement plus vrai dans
    le cas de l'optimisation de requêtes. Du coup, la question reste posée quant au fait
    que la recombinaison soit la procédure de mutation la plus efficace.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="geqo-intro2.html" title="60.2. Algorithmes génétiques"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 60.2. Algorithmes génétiques</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="geqo.html" title="Chapitre 60. Optimiseur génétique de requêtes
  (Genetic Query Optimizer)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/geqo-pg-intro.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="geqo-biblio.html" title="60.4. Lectures supplémentaires">60.4. Lectures supplémentaires <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/geqo-pg-intro.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/geqo.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
