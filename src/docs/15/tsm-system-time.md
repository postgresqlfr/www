---
title: "F.47. tsm_system_time"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules supplémentaires fournis</a></span> » <span class="breadcrumb-node">tsm_system_time</span><div class="supported-versions">Supported Versions: <a href="../18/tsm-system-time.html">18</a> / <a href="../17/tsm-system-time.html">17</a> / <a href="../16/tsm-system-time.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tsm-system-rows.html" title="F.46. tsm_system_rows">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="unaccent.html" title="F.48. unaccent">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.46. tsm_system_rows </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> F.48. unaccent</td></tr></table></div></div>

## F\.47\. tsm\_system\_time { id="TSM-SYSTEM-TIME" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="tsm-system-time.html#id-1.11.7.57.8">F.47.1. Exemples</a></span></dt></dl></div><a id="id-1.11.7.57.2" class="indexterm"></a><p>
  Le module <code class="filename">tsm_system_time</code> fournit la méthode
  d'échantillonage de table <code class="literal">SYSTEM_TIME</code>, qui peut être
  utilisé par la clause <code class="literal">TABLESAMPLE</code> d'une commande
  <a class="link" href="sql-select.html" title="SELECT"><code class="command">SELECT</code></a>.
 </p><p>
  Cette méthode d'échantillonnage d'une table accepte un unique argument, de type
  nombre à virgule flottante, correspondant au nombre maximum de millisecondes
  passé à lire la table. Ceci vous donne un contrôle direct sur la durée de la
  requête, au prix d'une taille d'échantillon difficile à prédire.
  Ce résultat contiendra autant de lignes qu'il a été possible d'en
  lire pendant la durée spécifiée, sauf si la table a pu être lue entièrement
  avant.
 </p><p>
  De la même façon que la méthode interne <code class="literal">SYSTEM</code>,
  <code class="literal">SYSTEM_TIME</code> réalise un échantillonnage au niveau des
  blocs de table, si bien que l'échantillonnage n'est pas complètement
  aléatoire mais peut être sensible à un effet de regroupement (<span class="foreignphrase"><em class="foreignphrase">clustering</em></span>),
  surtout si un petit nombre de lignes est sélectionné.
 </p><p>
  <code class="literal">SYSTEM_TIME</code> ne supporte pas la clause
  <code class="literal">REPEATABLE</code>.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut
  <code class="literal">CREATE</code> sur la base de données courante.
 </p></div>

### F\.47\.1\. Exemples { id="id-1.11.7.57.8" }

<div class="pgContent"><p>
   Voici un exemple de sélection d'un échantillon d'une table avec
   <code class="literal">SYSTEM_TIME</code>. Il faut tout d'abord installer
   l'extension :
  </p><pre class="programlisting">CREATE EXTENSION tsm_system_time;</pre><p>
   Puis vous pouvez l'utiliser dans une commande <code class="command">SELECT</code>,
   par exemple :
  </p><pre class="programlisting">SELECT * FROM ma_table TABLESAMPLE SYSTEM_TIME(1000);</pre><p>
   Cette commande renverra autant de lignes de
   <code class="structname">ma_table</code> qu'il a pu en lire en une seconde (1000
   millisecondes). Bien sûr, si toute la table peut être lue en moins d'une
   seconde, toutes les lignes seront renvoyées.
  </p></div>
