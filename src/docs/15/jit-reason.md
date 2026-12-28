---
title: "32.1. Qu'est-ce que le JIT ?"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="jit.html"><acronym class="acronym">JIT</acronym> (compilation à la volée)</a></span> » <span class="breadcrumb-node">Qu'est-ce que le <acronym class="acronym">JIT</acronym> ?</span><div class="supported-versions">Supported Versions: <a href="../18/jit-reason.html">18</a> / <a href="../17/jit-reason.html">17</a> / <a href="../16/jit-reason.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="jit.html" title="Chapitre 32. JIT (compilation à la volée)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 32. JIT (compilation à la volée)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="jit.html" title="Chapitre 32. JIT (compilation à la volée)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/jit-reason.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="jit-decision.html" title="32.2. Quand utiliser le JIT ?">32.2. Quand utiliser le JIT ? <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 32\.1\. Qu'est\-ce que le <acronym class="acronym">JIT</acronym> ? { id="JIT-REASON" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="jit-reason.html#JIT-ACCELERATED-OPERATIONS">32.1.1. <acronym class="acronym">JIT</acronym> Opérations accélérées</a></span></dt><dt><span class="sect2"><a href="jit-reason.html#JIT-INLINING">32.1.2. Inclusion</a></span></dt><dt><span class="sect2"><a href="jit-reason.html#JIT-OPTIMIZATION">32.1.3. Optimisation</a></span></dt></dl></div><p>
   La compilation à la volée (ou <acronym class="acronym">JIT</acronym> pour
   <span class="foreignphrase"><em class="foreignphrase">Just-in-Time Compilation</em></span>) est le processus
   de transformation de l'évaluation d'un programme interprété en un programme
   natif, et ce pendant l'exécution. Par exemple, au lieu d'utiliser un code
   généraliste pouvant évaluer des expressions SQL arbitraires pour évaluer un
   prédicat SQL particulier comme <code class="literal">WHERE a.col = 3</code>, il est
   possible de générer une fonction spécifique à cette expression et qui peut
   être exécutée nativement par le CPU, apportant une accélération.
  </p><p>
   <span class="productname">PostgreSQL</span> sait procéder à une compilation
   <acronym class="acronym">JIT</acronym> grâce à
   <a class="ulink" href="https://llvm.org/" target="_top"><span class="productname">LLVM</span></a>
   s'il a été compilé avec
   <code class="literal">--with-llvm</code> (voir <a class="xref" href="install-procedure.html#CONFIGURE-WITH-LLVM"><code class="option">--with-llvm</code></a>).
  </p><p>
   Consultez <code class="filename">src/backend/jit/README</code> pour plus de détails.
  </p></div>

### 32\.1\.1\. <acronym class="acronym">JIT</acronym> Opérations accélérées { id="JIT-ACCELERATED-OPERATIONS" }

<div class="pgContent"><p>
    Actuellement, l'implémentation <acronym class="acronym">JIT</acronym>
    de <span class="productname">PostgreSQL</span>
    supporte l'accélération de l'évaluation d'expression et du décodage
    d'enregistrement. Plusieurs autres opérations pourraient être accélérées
    dans le futur.
   </p><p>
    L'évaluation d'expression est utilisée pour évaluer les clauses
    <code class="literal">WHERE</code>, les listes de colonnes, les agrégats et les projections.
    Elle peut être accélérée en générant du code spécifique à chaque cas.
   </p><p>
    Le décodage d'enregistrement est le processus de transformation d'un
    enregistrement sur disque (voir <a class="xref" href="storage-page-layout.html#STORAGE-TUPLE-LAYOUT" title="73.6.1. Disposition d'une ligne de table">Section 73.6.1</a>)
    dans sa représentation en mémoire.
    Il peut être accéléré en créant une fonction spécifique au format de la
    table et au nombre de colonnes extraites.
   </p></div>

### 32\.1\.2\. Inclusion { id="JIT-INLINING" }

<div class="pgContent"><p>
    <span class="productname">PostgreSQL</span> est très extensible et permet de
    définir de nouveaux types de données, fonctions, opérateurs et autres
    objets de base de données ; voir <a class="xref" href="extend.html" title="Chapitre 38. Étendre SQL">Chapitre 38</a>.
    En fait, ceux intégrés sont implémentés avec à peu près les mêmes
    mécanismes. Cette extensibilité a un surcoût, par exemple à cause des appels
    de fonction (voir <a class="xref" href="xfunc.html" title="38.3. Fonctions utilisateur">Section 38.3</a>).
    Pour réduire ce surcoût, la compilation <acronym class="acronym">JIT</acronym>
    peut intégrer le corps des petites fonctions dans les expressions qui les
    utilisent. Cela permet d'optimiser un pourcentage significatif du surcoût.
   </p></div>

### 32\.1\.3\. Optimisation { id="JIT-OPTIMIZATION" }

<div class="pgContent"><p>
    <span class="productname">LLVM</span>
    permet d'optimiser le code généré. Certaines optimisations sont suffisamment
    peu coûteuses pour être accomplies à chaque utilisation du
    <acronym class="acronym">JIT</acronym>, alors que d'autres n'ont de bénéfice que pour les
    requêtes durant plus longtemps.

    Voir <a class="ulink" href="https://llvm.org/docs/passes.html#transform-passes" target="_top"> pour
     plus de détails sur les optimisations.
    </a>
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="jit.html" title="Chapitre 32. JIT (compilation à la volée)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 32. JIT (compilation à la volée)</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="jit.html" title="Chapitre 32. JIT (compilation à la volée)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/jit-reason.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="jit-decision.html" title="32.2. Quand utiliser le JIT ?">32.2. Quand utiliser le JIT ? <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/jit-reason.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/jit.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
