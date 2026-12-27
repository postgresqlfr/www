---
title: "SPI_cursor_move"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_cursor_move</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-cursor-move.html">18</a> / <a href="../17/spi-spi-cursor-move.html">17</a> / <strong>16</strong> / <a href="../15/spi-spi-cursor-move.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-cursor-fetch.html" title="SPI_cursor_fetch">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-scroll-cursor-fetch.html" title="SPI_scroll_cursor_fetch">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_cursor_fetch </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_scroll_cursor_fetch</td></tr></table></div><a id="SPI-SPI-CURSOR-MOVE"></a><div class="titlepage"></div><a id="id-1.8.12.8.25.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_cursor\_move</span>

<div class="pgContent"><p>SPI_cursor_move — déplace un curseur</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">void SPI_cursor_move(Portal <em class="parameter"><code>portal</code></em>, bool <em class="parameter"><code>forward</code></em>, long <em class="parameter"><code>count</code></em>)</pre></div>

## Description { id="id-1.8.12.8.25.5" }

<div class="pgContent"><p>
   <code class="function">SPI_cursor_move</code> saute un certain nombre de lignes
   dans un curseur. Ceci est équivalent à un sous-ensemble de la commande SQL
   <code class="command">MOVE</code> (voir <code class="function">SPI_scroll_cursor_move</code>
   pour plus de détails).
  </p></div>

## Arguments { id="id-1.8.12.8.25.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">Portal <em class="parameter"><code>portal</code></em></code></span></dt><dd><p>
      portail contenant le curseur
     </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>forward</code></em></code></span></dt><dd><p>
      vrai pour un saut en avant, faux pour un saut en arrière
     </p></dd><dt><span class="term"><code class="literal">long <em class="parameter"><code>count</code></em></code></span></dt><dd><p>
      nombre maximum de lignes à déplacer
     </p></dd></dl></div></div>

## Notes { id="id-1.8.12.8.25.7" }

<div class="pgContent"><p>
   Se déplacer en sens inverse pourrait échouer si le plan du curseur n'a pas
   été créé avec l'option <code class="symbol">CURSOR_OPT_SCROLL</code> option.
  </p></div>
