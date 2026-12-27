---
title: "SPI_cursor_close"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_cursor_close</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-cursor-close.html">18</a> / <a href="../17/spi-spi-cursor-close.html">17</a> / <strong>16</strong> / <a href="../15/spi-spi-cursor-close.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-scroll-cursor-move.html" title="SPI_scroll_cursor_move">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-keepplan.html" title="SPI_keepplan">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_scroll_cursor_move </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_keepplan</td></tr></table></div><a id="SPI-SPI-CURSOR-CLOSE"></a><div class="titlepage"></div><a id="id-1.8.12.8.28.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_cursor\_close</span>

<div class="pgContent"><p>SPI_cursor_close — ferme un curseur</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">void SPI_cursor_close(Portal <em class="parameter"><code>portal</code></em>)</pre></div>

## Description { id="id-1.8.12.8.28.5" }

<div class="pgContent"><p>
   <code class="function">SPI_cursor_close</code> ferme un curseur créé précédemment
   et libère la mémoire du portail.
  </p><p>
   Tous les curseurs ouverts sont fermés automatiquement à la fin de la
   transaction. <code class="function">SPI_cursor_close</code> n'a besoin d'être
   invoqué que s'il est désirable de libérer les ressources plus tôt.
  </p></div>

## Arguments { id="id-1.8.12.8.28.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">Portal <em class="parameter"><code>portal</code></em></code></span></dt><dd><p>
      portail contenant le curseur
     </p></dd></dl></div></div>
