---
title: "SPI_rollback"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-transaction.html">Gestion des transactions</a></span> » <span class="breadcrumb-node">SPI_rollback</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-rollback.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-rollback.html">16</a> / <a href="../15/spi-spi-rollback.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-commit.html" title="SPI_commit">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-transaction.html" title="45.4. Gestion des transactions">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-start-transaction.html" title="SPI_start_transaction">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_commit </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_start_transaction</td></tr></table></div><a id="SPI-SPI-ROLLBACK"></a><div class="titlepage"></div><a id="id-1.8.12.11.5.1" class="indexterm"></a><a id="id-1.8.12.11.5.2" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_rollback</span>

<div class="pgContent"><p>SPI_rollback, SPI_rollback_and_chain — annuler la transaction courante</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">

     </pre><pre class="synopsis">

     </pre></div>

## Description { id="id-1.8.12.11.5.6" }

<div class="pgContent"><p>
      <code class="function">SPI_rollback</code> annule la transaction en cours. C'est
      approximativement équivalent à exécuter la commande SQL
      <code class="command">ROLLBACK</code>. Après l'annulation de la transaction, une
      nouvelle transaction est automatiquement démarrée en utilisant les
      caractéristiques par défaut de la transaction, pour que l'appelant
      puisse continuer à utiliser les possibilités offertes par SPI.
     </p><p>
      <code class="function">SPI_rollback_and_chain</code> est identique mais la nouvelle
      transaction est démarrée avec les mêmes caractéristiques que
      la transaction qui vient de se terminer, tout comme avec la commande SQL
      <code class="command">ROLLBACK AND CHAIN</code>.
     </p><p>
      Ces fonctions peuvent seulement être exécutées si la connexion SPI a été
      configurée comme non atomique dans l'appel à
      <code class="function">SPI_connect_ext</code>.
     </p></div>
