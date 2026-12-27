---
title: "SPI_cursor_find"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_cursor_find</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-cursor-find.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-cursor-find.html">16</a> / <a href="../15/spi-spi-cursor-find.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-cursor-parse-open.html" title="SPI_cursor_parse_open">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="45.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-cursor-fetch.html" title="SPI_cursor_fetch">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_cursor_parse_open </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_cursor_fetch</td></tr></table></div><a id="SPI-SPI-CURSOR-FIND"></a><div class="titlepage"></div><a id="id-1.8.12.8.23.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_cursor\_find</span>

<div class="pgContent"><p>SPI_cursor_find — recherche un curseur existant par nom</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">Portal SPI_cursor_find(const char * <em class="parameter"><code>name</code></em>)</pre></div>

## Description { id="id-1.8.12.8.23.5" }

<div class="pgContent"><p>
   <code class="function">SPI_cursor_find</code> recherche un portail par nom.
   Ceci est principalement utile pour résoudre un nom de curseur renvoyé
   en tant que texte par une autre fonction.
  </p></div>

## Arguments { id="id-1.8.12.8.23.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>name</code></em></code></span></dt><dd><p>
      nom du portail
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.8.23.7" }

<div class="pgContent"><p>
   Pointeur vers le portail portant le nom spécifié ou
   <code class="symbol">NULL</code> si aucun n'a été trouvé
  </p></div>

## Notes { id="id-1.8.12.8.23.8" }

<div class="pgContent"><p>
   Attention, cette fonction peut renvoyer un objet <code class="type">Portal</code> qui
   n'a pas de propriétés identiques aux curseurs ; par exemple, elle
   pourrait ne pas renvoyer de lignes. Si vous lui passez simplement un
   pointeur <code class="type">Portal</code> vers d'autres fonctions SPI, elles peuvent
   se défendre de tels cas mais une attention est nécessaire lors d'une
   inspection directe du <code class="type">Portal</code>.
  </p></div>
