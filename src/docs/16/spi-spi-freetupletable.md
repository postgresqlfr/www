---
title: "SPI_freetuptable"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-memory.html">Gestion de la mémoire</a></span> » <span class="breadcrumb-node">SPI_freetuptable</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-freetupletable.html">18</a> / <a href="../17/spi-spi-freetupletable.html">17</a> / <strong>16</strong> / <a href="../15/spi-spi-freetupletable.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-freetuple.html" title="SPI_freetuple">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-memory.html" title="47.3. Gestion de la mémoire">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-freeplan.html" title="SPI_freeplan">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_freetuple </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_freeplan</td></tr></table></div><a id="SPI-SPI-FREETUPLETABLE"></a><div class="titlepage"></div><a id="id-1.8.12.10.13.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_freetuptable</span>

<div class="pgContent"><p>SPI_freetuptable — libère une série de lignes créée par <code class="function">SPI_execute</code> ou une
                                                         fonction semblable</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">void SPI_freetuptable(SPITupleTable * <em class="parameter"><code>tuptable</code></em>)</pre></div>

## Description { id="id-1.8.12.10.13.5" }

<div class="pgContent"><p>
   <code class="function">SPI_freetuptable</code> libère une série de lignes créée
   auparavant par une fonction d'exécution de commandes SPI, tel que
   <code class="function">SPI_execute</code>. Par conséquent, cette fonction est souvent appelée
   avec la variable globale <code class="varname">SPI_tupletable</code> comme
   argument.
  </p><p>
   Cette fonction est utile si une fonction C SPI a besoin d'exécuter
   de multiples commandes et ne veut pas garder les résultats de commandes
   précédentes en mémoire jusqu'à sa fin. Notez que toute série de lignes non
   libérées est libérée quand même lors de <code class="function">SPI_finish</code>.
   De plus, si une sous-transaction est commencée puis annulée lors de l'exécution
   d'une fonction C SPI, SPI libère automatiquement tous les ensembles de lignes
   créés lors de l'exécution de la sous-transaction.
  </p><p>
   À partir de <span class="productname">PostgreSQL</span> 9.3,
   <code class="function">SPI_freetuptable</code> contient la logique de sécurité pour
   protéger contre les demandes dupliquées de suppression à partir du même
   ensemble de lignes. Avec les versions précédentes, les suppressions
   dupliquées auraient amené à des crashs.
  </p></div>

## Arguments { id="id-1.8.12.10.13.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPITupleTable * <em class="parameter"><code>tuptable</code></em></code></span></dt><dd><p>
      pointeur vers la série de lignes à libérer, ou NULL pour ne rien faire
     </p></dd></dl></div></div>
