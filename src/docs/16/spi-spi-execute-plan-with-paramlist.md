---
title: "SPI_execute_plan_with_paramlist"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_execute_plan_with_paramlist</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-execute-plan-with-paramlist.html">18</a> / <a href="../17/spi-spi-execute-plan-with-paramlist.html">17</a> / <strong>16</strong> / <a href="../15/spi-spi-execute-plan-with-paramlist.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-execute-plan-extended.html" title="SPI_execute_plan_extended">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-execp.html" title="SPI_execp">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_execute_plan_extended </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_execp</td></tr></table></div><a id="SPI-SPI-EXECUTE-PLAN-WITH-PARAMLIST"></a><div class="titlepage"></div><a id="id-1.8.12.8.17.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_execute\_plan\_with\_paramlist</span>

<div class="pgContent"><p>SPI_execute_plan_with_paramlist — exécute une requête préparée par <code class="function">SPI_prepare</code></p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
int SPI_execute_plan_with_paramlist(SPIPlanPtr <em class="parameter"><code>plan</code></em>,
                                    ParamListInfo <em class="parameter"><code>params</code></em>,
                                    bool <em class="parameter"><code>read_only</code></em>,
                                    long <em class="parameter"><code>count</code></em>)
                </pre></div>

## Description { id="id-1.8.12.8.17.5" }

<div class="pgContent"><p>
                 <code class="function">SPI_execute_plan_with_paramlist</code> exécute une requête
                 préparée par <code class="function">SPI_prepare</code>. Cette fonction est
                 l'équivalent de <code class="function">SPI_execute_plan</code>, sauf que les
                 informations sur les valeurs des paramètres à passer à la requête sont
                 présentées différemment. La représentation <code class="literal">ParamListInfo</code>
                 peut être utilisée pour passer des valeurs qui sont déjà disponibles dans ce
                 format. Elle supporte aussi l'utilisation d'ensemble de paramètres
                 dynamiques indiqués via des fonctions dans <code class="literal">ParamListInfo</code>.
                </p><p>
   This function is now deprecated in favor
   of <code class="function">SPI_execute_plan_extended</code>.
  </p></div>

## Arguments { id="id-1.8.12.8.17.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
                    requête préparée (renvoyée par <code class="function">SPI_prepare</code>)
                   </p></dd><dt><span class="term"><code class="literal">ParamListInfo <em class="parameter"><code>params</code></em></code></span></dt><dd><p>
                    structure de données contenant les types et valeurs de paramètres ;
                    NULL si aucune structure
                   </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>read_only</code></em></code></span></dt><dd><p>
                    <code class="literal">true</code> pour une exécution en lecture seule
                   </p></dd><dt><span class="term"><code class="literal">long <em class="parameter"><code>count</code></em></code></span></dt><dd><p>
                    nombre maximum de lignes à renvoyer ou <code class="literal">0</code> pour aucune
                    ligne à renvoyer
                   </p></dd></dl></div></div>

## Code de retour { id="id-1.8.12.8.17.7" }

<div class="pgContent"><p>
                 La valeur de retour est identique à celle de <code class="function">SPI_execute_plan</code>.
                </p><p>
                 <code class="varname">SPI_processed</code> et <code class="varname">SPI_tuptable</code> sont
                 initialisés de la même façon que pour <code class="function">SPI_execute_plan</code>
                 en cas de réussite.
                </p></div>
