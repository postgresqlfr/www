---
title: "J.4. Construire la documentation avec Meson"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="docguide.html">Documentation</a></span> » <span class="breadcrumb-node">Construire la documentation avec Meson</span><div class="supported-versions">Supported Versions: <a href="../18/docguide-build-meson.html">18</a> / <strong>17</strong> / <a href="../16/docguide-build-meson.html">16</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="docguide-build.html" title="J.3. Construire la documentation avec Make">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="docguide.html" title="Annexe J. Documentation">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="docguide-authoring.html" title="J.5. Écriture de la documentation">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">J.3. Construire la documentation avec Make </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> J.5. Écriture de la documentation</td></tr></table></div></div>

## J\.4\. Construire la documentation avec Meson { id="DOCGUIDE-BUILD-MESON" }

<div class="pgContent"><p>
      Deux options sont fournies pour construire la documentation en utilisant
      Meson. Positionnez-vous dans le répertoire  <code class="filename">build</code>
      avant d'exécuter une de ces commandes, ou ajoutez
      <code class="option">-C build</code> à la commande.
     </p><p>
      Pour construire uniquement la version <acronym class="acronym">HTML</acronym> de la
      documentation :
</p><pre class="screen">
<code class="prompt">build$ </code><strong class="userinput"><code>ninja html</code></strong>
</pre><p>
      Pour une liste des autres cibles de documentation, voir
      <a class="xref" href="install-meson.html#TARGETS-MESON-DOCUMENTATION" title="17.4.4.3. Cibles de documentation">Section 17.4.4.3</a>.
      La sortie apparaît dans le sous-répertoire
      <code class="filename">build/doc/src/sgml</code>.
     </p></div>
