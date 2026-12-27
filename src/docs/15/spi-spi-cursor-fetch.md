---
title: "SPI_cursor_fetch"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_cursor_fetch</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-cursor-fetch.html">18</a> / <a href="../17/spi-spi-cursor-fetch.html">17</a> / <a href="../16/spi-spi-cursor-fetch.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-cursor-find.html" title="SPI_cursor_find">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-cursor-move.html" title="SPI_cursor_move">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_cursor_find </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_cursor_move</td></tr></table></div><a id="SPI-SPI-CURSOR-FETCH"></a><div class="titlepage"></div><a id="id-1.8.12.8.24.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_cursor\_fetch</span>

<div class="pgContent"><p>SPI_cursor_fetch — extrait des lignes à partir d'un curseur</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">void SPI_cursor_fetch(Portal <em class="parameter"><code>portal</code></em>, bool <em class="parameter"><code>forward</code></em>, long <em class="parameter"><code>count</code></em>)</pre></div>

## Description { id="id-1.8.12.8.24.5" }

<div class="pgContent"><p>
   <code class="function">SPI_cursor_fetch</code> extrait des lignes à partir d'un
   curseur. Ceci est équivalent à un sous-ensemble de la commande SQL
   <code class="command">FETCH</code> (voir <code class="function">SPI_scroll_cursor_fetch</code>
   pour plus de détails).
  </p></div>

## Arguments { id="id-1.8.12.8.24.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">Portal <em class="parameter"><code>portal</code></em></code></span></dt><dd><p>
      portail contenant le curseur
     </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>forward</code></em></code></span></dt><dd><p>
     vrai pour une extraction en avant, faux pour une extraction en arrière
     </p></dd><dt><span class="term"><code class="literal">long <em class="parameter"><code>count</code></em></code></span></dt><dd><p>
      nombre maximum de lignes à récupérer
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.8.24.7" }

<div class="pgContent"><p>
   <code class="varname">SPI_processed</code> et
   <code class="varname">SPI_tuptable</code> sont positionnés comme dans
   <code class="function">SPI_execute</code> en cas de réussite.
  </p></div>

## Notes { id="id-1.8.12.8.24.8" }

<div class="pgContent"><p>
   Récupérer en sens inverse pourrait échouer si le plan du curseur n'était pas
   créé avec l'option <code class="symbol">CURSOR_OPT_SCROLL</code>.
  </p></div>
