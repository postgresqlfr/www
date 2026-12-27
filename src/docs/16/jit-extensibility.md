---
title: "32.4. Extensibilité"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="jit.html"><acronym class="acronym">JIT</acronym> (compilation à la volée)</a></span> » <span class="breadcrumb-node">Extensibilité</span><div class="supported-versions">Supported Versions: <a href="../18/jit-extensibility.html">18</a> / <a href="../17/jit-extensibility.html">17</a> / <strong>16</strong> / <a href="../15/jit-extensibility.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="jit-configuration.html" title="32.3. Configuration">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="jit.html" title="Chapitre 32. JIT (compilation à la volée)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="regress.html" title="Chapitre 33. Tests de régression">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">32.3. Configuration </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 33. Tests de régression</td></tr></table></div></div>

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
    </p></div>
