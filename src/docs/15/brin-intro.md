---
title: "71.1. Introduction"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="brin.html">Index BRIN</a></span> » <span class="breadcrumb-node">Introduction</span><div class="supported-versions">Supported Versions: <a href="../16/brin-intro.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="brin.html" title="Chapitre 71. Index BRIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 71. Index BRIN</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="brin.html" title="Chapitre 71. Index BRIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/brin-intro.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="brin-builtin-opclasses.html" title="71.2. Classes d&#x27;opérateur intégrées">71.2. Classes d&#x27;opérateur intégrées <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 71\.1\. Introduction { id="BRIN-INTRO" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="brin-intro.html#BRIN-OPERATION">71.1.1. Maintenance de l'index</a></span></dt></dl></div><p>
   <acronym class="acronym">BRIN</acronym> signifie Block Range Index, soit index par
   intervalles de bloc. <acronym class="acronym">BRIN</acronym> est conçu pour gérer de grosses
   tables dont certaines ont des colonnes ayant une corrélation naturelle avec
   leur stockage physique.
  </p><p>
   <acronym class="acronym">BRIN</acronym> fonctionne en terme d'<em class="firstterm">intervalle de blocs</em>
   (ou <span class="quote">« <span class="quote">intervalle de pages</span> »</span>).
   Un <em class="firstterm">intervalle de bloc</em> est un
   groupe de blocs physiquement adjacents dans la table ; Pour chaque
   gamme de bloc, un résumé des informations est stocké par l'index. Un exemple
   courant est une table avec une colonne date, contenant les références des
   ventes d'un magasin. Chaque commande y serait enregistrée chronologiquement.
   Dans la plupart des cas, les données seront donc insérées dans le même ordre
   où elles apparaîtront par la suite. De la même manière, une table, avec une
   colonne code postal, pourrait avoir tous les codes d'une même ville
   rassemblés naturellement au même endroit.
  </p><p>
   Les index <acronym class="acronym">BRIN</acronym> peuvent répondre à des requêtes via un
   parcours d'index bitmap classique, et retourneront toutes les lignes de
   toutes les pages dans chaque intervalle si le résumé des informations
   contenues dans l'index est cohérent avec les conditions de la requête.
   L'exécuteur de la requête doit revérifier ces lignes et annuler celles qui
   ne répondent pas aux conditions initiales de la requête. En d'autres termes,
   on parle d'index à perte (<span class="foreignphrase"><em class="foreignphrase">lossy</em></span>). Comme
   l'index <acronym class="acronym">BRIN</acronym> est un petit index, parcourir cet index
   ajoute une légère surcharge par rapport à un parcours séquentiel mais permet
   d'éviter de parcourir des grandes parties de la table où on sait qu'on ne
   trouvera pas de lignes à remonter.
  </p><p>
   Les données spécifiques qu'un index <acronym class="acronym">BRIN</acronym> va stocker, de
   même que les requêtes spécifiques auquel l'index va pouvoir répondre
   dépendent de la classe d'opérateurs choisie pour chaque colonne de l'index.
   Les types de données possédant un ordre de tri linéaire peuvent utiliser une
   classe d'opérateurs qui ne conserve que la valeur minimale et la valeur
   maximale dans chaque intervalle de bloc. Par exemple, un type géométrique
   peut stocker une <span class="foreignphrase"><em class="foreignphrase">bounding box</em></span> pour tous les
   objets de l'intervalle de bloc.
  </p><p>
   La taille de l'intervalle de bloc est déterminée à la création de l'index
   par le paramètre <code class="literal">pages_per_range</code> Le nombre des entrées de
   l'index sera égal à la taille de la relation en page, divisée par la valeur
   sélectionnée dans <code class="literal">pages_per_range</code>. De ce fait, plus ce
   nombre est bas, plus l'index sera volumineux (il y a plus d'entrées d'index
   à stocker) mais, en même temps, le résumé des informations stockées pourra
   être plus précis, et un nombre plus important de blocs de données pourront
   être ignorés pendant le parcours d'index.
  </p></div>

