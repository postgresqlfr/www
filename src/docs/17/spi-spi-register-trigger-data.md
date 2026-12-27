---
title: "SPI_register_trigger_data"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_register_trigger_data</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-register-trigger-data.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-register-trigger-data.html">16</a> / <a href="../15/spi-spi-register-trigger-data.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-unregister-relation.html" title="SPI_unregister_relation">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="45.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-interface-support.html" title="45.2. Fonctions de support d'interface">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_unregister_relation </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 45.2. Fonctions de support d'interface</td></tr></table></div><a id="SPI-SPI-REGISTER-TRIGGER-DATA"></a><div class="titlepage"></div><a id="id-1.8.12.8.33.1" class="indexterm"></a><a id="id-1.8.12.8.33.2" class="indexterm"></a><a id="id-1.8.12.8.33.3" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_register\_trigger\_data</span>

<div class="pgContent"><p>SPI_register_trigger_data — rends les données de triggers disponibles dans les requêtes SPI</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
int SPI_register_trigger_data(TriggerData *<em class="parameter"><code>tdata</code></em>)
                              </pre></div>

## Description { id="id-1.8.12.8.33.7" }

<div class="pgContent"><p>
                               Avec <code class="function">SPI_register_trigger_data</code>, toutes les relations
                               éphémères capturées par un trigger sont disponibles pour les requêtes
                               planifiées et exécutées par la connexion SPI courante. Actuellement, cela
                               concerne les tables de transition capturées par un trigger <code class="literal">AFTER</code>
                               défini avec une clause <code class="literal">REFERENCING OLD/NEW TABLE AS</code> ...
                               Cette fonction doit être appelée par une fonction PL de gestion de trigger
                               après connexion.
                              </p></div>

## Arguments { id="id-1.8.12.8.33.8" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">TriggerData *<em class="parameter"><code>tdata</code></em></code></span></dt><dd><p>
                                  L'objet <code class="structname">TriggerData</code> passé à une fonction de
                                  gestion de trigger en tant que <code class="literal">fcinfo-&gt;context</code>
                                 </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.8.33.9" }

<div class="pgContent"><p>
                               Si l'exécution de la commande est réussie, alors la valeur (non négative)
                               suivante sera retournée :

                               </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_OK_TD_REGISTER</code></span></dt><dd><p>
                                   si les données capturées par le trigger (s'il y en a) ont été
                                   correctement enregistrées
                                  </p></dd></dl></div><p>
                              </p><p>
                               En cas d'erreur, une valeur négative sera retournée, parmi :

                               </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_ERROR_ARGUMENT</code></span></dt><dd><p>
                                   si <em class="parameter"><code>tdata</code></em> est <code class="symbol">NULL</code>
                                  </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_UNCONNECTED</code></span></dt><dd><p>
                                   si appelé par une fonction C non connectée
                                  </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_REL_DUPLICATE</code></span></dt><dd><p>
                                   si le nom d'une relation éphémère de données de trigger est déjà
                                   enregistré pour cette connexion
                                  </p></dd></dl></div><p>
                              </p></div>
