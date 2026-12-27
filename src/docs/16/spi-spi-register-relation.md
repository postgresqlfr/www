---
title: "SPI_register_relation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_register_relation</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-register-relation.html">18</a> / <a href="../17/spi-spi-register-relation.html">17</a> / <strong>16</strong> / <a href="../15/spi-spi-register-relation.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-saveplan.html" title="SPI_saveplan">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-unregister-relation.html" title="SPI_unregister_relation">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_saveplan </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_unregister_relation</td></tr></table></div><a id="SPI-SPI-REGISTER-RELATION"></a><div class="titlepage"></div><a id="id-1.8.12.8.31.1" class="indexterm"></a><a id="id-1.8.12.8.31.2" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_register\_relation</span>

<div class="pgContent"><p>SPI_register_relation — rend une relation nommée éphémère disponible par son nom dans les requêtes SPI</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
int SPI_register_relation(EphemeralNamedRelation <em class="parameter"><code>enr</code></em>)
                              </pre></div>

## Description { id="id-1.8.12.8.31.6" }

<div class="pgContent"><p>
                               <code class="function">SPI_register_relation</code> rends une relation nommée éphémère
                               - tout comme son information associée - disponible aux requêtes
                               planifiées et exécutées par la connexion SPI en cours.
                              </p></div>

## Arguments { id="id-1.8.12.8.31.7" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">EphemeralNamedRelation <em class="parameter"><code>enr</code></em></code></span></dt><dd><p>
                                  l'entrée du registre de la relation nommée éphémère
                                 </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.8.31.8" }

<div class="pgContent"><p>
                               Si l'exécution de la commande a réussi, alors la valeur (non négative)
                               suivante sera retournée :
                               </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_OK_REL_REGISTER</code></span></dt><dd><p>
                                   si la relation a bien été enregistrée avec succès par son nom
                                  </p></dd></dl></div><p>
                              </p><p>
                               En cas d'erreur, une des valeurs négatives suivantes sera retournée :

                               </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_ERROR_ARGUMENT</code></span></dt><dd><p>
                                   si <em class="parameter"><code>enr</code></em> est <code class="symbol">NULL</code> ou si son champ
                                   <code class="varname">name</code> est <code class="symbol">NULL</code>
                                  </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_UNCONNECTED</code></span></dt><dd><p>
                                   en cas d'appel par une fonction C non connectée
                                  </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_REL_DUPLICATE</code></span></dt><dd><p>
                                   si le nom spécifié dans le champ <code class="varname">name</code> de
                                   <em class="parameter"><code>enr</code></em> est déjà enregistré pour cette connexion
                                  </p></dd></dl></div><p>
                              </p></div>
