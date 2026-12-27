---
title: "45.2. Fonctions de support d'interface"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-node">Fonctions de support d'interface</span><div class="supported-versions">Supported Versions: <a href="../18/spi-interface-support.html">18</a> / <strong>17</strong> / <a href="../16/spi-interface-support.html">16</a> / <a href="../15/spi-interface-support.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-register-trigger-data.html" title="SPI_register_trigger_data">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi.html" title="Chapitre 45. Interface de programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-fname.html" title="SPI_fname">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_register_trigger_data </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_fname</td></tr></table></div></div>

## 45\.2\. Fonctions de support d'interface { id="SPI-INTERFACE-SUPPORT" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="refentrytitle"><a href="spi-spi-fname.html">SPI_fname</a></span><span class="refpurpose"> — détermine le nom de colonne pour le numéro de colonne
                               spécifié</span></dt><dt><span class="refentrytitle"><a href="spi-spi-fnumber.html">SPI_fnumber</a></span><span class="refpurpose"> — détermine le numéro de colonne pour le nom de colonne
                                 spécifiée</span></dt><dt><span class="refentrytitle"><a href="spi-spi-getvalue.html">SPI_getvalue</a></span><span class="refpurpose"> — renvoie la valeur de chaîne de la colonne spécifiée</span></dt><dt><span class="refentrytitle"><a href="spi-spi-getbinval.html">SPI_getbinval</a></span><span class="refpurpose"> — retourne la valeur binaire de la colonne spécifiée</span></dt><dt><span class="refentrytitle"><a href="spi-spi-gettype.html">SPI_gettype</a></span><span class="refpurpose"> — retourne le nom du type de donnée de la colonne
                                       spécifiée</span></dt><dt><span class="refentrytitle"><a href="spi-spi-gettypeid.html">SPI_gettypeid</a></span><span class="refpurpose"> — retourne l'<acronym class="acronym">OID</acronym> de type de donnée de la colonne
                                         spécifiée</span></dt><dt><span class="refentrytitle"><a href="spi-spi-getrelname.html">SPI_getrelname</a></span><span class="refpurpose"> — retourne le nom de la relation spécifiée</span></dt><dt><span class="refentrytitle"><a href="spi-spi-getnspname.html">SPI_getnspname</a></span><span class="refpurpose"> — renvoie l'espace de noms de la relation spécifiée</span></dt><dt><span class="refentrytitle"><a href="spi-spi-result-code-string.html">SPI_result_code_string</a></span><span class="refpurpose"> — renvoie un code d'erreur sous la forme d'une chaîne de caractères</span></dt></dl></div><p>
                             Les fonctions décrites ici donnent une interface pour extraire
                             les informations des séries de résultats renvoyés par <code class="function">SPI_execute</code> et
                             les autres fonctions SPI.
                            </p><p>
                             Toutes les fonctions décrites dans cette section peuvent être utilisées par
                             toutes les fonctions C, connectées et non connectées.
                            </p></div>
