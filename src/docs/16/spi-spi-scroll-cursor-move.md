<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_scroll_cursor_move</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-scroll-cursor-fetch.html" title="SPI_scroll_cursor_fetch" /><link rel="next" href="spi-spi-cursor-close.html" title="SPI_cursor_close" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_scroll_cursor_move</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-scroll-cursor-fetch.html" title="SPI_scroll_cursor_fetch">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-cursor-close.html" title="SPI_cursor_close">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_scroll_cursor_fetch </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_cursor_close</td></tr></table></div><div class="refentry" id="SPI-SPI-SCROLL-CURSOR-MOVE"><div class="titlepage"></div><a id="id-1.8.12.8.27.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_scroll_cursor_move</span></h2><p>SPI_scroll_cursor_move — déplacer un curseur</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
void SPI_scroll_cursor_move(Portal <em class="parameter"><code>portal</code></em>, FetchDirection <em class="parameter"><code>direction</code></em>, long <em class="parameter"><code>count</code></em>)
                          </pre></div><div class="refsect1" id="id-1.8.12.8.27.5"><h2>Description</h2><p>
                           <code class="function">SPI_scroll_cursor_move</code> ignore un certain nombre de
                           lignes dans un curseur. C'est l'équivalent de la commande SQL
                           <code class="command">MOVE</code>.
                          </p></div><div class="refsect1" id="id-1.8.12.8.27.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">Portal <em class="parameter"><code>portal</code></em></code></span></dt><dd><p>
                              portail contenant le curseur
                             </p></dd><dt><span class="term"><code class="literal">FetchDirection <em class="parameter"><code>direction</code></em></code></span></dt><dd><p>
                              un parmi <code class="symbol">FETCH_FORWARD</code>,
                              <code class="symbol">FETCH_BACKWARD</code>,
                              <code class="symbol">FETCH_ABSOLUTE</code> et
                              <code class="symbol">FETCH_RELATIVE</code>
                             </p></dd><dt><span class="term"><code class="literal">long <em class="parameter"><code>count</code></em></code></span></dt><dd><p>
                              nombre de lignes à déplacer pour <code class="symbol">FETCH_FORWARD</code> ou
                              <code class="symbol">FETCH_BACKWARD</code> ; nombre de lignes absolu à déplacer
                              pour <code class="symbol">FETCH_ABSOLUTE</code> ; ou nombre de lignes relatif
                              à déplacer pour <code class="symbol">FETCH_RELATIVE</code>
                             </p></dd></dl></div></div><div class="refsect1" id="id-1.8.12.8.27.7"><h2>Valeur de retour</h2><p>
                           <code class="varname">SPI_processed</code> est configuré comme
                           <code class="function">SPI_execute</code> en cas de succès.
                           <code class="varname">SPI_tuptable</code> est configuré à <code class="symbol">NULL</code> car
                           aucune ligne n'est renvoyée par cette fonction.
                          </p></div><div class="refsect1" id="id-1.8.12.8.27.8"><h2>Notes</h2><p>
                           Voir la commande SQL <a class="xref" href="sql-fetch.html" title="FETCH"><span class="refentrytitle">FETCH</span></a>
                           pour des détails sur l'interprétation des paramètres
                           <em class="parameter"><code>direction</code></em> et <em class="parameter"><code>count</code></em>.
                          </p><p>
                           Les valeurs de direction autres que <code class="symbol">FETCH_FORWARD</code> peuvent
                           échouer si le plan du curseur n'a pas été créé avec l'option
                           <code class="symbol">CURSOR_OPT_SCROLL</code>.
                          </p></div></div></div></body></html>