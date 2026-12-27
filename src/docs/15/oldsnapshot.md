---
title: "F.24. old_snapshot"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules supplémentaires fournis</a></span> » <span class="breadcrumb-node">old_snapshot</span><div class="supported-versions">Supported Versions: <a href="../16/oldsnapshot.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ltree.html" title="F.23. ltree">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="pageinspect.html" title="F.25. pageinspect">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.23. ltree </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> F.25. pageinspect</td></tr></table></div></div>

## F\.24\. old\_snapshot { id="OLDSNAPSHOT" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="oldsnapshot.html#id-1.11.7.34.4">F.24.1. Fonctions</a></span></dt></dl></div><a id="id-1.11.7.34.2" class="indexterm"></a><p>
  Le module <code class="filename">old_snapshot</code> permet la vérification
  de l'état du serveur qui est utilisé pour implémenter
  <a class="xref" href="runtime-config-resource.html#GUC-OLD-SNAPSHOT-THRESHOLD">old_snapshot_threshold</a>.
 </p></div>

### F\.24\.1\. Fonctions { id="id-1.11.7.34.4" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="function">pg_old_snapshot_time_mapping(array_offset OUT int4, end_timestamp OUT timestamptz, newest_xmin OUT xid) returns setof record</code></span></dt><dd><p>
      Renvoie toutes les entrées de correspondance entre l'horodatage du serveur
      et les XID. Chaque entrée représente le xmin le plus récent de tout
      snapshot pris dans la minute correspondante.
     </p></dd></dl></div></div>
