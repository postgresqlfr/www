---
title: "32.1. Qu'est-ce que le JIT ?"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="jit.html"><acronym class="acronym">JIT</acronym> (compilation à la volée)</a></span> » <span class="breadcrumb-node">Qu'est-ce que le <acronym class="acronym">JIT</acronym> ?</span><div class="supported-versions">Supported Versions: <a href="../18/jit-reason.html">18</a> / <a href="../17/jit-reason.html">17</a> / <a href="../16/jit-reason.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="jit.html" title="Chapitre 32. JIT (compilation à la volée)">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="jit.html" title="Chapitre 32. JIT (compilation à la volée)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="jit-decision.html" title="32.2. Quand utiliser le JIT ?">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 32. <acronym class="acronym">JIT</acronym> (compilation à la volée) </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 32.2. Quand utiliser le <acronym class="acronym">JIT</acronym> ?</td></tr></table></div></div>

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
   </p></div>
