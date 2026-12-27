---
title: "SPI_is_cursor_plan"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_is_cursor_plan</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-is-cursor-plan.html">18</a> / <a href="../17/spi-spi-is-cursor-plan.html">17</a> / <strong>16</strong> / <a href="../15/spi-spi-is-cursor-plan.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-getargtypeid.html" title="SPI_getargtypeid">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-execute-plan.html" title="SPI_execute_plan">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_getargtypeid </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_execute_plan</td></tr></table></div><a id="SPI-SPI-IS-CURSOR-PLAN"></a><div class="titlepage"></div><a id="id-1.8.12.8.14.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_is\_cursor\_plan</span>

<div class="pgContent"><p>SPI_is_cursor_plan — renvoie <code class="symbol">true</code> si la requête préparée par
             <code class="function">SPI_prepare</code> peut être utilisé avec
             <code class="function">SPI_cursor_open</code></p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">bool SPI_is_cursor_plan(SPIPlanPtr <em class="parameter"><code>plan</code></em>)</pre></div>

## Description { id="id-1.8.12.8.14.5" }

<div class="pgContent"><p>
      <code class="function">SPI_is_cursor_plan</code> renvoie <code class="symbol">true</code>
      si une requête préparée par <code class="function">SPI_prepare</code> peut être
      passé comme un argument à <code class="function">SPI_cursor_open</code> ou
      <code class="symbol">false</code> si ce n'est pas le cas. Les critères sont que le
      <em class="parameter"><code>plan</code></em> représente une seule commande et que cette
      commande renvoie des lignes à l'appelant ; par l'exemple,
      <code class="command">SELECT</code> est autorisé sauf s'il contient une clause
      <code class="literal">INTO</code> et <code class="command">UPDATE</code> est autorisé seulement
      s'il contient un <code class="literal">RETURNING</code>
    </p></div>

## Arguments { id="id-1.8.12.8.14.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
            requête préparée (renvoyée par <code class="function">SPI_prepare</code>)
          </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.8.14.7" }

<div class="pgContent"><p>
      <code class="symbol">true</code> ou <code class="symbol">false</code> pour indiquer si
      <em class="parameter"><code>plan</code></em> peut produire un curseur ou non, avec
      <code class="varname">SPI_result</code> initialisé à zéro. S'il nest pas
      possible de déterminer la réponse (par exemple, si le
      <em class="parameter"><code>plan</code></em> vaut <code class="symbol">NULL</code> ou est invalide,
      ou s'il est appelé en étant déconnecté de SPI), alors
      <code class="varname">SPI_result</code> est configuré avec un code d'erreur
      convenable et <code class="symbol">false</code> est renvoyé.
    </p></div>
