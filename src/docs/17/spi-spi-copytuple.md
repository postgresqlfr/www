---
title: "SPI_copytuple"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-memory.html">Gestion de la mémoire</a></span> » <span class="breadcrumb-node">SPI_copytuple</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-copytuple.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-copytuple.html">16</a> / <a href="../15/spi-spi-copytuple.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-pfree.html" title="SPI_pfree">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-memory.html" title="45.3. Gestion de la mémoire">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-returntuple.html" title="SPI_returntuple">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_pfree </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_returntuple</td></tr></table></div><a id="SPI-SPI-COPYTUPLE"></a><div class="titlepage"></div><a id="id-1.8.12.10.9.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_copytuple</span>

<div class="pgContent"><p>SPI_copytuple — effectue une copie d'une ligne dans le contexte de mémoire
                                                 courant</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">HeapTuple SPI_copytuple(HeapTuple <em class="parameter"><code>row</code></em>)</pre></div>

## Description { id="id-1.8.12.10.9.5" }

<div class="pgContent"><p>
   <code class="function">SPI_copytuple</code> crée une copie d'une ligne dans le
   contexte de mémoire courant. Ceci est normalement utilisé pour renvoyer une
   ligne modifiée à partir d'un trigger. Dans une fonction déclarée pour
   renvoyer un type composite, utilisez <code class="function">SPI_returntuple</code> à
   la place.
  </p><p>
   Cette fonction peut seulement être utilisée durant une connexion SPI.
   Sinon, elle renvoie NULL et affecte <code class="symbol">SPI_ERROR_UNCONNECTED</code>
   à <code class="varname">SPI_result</code>.
  </p></div>

## Arguments { id="id-1.8.12.10.9.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">HeapTuple <em class="parameter"><code>row</code></em></code></span></dt><dd><p>
      ligne à copier
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.10.9.7" }

<div class="pgContent"><p>
   la ligne copiée ou <code class="symbol">NULL</code> en cas d'erreur
   (voir <code class="varname">SPI_result</code> pour une indication sur l'erreur)
  </p></div>
