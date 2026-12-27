---
title: "SPI_getrelname"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface-support.html">Fonctions de support d'interface</a></span> » <span class="breadcrumb-node">SPI_getrelname</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-getrelname.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-getrelname.html">16</a> / <a href="../15/spi-spi-getrelname.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-gettypeid.html" title="SPI_gettypeid">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface-support.html" title="45.2. Fonctions de support d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-getnspname.html" title="SPI_getnspname">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_gettypeid </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_getnspname</td></tr></table></div><a id="SPI-SPI-GETRELNAME"></a><div class="titlepage"></div><a id="id-1.8.12.9.10.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_getrelname</span>

<div class="pgContent"><p>SPI_getrelname — retourne le nom de la relation spécifiée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">char * SPI_getrelname(Relation <em class="parameter"><code>rel</code></em>)</pre></div>

## Description { id="id-1.8.12.9.10.5" }

<div class="pgContent"><p>
   <code class="function">SPI_getrelname</code> retourne une copie du nom de la
   relation spécifiée (vous pouvez utiliser <code class="function">pfree</code> pour
   libérer la copie du nom lorsque vous n'en avez plus besoin).
  </p></div>

## Arguments { id="id-1.8.12.9.10.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">Relation <em class="parameter"><code>rel</code></em></code></span></dt><dd><p>
      relation d'entrée
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.9.10.7" }

<div class="pgContent"><p>
   Le nom de la relation spécifiée.
  </p></div>
