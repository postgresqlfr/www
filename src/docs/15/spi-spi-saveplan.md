---
title: "SPI_saveplan"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_saveplan</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-saveplan.html">18</a> / <a href="../17/spi-spi-saveplan.html">17</a> / <a href="../16/spi-spi-saveplan.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-keepplan.html" title="SPI_keepplan">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-register-relation.html" title="SPI_register_relation">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_keepplan </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_register_relation</td></tr></table></div><a id="SPI-SPI-SAVEPLAN"></a><div class="titlepage"></div><a id="id-1.8.12.8.30.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_saveplan</span>

<div class="pgContent"><p>SPI_saveplan — sauvegarde une requête préparée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">SPIPlanPtr SPI_saveplan(SPIPlanPtr <em class="parameter"><code>plan</code></em>)</pre></div>

## Description { id="id-1.8.12.8.30.5" }

<div class="pgContent"><p>
   <code class="function">SPI_saveplan</code> copie une instruction passée (préparée par
   <code class="function">SPI_prepare</code>) en mémoire qui ne serait pas libérée par
   <code class="function">SPI_finish</code> ou par le gestionnaire de transactions, et
   renvoie un pointeur vers l'instruction copiée. Cela vous donne la possibilité
   de réutiliser des instructions préparées dans les appels suivants de votre
   fonction C dans la session courante.
  </p></div>

## Arguments { id="id-1.8.12.8.30.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
      la requête préparée à sauvegarder
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.8.30.7" }

<div class="pgContent"><p>
   Pointeur vers la requête copiée ; <code class="symbol">NULL</code> en cas d'échec.
   En cas d'erreur, <code class="varname">SPI_result</code> est positionnée comme
   suit :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_ERROR_ARGUMENT</code></span></dt><dd><p>
       si <em class="parameter"><code>plan</code></em> est <code class="symbol">NULL</code> ou invalide
      </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_UNCONNECTED</code></span></dt><dd><p>
       si appelé d'une fonction C non connectée
      </p></dd></dl></div><p>
  </p></div>

## Notes { id="id-1.8.12.8.30.8" }

<div class="pgContent"><p>
   La requête passée n'est pas libérée, donc vous pouvez souhaiter exécuter
   <code class="function">SPI_freeplan</code> sur ce dernier pour éviter des pertes
   mémoire jusqu'à <code class="function">SPI_finish</code>.
  </p><p>
   Dans la plupart des cas, <code class="function">SPI_keepplan</code> est préférée à
   cette fonction car elle accomplit largement le même résultat sans avoir
   besoin de copier physiquement la structure de données des instructions
   préparées.
  </p></div>
