---
title: "Annexe E. Notes de version"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-node">Notes de version</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/release.html">17</a> / <a href="../16/release.html">16</a> / <a href="../15/release.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="xml-limits-conformance.html" title="D.3. Limitations XML et conformité à SQL/XML">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="appendixes.html" title="Partie VIII. Annexes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="release-18-6.html" title="E.1. Release 18.6">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">D.3. Limitations XML et conformité à SQL/XML </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> E.1. Release 18.6</td></tr></table></div></div>

## Annexe E\. Notes de version { id="RELEASE" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="release-18-6.html">E.1. Release 18.6</a></span></dt><dd><dl><dt><span class="sect2"><a href="release-18-6.html#RELEASE-18-6-MIGRATION">E.1.1. Migration to Version 18.6</a></span></dt><dt><span class="sect2"><a href="release-18-6.html#RELEASE-18-6-CHANGES">E.1.2. Changes</a></span></dt></dl></dd><dt><span class="sect1"><a href="release-18-4.html">E.2. Release 18.4</a></span></dt><dd><dl><dt><span class="sect2"><a href="release-18-4.html#RELEASE-18-4-MIGRATION">E.2.1. Migration to Version 18.4</a></span></dt><dt><span class="sect2"><a href="release-18-4.html#RELEASE-18-4-CHANGES">E.2.2. Changes</a></span></dt></dl></dd><dt><span class="sect1"><a href="release-18-3.html">E.3. Release 18.3</a></span></dt><dd><dl><dt><span class="sect2"><a href="release-18-3.html#RELEASE-18-3-MIGRATION">E.3.1. Migration to Version 18.3</a></span></dt><dt><span class="sect2"><a href="release-18-3.html#RELEASE-18-3-CHANGES">E.3.2. Changes</a></span></dt></dl></dd><dt><span class="sect1"><a href="release-18-2.html">E.4. Release 18.2</a></span></dt><dd><dl><dt><span class="sect2"><a href="release-18-2.html#RELEASE-18-2-MIGRATION">E.4.1. Migration to Version 18.2</a></span></dt><dt><span class="sect2"><a href="release-18-2.html#RELEASE-18-2-CHANGES">E.4.2. Changes</a></span></dt></dl></dd><dt><span class="sect1"><a href="release-18-1.html">E.5. Release 18.1</a></span></dt><dd><dl><dt><span class="sect2"><a href="release-18-1.html#RELEASE-18-1-MIGRATION">E.5.1. Migration to Version 18.1</a></span></dt><dt><span class="sect2"><a href="release-18-1.html#RELEASE-18-1-CHANGES">E.5.2. Changes</a></span></dt></dl></dd><dt><span class="sect1"><a href="release-18.html">E.6. Release 18</a></span></dt><dd><dl><dt><span class="sect2"><a href="release-18.html#RELEASE-18-HIGHLIGHTS">E.6.1. Overview</a></span></dt><dt><span class="sect2"><a href="release-18.html#RELEASE-18-MIGRATION">E.6.2. Migration to Version 18</a></span></dt><dt><span class="sect2"><a href="release-18.html#RELEASE-18-CHANGES">E.6.3. Changes</a></span></dt><dt><span class="sect2"><a href="release-18.html#RELEASE-18-ACKNOWLEDGEMENTS">E.6.4. Acknowledgments</a></span></dt></dl></dd><dt><span class="sect1"><a href="release-prior.html">E.7. Versions précédentes</a></span></dt></dl></div><p>
  Les notes de version contiennent les modifications significatives
  apparaissant dans chaque version de <span class="productname">PostgreSQL</span>.
  Elles contiennent aussi les fonctionnalités majeures et les problèmes de
  migration éventuels. Les notes de version ne contiennent pas les
  modifications qui n'affectent que peu d'utilisateurs ainsi que les
  modifications internes, non visibles pour les utilisateurs. Par exemple,
  l'optimiseur est amélioré dans pratiquement chaque version, mais les
  améliorations ne sont visibles par les utilisateurs que par la plus grande
  rapidité des requêtes.
 </p><p>
  Une liste complète de modifications est récupérable pour chaque version en
  lisant les validations <a class="link" href="git.html" title="I.1. Récupérer les sources via Git">Git</a>. La <a class="ulink" href="https://www.postgresql.org/list/pgsql-committers/" target="_top">liste de diffusion
   <code class="literal">pgsql-committers</code></a> enregistre en plus toutes les modifications du code
  source. Il existe aussi une <a class="ulink" href="https://git.postgresql.org/gitweb/?p=postgresql.git;a=summary" target="_top">interface web</a>
  montrant les modifications sur chaque fichier.
 </p><p>
  Le nom apparaissant auprès de chaque élément précise le développeur
  principal de cet élément. Bien sûr, toutes les modifications impliquent des
  discussions de la communauté et une relecture des correctifs, donc chaque
  élément est vraiment un travail de la communauté.
 </p><p id="RELEASE-COMMIT-LINKS">
  Les marqueurs de section (§) dans les notes de sections sont un lien
  vers les pages <a class="ulink" href="https://git.postgresql.org/gitweb/?p=postgresql.git" target="_top"><span class="application">gitweb</span></a>
  qui indiquent le premier commit <span class="application">git</span> pour la note
  relative. Il pourrait y avoir d'autres commits <span class="application">git</span>
  supplémentaires qui ne sont pas affichés.
  </p></div>
