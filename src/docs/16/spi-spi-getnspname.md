---
title: "SPI_getnspname"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface-support.html">Fonctions de support d'interface</a></span> » <span class="breadcrumb-node">SPI_getnspname</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-getnspname.html">18</a> / <a href="../17/spi-spi-getnspname.html">17</a> / <strong>16</strong> / <a href="../15/spi-spi-getnspname.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-getrelname.html" title="SPI_getrelname">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface-support.html" title="47.2. Fonctions de support d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-result-code-string.html" title="SPI_result_code_string">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_getrelname </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_result_code_string</td></tr></table></div><a id="SPI-SPI-GETNSPNAME"></a><div class="titlepage"></div><a id="id-1.8.12.9.11.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_getnspname</span>

<div class="pgContent"><p>SPI_getnspname — renvoie l'espace de noms de la relation spécifiée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">char * SPI_getnspname(Relation <em class="parameter"><code>rel</code></em>)</pre></div>

## Description { id="id-1.8.12.9.11.5" }

<div class="pgContent"><p>
   <code class="function">SPI_getnspname</code> renvoie une copie du nom de l'espace de
   nom auquel appartient la <code class="structname">Relation</code> spécifiée. Ceci
   est équivalent au schéma de la relation. Vous devriez libérer
   (<code class="function">pfree</code>) la valeur de retour de cette fonction lorsque
   vous en avez fini avec elle.
  </p></div>

## Arguments { id="id-1.8.12.9.11.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">Relation <em class="parameter"><code>rel</code></em></code></span></dt><dd><p>
      relation en entrée
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.9.11.7" }

<div class="pgContent"><p>
   Le nom de l'espace de noms de la relation spécifiée.
  </p></div>
