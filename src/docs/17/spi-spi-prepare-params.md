---
title: "SPI_prepare_params"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_prepare_params</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-prepare-params.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-prepare-params.html">16</a> / <a href="../15/spi-spi-prepare-params.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-prepare-extended.html" title="SPI_prepare_extended">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="45.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-getargcount.html" title="SPI_getargcount">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_prepare_extended </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_getargcount</td></tr></table></div><a id="SPI-SPI-PREPARE-PARAMS"></a><div class="titlepage"></div><a id="id-1.8.12.8.11.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_prepare\_params</span>

<div class="pgContent"><p>SPI_prepare_params — prépare une requête, mais sans l'exécuter</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
SPIPlanPtr SPI_prepare_params(const char * <em class="parameter"><code>command</code></em>,
                              ParserSetupHook <em class="parameter"><code>parserSetup</code></em>,
                              void * <em class="parameter"><code>parserSetupArg</code></em>,
                              int <em class="parameter"><code>cursorOptions</code></em>)
        </pre></div>

## Description { id="id-1.8.12.8.11.5" }

<div class="pgContent"><p>
         <code class="function">SPI_prepare_params</code> crée et renvoie une requête
         préparée
         pour la commande indiquée mais n'exécute pas la commande. Cette fonction
         est équivalente à <code class="function">SPI_prepare_cursor</code> avec en plus le
         fait que l'appelant peut indiquer des fonctions pour contrôler l'analyse
         de références de paramètres externes.
        </p><p>
   Cette fonction est maintenant dépréciée en faveur de
   <code class="function">SPI_prepare_extended</code>.
  </p></div>

## Arguments { id="id-1.8.12.8.11.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>command</code></em></code></span></dt><dd><p>
            chaîne correspondant à la commande
           </p></dd><dt><span class="term"><code class="literal">ParserSetupHook <em class="parameter"><code>parserSetup</code></em></code></span></dt><dd><p>
            fonction de configuration de l'analyseur
           </p></dd><dt><span class="term"><code class="literal">void * <em class="parameter"><code>parserSetupArg</code></em></code></span></dt><dd><p>
            argument passé à <em class="parameter"><code>parserSetup</code></em>
           </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>cursorOptions</code></em></code></span></dt><dd><p>
            masque de bits des options du curseur, sous la forme d'un entier ;
            zéro indique le comportement par défaut
           </p></dd></dl></div></div>

## Code de retour { id="id-1.8.12.8.11.7" }

<div class="pgContent"><p>
         <code class="function">SPI_prepare_params</code> a les mêmes conventions de retour
         que <code class="function">SPI_prepare</code>.
        </p></div>
