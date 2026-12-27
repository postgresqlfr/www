---
title: "F.24. old_snapshot -- inspecter l'état de old_snapshot_threshold"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">old_snapshot  --  inspecter l'état de <code class="literal">old_snapshot_threshold</code></span><div class="supported-versions">Supported Versions: <strong>16</strong> / <a href="../15/oldsnapshot.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ltree.html" title="F.23. ltree  --  type de données hiérarchique style arbre">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pageinspect.html" title="F.25. pageinspect  --  inspection bas niveau des blocs d'une base de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.23. ltree  --  type de données hiérarchique style arbre </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.25. pageinspect  --  inspection bas niveau des blocs d'une base de données</td></tr></table></div></div>

## F\.24\. old\_snapshot \-\- inspecter l'état de <code class="literal">old\_snapshot\_threshold</code> { id="OLDSNAPSHOT" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="oldsnapshot.html#OLDSNAPSHOT-FUNCTIONS">F.24.1. Fonctions</a></span></dt></dl></div><a id="id-1.11.7.35.2" class="indexterm"></a><p>
  Le module <code class="filename">old_snapshot</code> permet la vérification
  de l'état du serveur qui est utilisé pour implémenter
  <a class="xref" href="runtime-config-resource.html#GUC-OLD-SNAPSHOT-THRESHOLD">old_snapshot_threshold</a>.
 </p></div>

### F\.24\.1\. Fonctions { id="OLDSNAPSHOT-FUNCTIONS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="function">pg_old_snapshot_time_mapping(array_offset OUT int4, end_timestamp OUT timestamptz, newest_xmin OUT xid) returns setof record</code></span></dt><dd><p>
      Renvoie toutes les entrées de correspondance entre l'horodatage du serveur
      et les XID. Chaque entrée représente le xmin le plus récent de tout
      snapshot pris dans la minute correspondante.
     </p></dd></dl></div></div>
