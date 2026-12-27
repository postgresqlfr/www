---
title: "SPI_keepplan"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_keepplan</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-keepplan.html">18</a> / <a href="../17/spi-spi-keepplan.html">17</a> / <a href="../16/spi-spi-keepplan.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-cursor-close.html" title="SPI_cursor_close">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-saveplan.html" title="SPI_saveplan">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_cursor_close </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_saveplan</td></tr></table></div><a id="SPI-SPI-KEEPPLAN"></a><div class="titlepage"></div><a id="id-1.8.12.8.29.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_keepplan</span>

<div class="pgContent"><p>SPI_keepplan — sauvegarde une instruction préparée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
int SPI_keepplan(SPIPlanPtr <em class="parameter"><code>plan</code></em>)
                            </pre></div>

## Description { id="id-1.8.12.8.29.5" }

<div class="pgContent"><p>
                             <code class="function">SPI_keepplan</code> sauvegarde une instruction passée (préparée
                             par <code class="function">SPI_prepare</code>) pour qu'elle ne soit pas libérée par
                             <code class="function">SPI_finish</code> ou par le gestionnaire des transactions.
                             Cela vous donne la possibilité de réutiliser les instructions préparées dans
                             les prochains appels à votre fonction C dans la session courante.
                            </p></div>

## Arguments { id="id-1.8.12.8.29.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
                                l'instruction préparée à sauvegarder
                               </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.8.29.7" }

<div class="pgContent"><p>
                             0 en cas de succès ;
                             <code class="symbol">SPI_ERROR_ARGUMENT</code> si <em class="parameter"><code>plan</code></em>
                             vaut <code class="symbol">NULL</code> ou est invalide
                            </p></div>

## Notes { id="id-1.8.12.8.29.8" }

<div class="pgContent"><p>
                             L'instruction passée est relocalisée dans un stockage permanent par
                             l'ajustement de pointeur (pas de copie de données requise). Si vous souhaitez
                             la supprimer plus tard, utilisez <code class="function">SPI_freeplan</code>.
                            </p></div>
