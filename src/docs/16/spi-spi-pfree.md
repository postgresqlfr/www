---
title: "SPI_pfree"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-memory.html">Gestion de la mémoire</a></span> » <span class="breadcrumb-node">SPI_pfree</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-pfree.html">18</a> / <a href="../17/spi-spi-pfree.html">17</a> / <strong>16</strong> / <a href="../15/spi-spi-pfree.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-realloc.html" title="SPI_repalloc">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-memory.html" title="47.3. Gestion de la mémoire">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-copytuple.html" title="SPI_copytuple">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_repalloc </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_copytuple</td></tr></table></div><a id="SPI-SPI-PFREE"></a><div class="titlepage"></div><a id="id-1.8.12.10.8.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_pfree</span>

<div class="pgContent"><p>SPI_pfree — libère de la mémoire dans le contexte de mémoire
                                               courant</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">void SPI_pfree(void * <em class="parameter"><code>pointer</code></em>)</pre></div>

## Description { id="id-1.8.12.10.8.5" }

<div class="pgContent"><p>
   <code class="function">SPI_pfree</code> libère de la mémoire allouée auparavant
   par <code class="function">SPI_palloc</code> ou
   <code class="function">SPI_repalloc</code>.
  </p><p>
   Cette fonction n'est plus différente du <code class="function">pfree</code>
   standard. Elle n'est conservée que pour la compatibilité
   du code existant.
  </p></div>

## Arguments { id="id-1.8.12.10.8.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">void * <em class="parameter"><code>pointer</code></em></code></span></dt><dd><p>
      pointeur vers l'espace de stockage à libérer
     </p></dd></dl></div></div>
