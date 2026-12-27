---
title: "SPI_prepare_extended"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_prepare_extended</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-prepare-extended.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-prepare-extended.html">16</a> / <a href="../15/spi-spi-prepare-extended.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-prepare-cursor.html" title="SPI_prepare_cursor">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="45.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-prepare-params.html" title="SPI_prepare_params">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_prepare_cursor </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_prepare_params</td></tr></table></div><a id="SPI-SPI-PREPARE-EXTENDED"></a><div class="titlepage"></div><a id="id-1.8.12.8.10.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_prepare\_extended</span>

<div class="pgContent"><p>SPI_prepare_extended — prépare une instruction, sans l'exécuter tout de suite</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
SPIPlanPtr SPI_prepare_extended(const char * <em class="parameter"><code>command</code></em>,
                                const SPIPrepareOptions * <em class="parameter"><code>options</code></em>)
</pre></div>

## Description { id="id-1.8.12.8.10.5" }

<div class="pgContent"><p>
   <code class="function">SPI_prepare_extended</code> crée et retourne une requête
   préparée pour une commande donnée, mais n'exécute pas la commande.
   Cette fonction est équivalente à <code class="function">SPI_prepare</code>,
   avec en plus le fait que l'appelant peut spécifier des options pour contrôler
   l'analyse (<span class="quote">« <span class="quote">parsing</span> »</span>) des paramètres en référence externes,
   aussi bien que d'autres aspects de l'analyse et de la planification des requêtes.
  </p></div>

## Arguments { id="id-1.8.12.8.10.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>command</code></em></code></span></dt><dd><p>
      Chaîne de la commande
     </p></dd><dt><span class="term"><code class="literal">const SPIPrepareOptions * <em class="parameter"><code>options</code></em></code></span></dt><dd><p>
      Structure contenant les arguments optionnels
     </p></dd></dl></div><p>
   Les codes appelants doivent toujours mettre à zéro la structure
   <em class="parameter"><code>options</code></em> entière, puis remplir les champs souhaités
   avec les valeurs à affecter. Ceci permet d'assurer une compatibilité
   ascendante du code, car tous les champs ajoutés à la structure dans le
   futur seront définis comme étant rétrocompatibles s'ils sont mis à zéro.
   Les champs de <em class="parameter"><code>options</code></em>  actuellement disponibles
   sont :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">ParserSetupHook <em class="parameter"><code>parserSetup</code></em></code></span></dt><dd><p>
      Fonction de configuration de l'analyseur
     </p></dd><dt><span class="term"><code class="literal">void * <em class="parameter"><code>parserSetupArg</code></em></code></span></dt><dd><p>
      Argument passé à <em class="parameter"><code>parserSetup</code></em>
     </p></dd><dt><span class="term"><code class="literal">RawParseMode <em class="parameter"><code>parseMode</code></em></code></span></dt><dd><p>
      Mode pour l'analyse brute ; <code class="literal">RAW_PARSE_DEFAULT</code> (zéro) génère
      le comportement par défaut
     </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>cursorOptions</code></em></code></span></dt><dd><p>
      Masque de bits des options du curseur, sous la forme d'un entier ;
      zéro indique le comportement par défaut
     </p></dd></dl></div></div>

## Valeur retournée { id="id-1.8.12.8.10.7" }

<div class="pgContent"><p>
   <code class="function">SPI_prepare_extended</code> a la même convention de retour que
   <code class="function">SPI_prepare</code>.
  </p></div>
