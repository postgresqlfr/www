---
title: "SPI_getargcount"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_getargcount</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-getargcount.html">18</a> / <a href="../17/spi-spi-getargcount.html">17</a> / <a href="../16/spi-spi-getargcount.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-prepare-params.html" title="SPI_prepare_params">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-getargtypeid.html" title="SPI_getargtypeid">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_prepare_params </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_getargtypeid</td></tr></table></div><a id="SPI-SPI-GETARGCOUNT"></a><div class="titlepage"></div><a id="id-1.8.12.8.12.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_getargcount</span>

<div class="pgContent"><p>SPI_getargcount — renvoie le nombre d'arguments nécessaire à une requête
         par <code class="function">SPI_prepare</code></p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">int SPI_getargcount(SPIPlanPtr <em class="parameter"><code>plan</code></em>)</pre></div>

## Description { id="id-1.8.12.8.12.5" }

<div class="pgContent"><p>
      <code class="function">SPI_getargcount</code> renvoie le nombre d'arguments
      nécessaires pour exécuter une requête préparée par
      <code class="function">SPI_prepare</code>.
    </p></div>

## Arguments { id="id-1.8.12.8.12.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
            requête préparée (renvoyée par <code class="function">SPI_prepare</code>)
          </p></dd></dl></div></div>

## Code de retour { id="id-1.8.12.8.12.7" }

<div class="pgContent"><p>
      Le nombre d'arguments attendus par le <em class="parameter"><code>plan</code></em>.
      Si <em class="parameter"><code>plan</code></em> est <code class="symbol">NULL</code> ou invalide,
    <code class="varname">SPI_result</code> est initialisé à <code class="symbol">SPI_ERROR_ARGUMENT</code>
    et -1 est renvoyé.
    </p></div>
