---
title: "F.46. tsm_system_rows"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules supplémentaires fournis</a></span> » <span class="breadcrumb-node">tsm_system_rows</span><div class="supported-versions">Supported Versions: <a href="../18/tsm-system-rows.html">18</a> / <a href="../17/tsm-system-rows.html">17</a> / <a href="../16/tsm-system-rows.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="test-decoding.html" title="F.45. test_decoding">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tsm-system-time.html" title="F.47. tsm_system_time">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.45. test_decoding </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> F.47. tsm_system_time</td></tr></table></div></div>

## F\.46\. tsm\_system\_rows { id="TSM-SYSTEM-ROWS" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="tsm-system-rows.html#id-1.11.7.56.8">F.46.1. Exemples</a></span></dt></dl></div><a id="id-1.11.7.56.2" class="indexterm"></a><p>
  Le module <code class="filename">tsm_system_rows</code> fournit la méthode
  d'échantillonage de table <code class="literal">SYSTEM_ROWS</code>, qui peut être
  utilisé dans la clause <code class="literal">TABLESAMPLE</code> d'une commande
  <a class="link" href="sql-select.html" title="SELECT"><code class="command">SELECT</code></a>.
 </p><p>
  Cette méthode d'échantillonnage accepte un argument de type entier
  correspondant au nombre maximum de lignes à lire. L'échantillon résultant
  contiendra toujours ce nombre exact de lignes, sauf si la table ne contient
  pas suffisamment de lignes, auquel cas la table entière est sélectionnée.
 </p><p>
  Comme la méthode interne <code class="literal">SYSTEM</code>,
  <code class="literal">SYSTEM_ROWS</code> réalise un échantillonnage au niveau des
  blocs de table, si bien que l'échantillonnage n'est pas complètement
  aléatoire mais peut être sensible à un effet de regroupement (<span class="foreignphrase"><em class="foreignphrase">clustering</em></span>),
  surtout si un petit nombre de lignes est demandé.
 </p><p>
  <code class="literal">SYSTEM_ROWS</code> ne supporte pas la clause
  <code class="literal">REPEATABLE</code>.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut
  <code class="literal">CREATE</code> sur la base de données courante.
 </p></div>

### F\.46\.1\. Exemples { id="id-1.11.7.56.8" }

<div class="pgContent"><p>
   Voici un exemple de sélection d'un échantillon d'une table avec
   <code class="literal">SYSTEM_ROWS</code>. Il faut tout d'abord installer
   l'extension :
  </p><pre class="programlisting">CREATE EXTENSION tsm_system_rows;</pre><p>
   Puis vous pouvez l'utiliser dans une commande <code class="command">SELECT</code>,
   par exemple :
  </p><pre class="programlisting">SELECT * FROM ma_table TABLESAMPLE SYSTEM_ROWS(100);</pre><p>
   Cette commande renverra un échantillon de 100 lignes depuis la table
   <code class="structname">ma_table</code> (sauf si la table contient moins de 100
   lignes visibles, auquel cas toutes les lignes sont renvoyées).
  </p></div>
