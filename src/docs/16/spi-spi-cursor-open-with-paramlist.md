<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_cursor_open_with_paramlist</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-cursor-open-with-args.html" title="SPI_cursor_open_with_args" /><link rel="next" href="spi-spi-cursor-parse-open.html" title="SPI_cursor_parse_open" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_cursor_open_with_paramlist</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-cursor-open-with-args.html" title="SPI_cursor_open_with_args">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-cursor-parse-open.html" title="SPI_cursor_parse_open">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_cursor_open_with_args </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_cursor_parse_open</td></tr></table></div><div class="refentry" id="SPI-SPI-CURSOR-OPEN-WITH-PARAMLIST"><div class="titlepage"></div><a id="id-1.8.12.8.21.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_cursor_open_with_paramlist</span></h2><p>SPI_cursor_open_with_paramlist — ouvre un curseur en utilisant les paramètres</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
Portal SPI_cursor_open_with_paramlist(const char *<em class="parameter"><code>name</code></em>,
                                      SPIPlanPtr <em class="parameter"><code>plan</code></em>,
                                      ParamListInfo <em class="parameter"><code>params</code></em>,
                                      bool <em class="parameter"><code>read_only</code></em>)
                    </pre></div><div class="refsect1" id="id-1.8.12.8.21.5"><h2>Description</h2><p>
                     <code class="function">SPI_cursor_open_with_paramlist</code> prépare un curseur (en
                     interne un portail), qui exécutera une requête préparée par
                     <code class="function">SPI_prepare</code>. Cette fonction est équivalente à
                     <code class="function">SPI_cursor_open</code> sauf que les informations sur les
                     valeurs des paramètres passées à la requête sont présentées différemment.
                     La représentation de <code class="literal">ParamListInfo</code> peut être utile pour
                     fournir des valeurs déjà disponibles dans ce format. Elle supporte aussi
                     l'utilisation d'ensemble de paramètres dynamiques via des fonctions
                     spécifiées dans <code class="literal">ParamListInfo</code>.
                    </p><p>
                     Les données passées en paramètre seront copiées dans le portail du curseur
                     et peuvent donc être libérées alors que le curseur existe toujours.
                    </p></div><div class="refsect1" id="id-1.8.12.8.21.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>name</code></em></code></span></dt><dd><p>
                        nom d'un portail ou <code class="symbol">NULL</code> pour que le système en
                        choisisse un lui-même
                       </p></dd><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
                        requête préparée (renvoyée par <code class="function">SPI_prepare</code>)
                       </p></dd><dt><span class="term"><code class="literal">ParamListInfo <em class="parameter"><code>params</code></em></code></span></dt><dd><p>
                        structure de données contenant les types et valeurs de paramètres ;
                        NULL sinon
                       </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>read_only</code></em></code></span></dt><dd><p>
                        <code class="literal">true</code> pour une exécution en lecture seule
                       </p></dd></dl></div></div><div class="refsect1" id="id-1.8.12.8.21.7"><h2>Valeur de retour</h2><p>
                     Pointeur vers le portail contenant le curseur. Notez qu'il n'existe pas de
                     convention pour le retour d'erreur ; toute erreur sera renvoyée via
                     <code class="function">elog</code>.
                    </p></div></div></div></body></html>