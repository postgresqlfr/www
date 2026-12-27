---
title: "SPI_palloc"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-memory.html">Gestion de la mémoire</a></span> » <span class="breadcrumb-node">SPI_palloc</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-palloc.html">18</a> / <a href="../17/spi-spi-palloc.html">17</a> / <a href="../16/spi-spi-palloc.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-memory.html" title="47.3. Gestion de la mémoire">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-memory.html" title="47.3. Gestion de la mémoire">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-realloc.html" title="SPI_repalloc">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">47.3. Gestion de la mémoire </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_repalloc</td></tr></table></div><a id="SPI-SPI-PALLOC"></a><div class="titlepage"></div><a id="id-1.8.12.10.6.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_palloc</span>

<div class="pgContent"><p>SPI_palloc — alloue de la mémoire dans le contexte de mémoire
                                           courant</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">void * SPI_palloc(Size <em class="parameter"><code>size</code></em>)</pre></div>

## Description { id="id-1.8.12.10.6.5" }

<div class="pgContent"><p>
   <code class="function">SPI_palloc</code> alloue de la mémoire dans le contexte
   de mémoire courant.
  </p><p>
   Cette fonction peut seulement être utilisée durant une connexion SPI.
   Sinon, elle renvoie une erreur.
  </p></div>

## Arguments { id="id-1.8.12.10.6.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">Size <em class="parameter"><code>size</code></em></code></span></dt><dd><p>
      taille en octets du stockage à allouer
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.10.6.7" }

<div class="pgContent"><p>
   Pointeur vers le nouvel espace de stockage de la taille spécifiée
  </p></div>
