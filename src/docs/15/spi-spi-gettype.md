---
title: "SPI_gettype"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface-support.html">Fonctions de support d'interface</a></span> » <span class="breadcrumb-node">SPI_gettype</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-gettype.html">18</a> / <a href="../17/spi-spi-gettype.html">17</a> / <a href="../16/spi-spi-gettype.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-getbinval.html" title="SPI_getbinval">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface-support.html" title="47.2. Fonctions de support d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-gettypeid.html" title="SPI_gettypeid">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_getbinval </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_gettypeid</td></tr></table></div><a id="SPI-SPI-GETTYPE"></a><div class="titlepage"></div><a id="id-1.8.12.9.8.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_gettype</span>

<div class="pgContent"><p>SPI_gettype — retourne le nom du type de donnée de la colonne
                                       spécifiée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">char * SPI_gettype(TupleDesc <em class="parameter"><code>rowdesc</code></em>, int <em class="parameter"><code>colnumber</code></em>)</pre></div>

## Description { id="id-1.8.12.9.8.5" }

<div class="pgContent"><p>
   <code class="function">SPI_gettype</code> retourne une copie du nom du type de donnée de la
   colonne spécifiée (vous pouvez utiliser <code class="function">pfree</code> pour
   libérer la copie du nom lorsque vous n'en avez plus besoin).
  </p></div>

## Arguments { id="id-1.8.12.9.8.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">TupleDesc <em class="parameter"><code>rowdesc</code></em></code></span></dt><dd><p>
      description de ligne d'entrée
     </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>colnumber</code></em></code></span></dt><dd><p>
      numéro de colonne (le compte commence à 1)
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.9.8.7" }

<div class="pgContent"><p>
   Le nom de type de donnée de la colonne spécifiée ou
   <code class="symbol">NULL</code> en cas d'erreur.  <code class="varname">SPI_result</code> est
   positionnée à <code class="symbol">SPI_ERROR_NOATTRIBUTE</code> en cas d'erreur.
  </p></div>
