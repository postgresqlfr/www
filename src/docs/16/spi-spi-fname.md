---
title: "SPI_fname"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface-support.html">Fonctions de support d'interface</a></span> » <span class="breadcrumb-node">SPI_fname</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-fname.html">18</a> / <a href="../17/spi-spi-fname.html">17</a> / <strong>16</strong> / <a href="../15/spi-spi-fname.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-interface-support.html" title="47.2. Fonctions de support d'interface">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface-support.html" title="47.2. Fonctions de support d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-fnumber.html" title="SPI_fnumber">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">47.2. Fonctions de support d'interface </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_fnumber</td></tr></table></div><a id="SPI-SPI-FNAME"></a><div class="titlepage"></div><a id="id-1.8.12.9.4.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_fname</span>

<div class="pgContent"><p>SPI_fname — détermine le nom de colonne pour le numéro de colonne
                               spécifié</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">char * SPI_fname(TupleDesc <em class="parameter"><code>rowdesc</code></em>, int <em class="parameter"><code>colnumber</code></em>)</pre></div>

## Description { id="id-1.8.12.9.4.5" }

<div class="pgContent"><p>
   <code class="function">SPI_fname</code> retourne une copie du nom de colonne d'une
   colonne spécifiée (vous pouvez utiliser <code class="function">pfree</code> pour
   libérer la copie du nom lorsque vous n'en avez plus besoin).
  </p></div>

## Arguments { id="id-1.8.12.9.4.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">TupleDesc <em class="parameter"><code>rowdesc</code></em></code></span></dt><dd><p>
      description de rangée d'entrée
     </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>colnumber</code></em></code></span></dt><dd><p>
      nombre de colonne (le compte commence à 1)
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.9.4.7" }

<div class="pgContent"><p>
   Le nom de colonne ; <code class="symbol">NULL</code> si
   <em class="parameter"><code>colnumber</code></em> est hors de portée.
   <code class="varname">SPI_result</code> est positionnée à
   <code class="symbol">SPI_ERROR_NOATTRIBUTE</code> en cas d'échec.
  </p></div>
