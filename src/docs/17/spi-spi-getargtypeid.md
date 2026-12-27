---
title: "SPI_getargtypeid"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_getargtypeid</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-getargtypeid.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-getargtypeid.html">16</a> / <a href="../15/spi-spi-getargtypeid.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-getargcount.html" title="SPI_getargcount">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="45.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-is-cursor-plan.html" title="SPI_is_cursor_plan">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_getargcount </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_is_cursor_plan</td></tr></table></div><a id="SPI-SPI-GETARGTYPEID"></a><div class="titlepage"></div><a id="id-1.8.12.8.13.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_getargtypeid</span>

<div class="pgContent"><p>SPI_getargtypeid — renvoie l'OID du type de données pour un argument de la
           requête préparée par <code class="function">SPI_prepare</code></p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">Oid SPI_getargtypeid(SPIPlanPtr <em class="parameter"><code>plan</code></em>, int <em class="parameter"><code>argIndex</code></em>)</pre></div>

## Description { id="id-1.8.12.8.13.5" }

<div class="pgContent"><p>
      <code class="function">SPI_getargtypeid</code> renvoie l'OID représentant
      le type pour le <em class="parameter"><code>argIndex</code></em>-ième
      argument d'une requête préparée par <code class="function">SPI_prepare</code>. Le
      premier argument se trouve à l'index zéro.
    </p></div>

## Arguments { id="id-1.8.12.8.13.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
            requête préparée (renvoyée par <code class="function">SPI_prepare</code>)
          </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>argIndex</code></em></code></span></dt><dd><p>
            index de l'argument (à partir de zéro)
          </p></dd></dl></div></div>

## Code de retour { id="id-1.8.12.8.13.7" }

<div class="pgContent"><p>
      L'OID du type de l'argument à l'index donné.
      Si le <em class="parameter"><code>plan</code></em> est <code class="symbol">NULL</code> ou invalide,
      ou <em class="parameter"><code>argIndex</code></em> inférieur à 0 ou pas moins que le
      nombre d'arguments déclaré pour le <em class="parameter"><code>plan</code></em>,
      <code class="varname">SPI_result</code> est initialisé à
      <code class="symbol">SPI_ERROR_ARGUMENT</code> et <code class="symbol">InvalidOid</code> est
      renvoyé.
    </p></div>
