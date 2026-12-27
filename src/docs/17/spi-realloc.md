---
title: "SPI_repalloc"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-memory.html">Gestion de la mémoire</a></span> » <span class="breadcrumb-node">SPI_repalloc</span><div class="supported-versions">Supported Versions: <a href="../18/spi-realloc.html">18</a> / <strong>17</strong> / <a href="../16/spi-realloc.html">16</a> / <a href="../15/spi-realloc.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-palloc.html" title="SPI_palloc">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-memory.html" title="45.3. Gestion de la mémoire">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-pfree.html" title="SPI_pfree">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_palloc </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_pfree</td></tr></table></div><a id="SPI-REALLOC"></a><div class="titlepage"></div><a id="id-1.8.12.10.7.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_repalloc</span>

<div class="pgContent"><p>SPI_repalloc — ré-alloue de la mémoire dans le contexte de mémoire
                                             courant</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">void * SPI_repalloc(void * <em class="parameter"><code>pointer</code></em>, Size <em class="parameter"><code>size</code></em>)</pre></div>

## Description { id="id-1.8.12.10.7.5" }

<div class="pgContent"><p>
   <code class="function">SPI_repalloc</code> change la taille d'un segment de mémoire
   alloué auparavant en utilisant <code class="function">SPI_palloc</code>.
  </p><p>
   Cette fonction n'est plus différente du <code class="function">repalloc</code>
   standard. Elle n'est gardée que pour la compatibilité
   du code existant.
  </p></div>

## Arguments { id="id-1.8.12.10.7.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">void * <em class="parameter"><code>pointer</code></em></code></span></dt><dd><p>
      pointeur vers l'espace de stockage à modifier
     </p></dd><dt><span class="term"><code class="literal">Size <em class="parameter"><code>size</code></em></code></span></dt><dd><p>
      taille en octets du stockage à allouer
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.10.7.7" }

<div class="pgContent"><p>
   Pointeur vers le nouvel espace de stockage de taille spécifiée avec le
   contenu copié de l'espace existant
  </p></div>
