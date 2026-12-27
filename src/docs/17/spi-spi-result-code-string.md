---
title: "SPI_result_code_string"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface-support.html">Fonctions de support d'interface</a></span> » <span class="breadcrumb-node">SPI_result_code_string</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-result-code-string.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-result-code-string.html">16</a> / <a href="../15/spi-spi-result-code-string.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-getnspname.html" title="SPI_getnspname">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface-support.html" title="45.2. Fonctions de support d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-memory.html" title="45.3. Gestion de la mémoire">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_getnspname </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 45.3. Gestion de la mémoire</td></tr></table></div><a id="SPI-SPI-RESULT-CODE-STRING"></a><div class="titlepage"></div><a id="id-1.8.12.9.12.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_result\_code\_string</span>

<div class="pgContent"><p>SPI_result_code_string — renvoie un code d'erreur sous la forme d'une chaîne de caractères</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
const char * SPI_result_code_string(int <em class="parameter"><code>code</code></em>);
                                          </pre></div>

## Description { id="id-1.8.12.9.12.5" }

<div class="pgContent"><p>
                                           <code class="function">SPI_result_code_string</code> renvoie une chaîne contenant la
                                           représentation du code résultat renvoyé par différentes fonctions ou
                                           procédures SPI dans <code class="varname">SPI_result</code>.
                                          </p></div>

## Arguments { id="id-1.8.12.9.12.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">int <em class="parameter"><code>code</code></em></code></span></dt><dd><p>
                                              code résultat
                                             </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.9.12.7" }

<div class="pgContent"><p>
                                           Une chaîne représentant le code résultat.
                                          </p></div>
