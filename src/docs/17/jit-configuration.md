---
title: "30.3. Configuration"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="jit.html"><acronym class="acronym">JIT</acronym> (compilation à la volée)</a></span> » <span class="breadcrumb-node">Configuration</span><div class="supported-versions">Supported Versions: <a href="../18/jit-configuration.html">18</a> / <strong>17</strong> / <a href="../16/jit-configuration.html">16</a> / <a href="../15/jit-configuration.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="jit-decision.html" title="30.2. Quand utiliser le JIT ?">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="jit.html" title="Chapitre 30. JIT (compilation à la volée)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="jit-extensibility.html" title="30.4. Extensibilité">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">30.2. Quand utiliser le <acronym class="acronym">JIT</acronym> ? </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 30.4. Extensibilité</td></tr></table></div></div>

## 30\.3\. Configuration { id="JIT-CONFIGURATION" }

<div class="pgContent"><p>
   La variable de configuration <a class="xref" href="runtime-config-query.html#GUC-JIT">jit</a> détermine si la
   compilation <acronym class="acronym">JIT</acronym> est activée ou désactivée. S'il est
   activé, les variables de configuration <a class="xref" href="runtime-config-query.html#GUC-JIT-ABOVE-COST">jit_above_cost</a>, <a class="xref" href="runtime-config-query.html#GUC-JIT-INLINE-ABOVE-COST">jit_inline_above_cost</a>
   et <a class="xref" href="runtime-config-query.html#GUC-JIT-OPTIMIZE-ABOVE-COST">jit_optimize_above_cost</a> déterminent si la
   compilation <acronym class="acronym">JIT</acronym> est réalisée pour une requête et combien
   d'effort est dépensé pour le faire.
  </p><p>
   <a class="xref" href="runtime-config-client.html#GUC-JIT-PROVIDER">jit_provider</a> détermine l'implémentation
   <acronym class="acronym">JIT</acronym> utilisée. Il est rarement requis de le modifier.
   Voir <a class="xref" href="jit-extensibility.html#JIT-PLUGGABLE" title="30.4.2. Fournisseur JIT interchangeable">Section 30.4.2</a>.
  </p><p>
   Dans un but de développement et de débogage, quelques paramètres de
   configuration supplémentaires existent, comme décrit dans <a class="xref" href="runtime-config-developer.html" title="19.17. Options pour les développeurs">Section 19.17</a>.
  </p></div>
