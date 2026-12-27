---
title: "SPI_freetuple"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-memory.html">Gestion de la mémoire</a></span> » <span class="breadcrumb-node">SPI_freetuple</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-freetuple.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-freetuple.html">16</a> / <a href="../15/spi-spi-freetuple.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-modifytuple.html" title="SPI_modifytuple">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-memory.html" title="45.3. Gestion de la mémoire">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-freetupletable.html" title="SPI_freetuptable">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_modifytuple </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_freetuptable</td></tr></table></div><a id="SPI-SPI-FREETUPLE"></a><div class="titlepage"></div><a id="id-1.8.12.10.12.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_freetuple</span>

<div class="pgContent"><p>SPI_freetuple — libère une ligne allouée dans le contexte de mémoire
                                                       courant</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">void SPI_freetuple(HeapTuple <em class="parameter"><code>row</code></em>)</pre></div>

## Description { id="id-1.8.12.10.12.5" }

<div class="pgContent"><p>
   <code class="function">SPI_freetuple</code> libère une rangée allouée auparavant
   dans le contexte de mémoire courant.
  </p><p>
   Cette fonction n'est plus différente du standard
   <code class="function">heap_freetuple</code>. Elle est gardée juste pour la
   compatibilité du code existant.
  </p></div>

## Arguments { id="id-1.8.12.10.12.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">HeapTuple <em class="parameter"><code>row</code></em></code></span></dt><dd><p>
      rangée à libérer
     </p></dd></dl></div></div>
