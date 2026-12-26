<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>J.4. Construire la documentation avec Meson</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="docguide-build.html" title="J.3. Construire la documentation avec Make" /><link rel="next" href="docguide-authoring.html" title="J.5. Écriture de la documentation" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="docguide.html">Documentation</a></span> » <span class="breadcrumb-node">Construire la documentation avec Meson</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="docguide-build.html" title="J.3. Construire la documentation avec Make">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="docguide.html" title="Annexe J. Documentation">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="docguide-authoring.html" title="J.5. Écriture de la documentation">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">J.3. Construire la documentation avec Make </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> J.5. Écriture de la documentation</td></tr></table></div><div class="sect1" id="DOCGUIDE-BUILD-MESON"><div class="titlepage"><div><div><h2 class="title" style="clear: both">J.4. Construire la documentation avec Meson <a href="#DOCGUIDE-BUILD-MESON" class="id_link">#</a></h2></div></div></div><p>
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
     </p></div></div></body></html>