---
title: "SPI_unregister_relation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_unregister_relation</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-unregister-relation.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-unregister-relation.html">16</a> / <a href="../15/spi-spi-unregister-relation.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-register-relation.html" title="SPI_register_relation">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="45.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-register-trigger-data.html" title="SPI_register_trigger_data">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_register_relation </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_register_trigger_data</td></tr></table></div><a id="SPI-SPI-UNREGISTER-RELATION"></a><div class="titlepage"></div><a id="id-1.8.12.8.32.1" class="indexterm"></a><a id="id-1.8.12.8.32.2" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_unregister\_relation</span>

<div class="pgContent"><p>SPI_unregister_relation — supprime une relation nommée éphémère du registre</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
int SPI_unregister_relation(const char * <em class="parameter"><code>name</code></em>)
                              </pre></div>

## Description { id="id-1.8.12.8.32.6" }

<div class="pgContent"><p>
                               <code class="function">SPI_unregister_relation</code> supprime une relation nommée
                               éphémère du registre pour la connexion courante
                              </p></div>

## Arguments { id="id-1.8.12.8.32.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>name</code></em></code></span></dt><dd><p>
                                  le nom de l'entrée du registre de la relation
                                 </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.8.32.8" }

<div class="pgContent"><p>
                               Si l'exécution de la commande a été réussie, alors la valeur (non négative)
                               suivante sera retournée :

                               </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_OK_REL_UNREGISTER</code></span></dt><dd><p>
                                   si le tuplestore a été correctement supprimé du registre
                                  </p></dd></dl></div><p>
                              </p><p>
                               En cas d'erreur, une valeur négative sera retournée, parmi :

                               </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_ERROR_ARGUMENT</code></span></dt><dd><p>
                                   si <em class="parameter"><code>name</code></em> est <code class="symbol">NULL</code>
                                  </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_UNCONNECTED</code></span></dt><dd><p>
                                   si appelé par une fonction C non connectée
                                  </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_REL_NOT_FOUND</code></span></dt><dd><p>
                                   si <em class="parameter"><code>name</code></em> est absent du registre pour la connexion
                                   courante
                                  </p></dd></dl></div><p>
                              </p></div>
