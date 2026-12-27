---
title: "SPI_finish"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_finish</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-finish.html">18</a> / <a href="../17/spi-spi-finish.html">17</a> / <a href="../16/spi-spi-finish.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-connect.html" title="SPI_connect_ext">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-execute.html" title="SPI_execute">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_connect_ext </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_execute</td></tr></table></div><a id="SPI-SPI-FINISH"></a><div class="titlepage"></div><a id="id-1.8.12.8.3.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_finish</span>

<div class="pgContent"><p>SPI_finish — déconnecter une fonction C du gestionnaire SPI</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">int SPI_finish(void)
      </pre></div>

## Description { id="id-1.8.12.8.3.5" }

<div class="pgContent"><p>
       <code class="function">SPI_finish</code> ferme une connexion existante au
       gestionnaire SPI. Vous devez appeler cette fonction après avoir terminé les
       opérations SPI souhaitées pendant l'invocation courante de votre fonction C.
       Vous n'avez pas à vous préoccuper de ceci, sauf si vous
       terminez la transaction via <code class="literal">elog(ERROR)</code>. Dans ce
       cas, SPI terminera automatiquement.
      </p></div>

## Valeur de retour { id="id-1.8.12.8.3.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_OK_FINISH</code></span></dt><dd><p>
          si déconnectée correctement
         </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_UNCONNECTED</code></span></dt><dd><p>
          si appel à partir d'une fonction C non connectée
         </p></dd></dl></div></div>
