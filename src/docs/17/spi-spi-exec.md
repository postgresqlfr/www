---
title: "SPI_exec"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_exec</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-exec.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-exec.html">16</a> / <a href="../15/spi-spi-exec.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-execute.html" title="SPI_execute">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="45.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-execute-extended.html" title="SPI_execute_extended">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_execute </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_execute_extended</td></tr></table></div><a id="SPI-SPI-EXEC"></a><div class="titlepage"></div><a id="id-1.8.12.8.5.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_exec</span>

<div class="pgContent"><p>SPI_exec — exécute une commande en lecture/écriture</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">int SPI_exec(const char * <em class="parameter"><code>command</code></em>, long <em class="parameter"><code>count</code></em>)</pre></div>

## Description { id="id-1.8.12.8.5.5" }

<div class="pgContent"><p>
      <code class="function">SPI_exec</code> est identique à
      <code class="function">SPI_execute</code>, mais le paramètre
      <em class="parameter"><code>read_only</code></em> de ce dernier est bloqué sur la valeur
      <code class="literal">false</code>.
  </p></div>

## Arguments { id="id-1.8.12.8.5.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>command</code></em></code></span></dt><dd><p>
          chaîne contenant la commande à exécuter
        </p></dd><dt><span class="term"><code class="literal">long <em class="parameter"><code>count</code></em></code></span></dt><dd><p>
          nombre maximum de lignes à renvoyer ou <code class="literal">0</code> pour
          aucune limite
        </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.8.5.7" }

<div class="pgContent"><p>
    Voir <code class="function">SPI_execute</code>.
  </p></div>
