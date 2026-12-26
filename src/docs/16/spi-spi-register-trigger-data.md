<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_register_trigger_data</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-unregister-relation.html" title="SPI_unregister_relation" /><link rel="next" href="spi-interface-support.html" title="47.2. Fonctions de support d'interface" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_register_trigger_data</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-unregister-relation.html" title="SPI_unregister_relation">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-interface-support.html" title="47.2. Fonctions de support d'interface">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_unregister_relation </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 47.2. Fonctions de support d'interface</td></tr></table></div><div class="refentry" id="SPI-SPI-REGISTER-TRIGGER-DATA"><div class="titlepage"></div><a id="id-1.8.12.8.33.1" class="indexterm"></a><a id="id-1.8.12.8.33.2" class="indexterm"></a><a id="id-1.8.12.8.33.3" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_register_trigger_data</span></h2><p>SPI_register_trigger_data — rends les données de triggers disponibles dans les requêtes SPI</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
int SPI_register_trigger_data(TriggerData *<em class="parameter"><code>tdata</code></em>)
                              </pre></div><div class="refsect1" id="id-1.8.12.8.33.7"><h2>Description</h2><p>
                               Avec <code class="function">SPI_register_trigger_data</code>, toutes les relations
                               éphémères capturées par un trigger sont disponibles pour les requêtes
                               planifiées et exécutées par la connexion SPI courante. Actuellement, cela
                               concerne les tables de transition capturées par un trigger <code class="literal">AFTER</code>
                               défini avec une clause <code class="literal">REFERENCING OLD/NEW TABLE AS</code> ...
                               Cette fonction doit être appelée par une fonction PL de gestion de trigger
                               après connexion.
                              </p></div><div class="refsect1" id="id-1.8.12.8.33.8"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">TriggerData *<em class="parameter"><code>tdata</code></em></code></span></dt><dd><p>
                                  L'objet <code class="structname">TriggerData</code> passé à une fonction de
                                  gestion de trigger en tant que <code class="literal">fcinfo-&gt;context</code>
                                 </p></dd></dl></div></div><div class="refsect1" id="id-1.8.12.8.33.9"><h2>Valeur de retour</h2><p>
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
                              </p></div></div></div></body></html>