---
title: "32.4. Extensibilité"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="jit.html"><acronym class="acronym">JIT</acronym> (compilation à la volée)</a></span> » <span class="breadcrumb-node">Extensibilité</span><div class="supported-versions">Supported Versions: <a href="../18/jit-extensibility.html">18</a> / <a href="../17/jit-extensibility.html">17</a> / <strong>16</strong> / <a href="../15/jit-extensibility.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="jit-configuration.html" title="32.3. Configuration"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.3. Configuration</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="jit.html" title="Chapitre 32. JIT (compilation à la volée)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/jit-extensibility.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="regress.html" title="Chapitre 33. Tests de régression">Chapitre 33. Tests de régression <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 32\.4\. Extensibilité { id="JIT-EXTENSIBILITY" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="jit-extensibility.html#JIT-EXTENSIBILITY-BITCODE">32.4.1. Support de l'intégration pour les extensions</a></span></dt><dt><span class="sect2"><a href="jit-extensibility.html#JIT-PLUGGABLE">32.4.2. Fournisseur <acronym class="acronym">JIT</acronym> interchangeable</a></span></dt></dl></div></div>

### 32\.4\.1\. Support de l'intégration pour les extensions { id="JIT-EXTENSIBILITY-BITCODE" }

<div class="pgContent"><p>
    L'implémentation <acronym class="acronym">JIT</acronym> de
    <span class="productname">PostgreSQL</span> peut intégrer le corps des fonctions
    de type <code class="literal">C</code> et <code class="literal">internal</code>, ainsi que les
    opérateurs basés sur ces fonctions. Voir <a class="xref" href="jit-reason.html#JIT-INLINING" title="32.1.2. Inclusion">Section 32.1.2</a>.
    Pour le faire pour les fonctions au sein des extensions, la définition de
    ces fonctions doit être disponible. En utilisant <a class="link" href="extend-pgxs.html" title="38.18. Outils de construction d'extension">PGXS</a> pour construire une extension pour un
    serveur compilé avec le support JIT LLVM, les fichiers nécessaires seront
    automatiquement installés.
   </p><p>
    Les fichiers adéquats doivent être installés dans
    <code class="filename">$pkglibdir/bitcode/$extension/</code>
    et un résumé de ceux-ci dans
    <code class="filename">$pkglibdir/bitcode/$extension.index.bc</code>, où
    <code class="literal">$pkglibdir</code> est le répertoire retourné par
    <code class="literal">pg_config --pkglibdir</code> et <code class="literal">$extension</code>
    le nom (<span class="foreignphrase"><em class="foreignphrase">basename</em></span>) de la librairie partagée de
    l'extension.

    </p><div class="note"><h3 class="title">Note</h3><p>
      Pour les fonctions construites dans <span class="productname">PostgreSQL</span>
      même, le bitcode est installé dans
      <code class="literal">$pkglibdir/bitcode/postgres</code>.
     </p></div><p>
   </p></div>

### 32\.4\.2\. Fournisseur <acronym class="acronym">JIT</acronym> interchangeable { id="JIT-PLUGGABLE" }

<div class="pgContent"><p>
    <span class="productname">PostgreSQL</span> fournit une implémentation du
    <acronym class="acronym">JIT</acronym> basée sur <span class="productname">LLVM</span>.
    L'interface au fournisseur du <acronym class="acronym">JIT</acronym> est ouverte et le
    fournisseur peut être changé sans recompiler (bien qu'actuellement, le
    processus de construction fournit seulement des données de support pour
    <span class="productname">LLVM</span>). Le fournisseur actif est choisi par le
    GUC <a class="xref" href="runtime-config-client.html#GUC-JIT-PROVIDER">jit_provider</a>.
   </p></div>

#### 32\.4\.2\.1\. Interface du fournisseur <acronym class="acronym">JIT</acronym> { id="JIT-PLUGGABLE-PROVIDER-INTERFACE" }

<div class="pgContent"><p>
     Un fournisseur <acronym class="acronym">JIT</acronym> est chargé en chargeant dynamiquement
     la librairie partagée indiquée. Pour la situer, le chemin de recherche de
     librairie habituel est utilisé. Pour fournir les callbacks du fournisseur
     <acronym class="acronym">JIT</acronym> et pour indiquer que la librairie est bien un fournisseur
     <acronym class="acronym">JIT</acronym>, cette dernière doit fournir une fonction C nommée
     <code class="function">_PG_jit_provider_init</code>. À cette fonction est passée
     une structure qui doit être remplie avec les pointeurs des fonctions
     callback pour les différentes actions.
     </p><pre class="programlisting">
struct JitProviderCallbacks
{
    JitProviderResetAfterErrorCB reset_after_error;
    JitProviderReleaseContextCB release_context;
    JitProviderCompileExprCB compile_expr;
};

extern void _PG_jit_provider_init(JitProviderCallbacks *cb);
     </pre><p>
    </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="jit-configuration.html" title="32.3. Configuration"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 32.3. Configuration</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="jit.html" title="Chapitre 32. JIT (compilation à la volée)"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/jit-extensibility.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="regress.html" title="Chapitre 33. Tests de régression">Chapitre 33. Tests de régression <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/jit-extensibility.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/jit.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
