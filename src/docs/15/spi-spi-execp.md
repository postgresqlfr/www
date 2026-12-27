---
title: "SPI_execp"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_execp</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-execp.html">18</a> / <a href="../17/spi-spi-execp.html">17</a> / <a href="../16/spi-spi-execp.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-execute-plan-with-paramlist.html" title="SPI_execute_plan_with_paramlist">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-cursor-open.html" title="SPI_cursor_open">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_execute_plan_with_paramlist </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_cursor_open</td></tr></table></div><a id="SPI-SPI-EXECP"></a><div class="titlepage"></div><a id="id-1.8.12.8.18.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_execp</span>

<div class="pgContent"><p>SPI_execp — exécute une requête en mode lecture/écriture</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">int SPI_execp(SPIPlanPtr <em class="parameter"><code>plan</code></em>, Datum * <em class="parameter"><code>values</code></em>, const char * <em class="parameter"><code>nulls</code></em>, long <em class="parameter"><code>count</code></em>)</pre></div>

## Description { id="id-1.8.12.8.18.5" }

<div class="pgContent"><p>
      <code class="function">SPI_execp</code> est identique à
      <code class="function">SPI_execute_plan</code> mais le paramètre
      <em class="parameter"><code>read_only</code></em> de ce dernier vaut toujours
      <code class="literal">false</code>.
  </p></div>

## Arguments { id="id-1.8.12.8.18.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
          requête préparée (renvoyée par <code class="function">SPI_prepare</code>)
        </p></dd><dt><span class="term"><code class="literal">Datum * <em class="parameter"><code>values</code></em></code></span></dt><dd><p>
          Un tableau des vraies valeurs de paramètre. Doit avoir la même
          longueur que le nombre d'arguments de la requête.
        </p></dd><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>nulls</code></em></code></span></dt><dd><p>
          Un tableau décrivant les paramètres NULL. Doit avoir la même
          longueur que le nombre d'arguments de la requête.
        </p><p>
      Si <em class="parameter"><code>nulls</code></em> vaut <code class="symbol">NULL</code>, alors
      <code class="function">SPI_executep</code> suppose qu'aucun paramètre
      n'est NULL. Dans le cas contraire, chaque entrée du tableau
      <em class="parameter"><code>nulls</code></em> doit valoir <code class="literal">' '</code> si
      le paramètre correspondant est non NULL et <code class="literal">'n'</code> si le
      paramètre correspondant est NULL (dans ce dernier cas, la valeur réelle
      de l'entrée <em class="parameter"><code>values</code></em> correspondante n'a pas
      d'importance). Notez que <em class="parameter"><code>nulls</code></em> n'est pas une chaîne
      de texte. C'est un tableau et, de ce fait, il n'a pas besoin d'un
      caractère de fin <code class="literal">'\0'</code>.
        </p></dd><dt><span class="term"><code class="literal">long <em class="parameter"><code>count</code></em></code></span></dt><dd><p>
          nombre maximum de lignes à renvoyer ou <code class="literal">0</code> pour aucune
          ligne à renvoyer
        </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.8.18.7" }

<div class="pgContent"><p>
    Voir <code class="function">SPI_execute_plan</code>.
  </p><p>
    <code class="varname">SPI_processed</code> et <code class="varname">SPI_tuptable</code> sont
    initialisés comme dans <code class="function">SPI_execute</code> en cas de succès.
  </p></div>
