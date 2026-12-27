---
title: "J.4. Construire la documentation avec Meson"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="docguide.html">Documentation</a></span> » <span class="breadcrumb-node">Construire la documentation avec Meson</span><div class="supported-versions">Supported Versions: <a href="../18/docguide-build-meson.html">18</a> / <a href="../17/docguide-build-meson.html">17</a> / <strong>16</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="docguide-build.html" title="J.3. Construire la documentation avec Make">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="docguide.html" title="Annexe J. Documentation">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="docguide-authoring.html" title="J.5. Écriture de la documentation">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">J.3. Construire la documentation avec Make </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> J.5. Écriture de la documentation</td></tr></table></div></div>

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
<code class="prompt">build$ </code><strong class="userinput"><code>ninja docs</code></strong>
</pre><p>
      Pour construire toutes les formes de documentation :
</p><pre class="screen">
<code class="prompt">build$ </code><strong class="userinput"><code>ninja alldocs</code></strong>
</pre><p>
      La sortie apparaît dans le sous-répertoire
      <code class="filename">build/doc/src/sgml</code>.
     </p></div>
