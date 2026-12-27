---
title: "SPI_freeplan"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-memory.html">Gestion de la mémoire</a></span> » <span class="breadcrumb-node">SPI_freeplan</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-freeplan.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-freeplan.html">16</a> / <a href="../15/spi-spi-freeplan.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-freetupletable.html" title="SPI_freetuptable">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-memory.html" title="45.3. Gestion de la mémoire">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-transaction.html" title="45.4. Gestion des transactions">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_freetuptable </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 45.4. Gestion des transactions</td></tr></table></div><a id="SPI-SPI-FREEPLAN"></a><div class="titlepage"></div><a id="id-1.8.12.10.14.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_freeplan</span>

<div class="pgContent"><p>SPI_freeplan — libère une requête préparée sauvegardée auparavant</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">int SPI_freeplan(SPIPlanPtr <em class="parameter"><code>plan</code></em>)</pre></div>

## Description { id="id-1.8.12.10.14.5" }

<div class="pgContent"><p>
   <code class="function">SPI_freeplan</code> libère une requête préparée
   retournée auparavant par <code class="function">SPI_prepare</code> ou sauvegardée par
   <code class="function">SPI_keepplan</code> ou <code class="function">SPI_saveplan</code>.
  </p></div>

## Arguments { id="id-1.8.12.10.14.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
      pointeur vers la requête à libérer
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.10.14.7" }

<div class="pgContent"><p>
   0 en cas de succès ;
   <code class="symbol">SPI_ERROR_ARGUMENT</code> si <em class="parameter"><code>plan</code></em>
   est <code class="symbol">NULL</code> ou invalide.
  </p></div>
