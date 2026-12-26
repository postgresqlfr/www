<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_execute_plan_with_paramlist</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-execute-plan-extended.html" title="SPI_execute_plan_extended" /><link rel="next" href="spi-spi-execp.html" title="SPI_execp" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_execute_plan_with_paramlist</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-execute-plan-extended.html" title="SPI_execute_plan_extended">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-execp.html" title="SPI_execp">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_execute_plan_extended </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_execp</td></tr></table></div><div class="refentry" id="SPI-SPI-EXECUTE-PLAN-WITH-PARAMLIST"><div class="titlepage"></div><a id="id-1.8.12.8.17.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_execute_plan_with_paramlist</span></h2><p>SPI_execute_plan_with_paramlist — exécute une requête préparée par <code class="function">SPI_prepare</code></p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
int SPI_execute_plan_with_paramlist(SPIPlanPtr <em class="parameter"><code>plan</code></em>,
                                    ParamListInfo <em class="parameter"><code>params</code></em>,
                                    bool <em class="parameter"><code>read_only</code></em>,
                                    long <em class="parameter"><code>count</code></em>)
                </pre></div><div class="refsect1" id="id-1.8.12.8.17.5"><h2>Description</h2><p>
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
  </p></div><div class="refsect1" id="id-1.8.12.8.17.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
                    requête préparée (renvoyée par <code class="function">SPI_prepare</code>)
                   </p></dd><dt><span class="term"><code class="literal">ParamListInfo <em class="parameter"><code>params</code></em></code></span></dt><dd><p>
                    structure de données contenant les types et valeurs de paramètres ;
                    NULL si aucune structure
                   </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>read_only</code></em></code></span></dt><dd><p>
                    <code class="literal">true</code> pour une exécution en lecture seule
                   </p></dd><dt><span class="term"><code class="literal">long <em class="parameter"><code>count</code></em></code></span></dt><dd><p>
                    nombre maximum de lignes à renvoyer ou <code class="literal">0</code> pour aucune
                    ligne à renvoyer
                   </p></dd></dl></div></div><div class="refsect1" id="id-1.8.12.8.17.7"><h2>Code de retour</h2><p>
                 La valeur de retour est identique à celle de <code class="function">SPI_execute_plan</code>.
                </p><p>
                 <code class="varname">SPI_processed</code> et <code class="varname">SPI_tuptable</code> sont
                 initialisés de la même façon que pour <code class="function">SPI_execute_plan</code>
                 en cas de réussite.
                </p></div></div></div></body></html>