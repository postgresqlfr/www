---
title: "SPI_execute_plan"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_execute_plan</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-execute-plan.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-execute-plan.html">16</a> / <a href="../15/spi-spi-execute-plan.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-is-cursor-plan.html" title="SPI_is_cursor_plan">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="45.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-execute-plan-extended.html" title="SPI_execute_plan_extended">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_is_cursor_plan </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_execute_plan_extended</td></tr></table></div><a id="SPI-SPI-EXECUTE-PLAN"></a><div class="titlepage"></div><a id="id-1.8.12.8.15.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_execute\_plan</span>

<div class="pgContent"><p>SPI_execute_plan — exécute une requête préparée par
               <code class="function">SPI_prepare</code></p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">int SPI_execute_plan(SPIPlanPtr <em class="parameter"><code>plan</code></em>, Datum * <em class="parameter"><code>values</code></em>, const char * <em class="parameter"><code>nulls</code></em>, bool <em class="parameter"><code>read_only</code></em>, long <em class="parameter"><code>count</code></em>)</pre></div>

## Description { id="id-1.8.12.8.15.5" }

<div class="pgContent"><p>
      <code class="function">SPI_execute_plan</code> exécute une requête préparée par
      <code class="function">SPI_prepare</code> ou une fonction du même type.
      <em class="parameter"><code>read_only</code></em> et
      <em class="parameter"><code>count</code></em> ont la même interprétation que dans
      <code class="function">SPI_execute</code>.
    </p></div>

## Arguments { id="id-1.8.12.8.15.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
      requête préparée (retournée par <code class="function">SPI_prepare</code>)
     </p></dd><dt><span class="term"><code class="literal">Datum *<em class="parameter"><code>values</code></em></code></span></dt><dd><p>
      Un tableau des vraies valeurs des paramètres. Doit avoir la même longueur
      que le nombre d'arguments de la requête.
     </p></dd><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>nulls</code></em></code></span></dt><dd><p>
      Un tableau décrivant les paramètres nuls. Doit avoir la même longueur que
      le nombre d'arguments de la requête.
     </p><p>
      Si <em class="parameter"><code>nulls</code></em> vaut <code class="symbol">NULL</code>, alors
      <code class="function">SPI_execute_plan</code> suppose qu'aucun paramètre
      n'est NULL. Dans le cas contraire, chaque entrée du tableau
      <em class="parameter"><code>nulls</code></em> doit valoir <code class="literal">' '</code> si
      le paramètre correspondant est non NULL et <code class="literal">'n'</code> si le
      paramètre correspondant est NULL (dans ce dernier cas, la valeur réelle
      de l'entrée <em class="parameter"><code>values</code></em> correspondante n'a pas
      d'importance). Notez que <em class="parameter"><code>nulls</code></em> n'est pas une chaîne
      de texte. C'est un tableau et, de ce fait, il n'a pas besoin d'un
      caractère de fin <code class="literal">'\0'</code>.
     </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>read_only</code></em></code></span></dt><dd><p>
      <code class="literal">true</code> pour une exécution en lecture seule
     </p></dd><dt><span class="term"><code class="literal">long <em class="parameter"><code>count</code></em></code></span></dt><dd><p>
      nombre maximum de lignes à renvoyer ou <code class="literal">0</code> pour aucune
      ligne à renvoyer
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.8.15.7" }

<div class="pgContent"><p>
   La valeur de retour est la même que pour <code class="function">SPI_execute</code>
   avec les résultats d'erreurs (négatif) possibles :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_ERROR_ARGUMENT</code></span></dt><dd><p>
       si <em class="parameter"><code>plan</code></em> est <code class="symbol">NULL</code> ou invalide
       ou <em class="parameter"><code>count</code></em> est inférieur à 0
      </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_PARAM</code></span></dt><dd><p>
       si <em class="parameter"><code>values</code></em> est <code class="symbol">NULL</code> et
       <em class="parameter"><code>plan</code></em> est préparé avec des paramètres
      </p></dd></dl></div><p>
  </p><p>
   <code class="varname">SPI_processed</code> et
   <code class="varname">SPI_tuptable</code> sont positionnés comme dans
   <code class="function">SPI_execute</code> en cas de réussite.
  </p></div>
