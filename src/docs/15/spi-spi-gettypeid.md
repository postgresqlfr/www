---
title: "SPI_gettypeid"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface-support.html">Fonctions de support d'interface</a></span> » <span class="breadcrumb-node">SPI_gettypeid</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-gettypeid.html">18</a> / <a href="../17/spi-spi-gettypeid.html">17</a> / <a href="../16/spi-spi-gettypeid.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-gettype.html" title="SPI_gettype">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface-support.html" title="47.2. Fonctions de support d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-getrelname.html" title="SPI_getrelname">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_gettype </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_getrelname</td></tr></table></div><a id="SPI-SPI-GETTYPEID"></a><div class="titlepage"></div><a id="id-1.8.12.9.9.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_gettypeid</span>

<div class="pgContent"><p>SPI_gettypeid — retourne l'<acronym class="acronym">OID</acronym> de type de donnée de la colonne
                                         spécifiée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">Oid SPI_gettypeid(TupleDesc <em class="parameter"><code>rowdesc</code></em>, int <em class="parameter"><code>colnumber</code></em>)</pre></div>

## Description { id="id-1.8.12.9.9.5" }

<div class="pgContent"><p>
   <code class="function">SPI_gettypeid</code> retourne
   l'<acronym class="acronym">OID</acronym> du type de donnée de la colonne spécifiée.
  </p></div>

## Arguments { id="id-1.8.12.9.9.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">TupleDesc <em class="parameter"><code>rowdesc</code></em></code></span></dt><dd><p>
      description de ligne d'entrée
     </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>colnumber</code></em></code></span></dt><dd><p>
      numéro de colonne (le compte commence à 1)
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.9.9.7" }

<div class="pgContent"><p>
   L'<acronym class="acronym">OID</acronym> du type de donnée de la colonne spécifiée
   ou <code class="symbol">InvalidOid</code> en cas d'erreur. En cas d'erreur,
   <code class="varname">SPI_result</code> est positionnée à
   <code class="symbol">SPI_ERROR_NOATTRIBUTE</code>.
  </p></div>