### 71\.1\.1\. Maintenance de l'index { id="BRIN-OPERATION" }

<div class="pgContent"><p>
    Lors de la création de l'index, toutes les pages de la table sont
    parcourues et un résumé des lignes de l'index est créé pour chaque
    intervalle, incluant certainement aussi un intervalle incomplet à la fin.
    Lors de l'ajout de nouvelles données dans des pages déjà incluses dans des
    résumés, cela va entraîner la mise à jour du résumé, avec les informations
    sur les nouvelles lignes insérées.
    Lorsqu'une nouvelle page est créée et qu'elle ne correspond à aucun des
    derniers intervalles résumés, l'intervalle auquel appartient la nouvelle
    page n'acquiert pas automatiquement un résumé ; ces lignes restent sans
    résumé jusqu'à ce qu'une exécution de résumé soit demandée plus tard, créant
    ainsi le résumé initial pour cet intervalle.
   </p><p>
    Il existe plusieurs façons de déclencher le résumé initial d'un intervalle
    de blocs. Si la table est traitée par VACUUM, soit manuellement soit par
    l'<a class="link" href="routine-vacuuming.html#AUTOVACUUM" title="25.1.6. Le démon auto-vacuum">autovacuum</a>, tous les intervalles de
    blocs existants non résumés sont résumés. De plus, si le paramètre <a class="xref" href="sql-createindex.html#INDEX-RELOPTION-AUTOSUMMARIZE">autosummarize</a> de l'index est activé, ce qui
    n'est pas le cas par défaut, à chaque fois que l'autovacuum est exécuté dans
    cette base, le résumé surviendra pour tous les intervalles de blocs non
    résumés qui ont été remplis, que la table elle-même soit traitée par
    l'autovacuum ou pas ; voir ci-dessous.
   </p><p>
    Dernièrement, les fonctions suivantes peuvent être utilisées :
    </p><table border="0" summary="Simple list" class="simplelist"><tr><td>
      <code class="function">brin_summarize_new_values(regclass)</code>
      qui résume tous les blocs sans résumé ;
     </td></tr><tr><td>
      <code class="function">brin_summarize_range(regclass, bigint)</code>
      qui résume seulement l'intervalle contenant le bloc donné
      s'il n'est pas résumé.
     </td></tr></table><p>
   </p><p>
    Quand le résumé automatique est activé, une requête est envoyée à
    l'<code class="literal">autovacuum</code> pour exécuter un résumé cible pour un
    intervalle de bloc quand une insertion est détecté pour le premier élément
    du premier bloc du prochain intervalle de bloc, opération à réaliser la
    prochaine fois qu'un autovacuum worker finit son exécution dans la même
    base. Si la queue des demandes est remplie, la demande n'est pas
    enregistrée et un message est enregistré dans les traces du serveur :
    </p><pre class="screen">
 LOG:  request for BRIN range summarization for index "brin_wi_idx" page 128 was not recorded
    </pre><p>
    Quand cela arrive, l'intervalle restera non résumé jusqu'à la prochaine
    exécution d'un vacuum standard sur la table ou jusqu'à ce qu'une des
    fonctions mentionnées ci-dessus soit appelée.
   </p><p>
    Inversement, un intervalle peut se voir supprimer son résumé avec la
    fonction <code class="function">brin_desummarize_range(regclass, bigint)</code>, qui
    est utile quand l'enregistrement de l'index n'est plus une très bonne
    représentation car les valeurs existantes ont changées. Voir <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-INDEX" title="9.27.8. Fonctions de maintenance des index">Section 9.27.8</a> pour les détails.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="brin.html" title="Chapitre 71. Index BRIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 71. Index BRIN</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="brin.html" title="Chapitre 71. Index BRIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/brin-intro.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="brin-builtin-opclasses.html" title="71.2. Classes d&#x27;opérateur intégrées">71.2. Classes d&#x27;opérateur intégrées <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/brin-intro.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/brin.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
