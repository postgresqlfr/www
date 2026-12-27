---
title: "SPI_commit"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-transaction.html">Gestion des transactions</a></span> » <span class="breadcrumb-node">SPI_commit</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-commit.html">18</a> / <a href="../17/spi-spi-commit.html">17</a> / <strong>16</strong> / <a href="../15/spi-spi-commit.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-transaction.html" title="47.4. Gestion des transactions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-transaction.html" title="47.4. Gestion des transactions">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-rollback.html" title="SPI_rollback">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">47.4. Gestion des transactions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_rollback</td></tr></table></div><a id="SPI-SPI-COMMIT"></a><div class="titlepage"></div><a id="id-1.8.12.11.4.1" class="indexterm"></a><a id="id-1.8.12.11.4.2" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_commit</span>

<div class="pgContent"><p>SPI_commit — valider la transaction courante</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">

    </pre><pre class="synopsis">

    </pre></div>

## Description { id="id-1.8.12.11.4.6" }

<div class="pgContent"><p>
     <code class="function">SPI_commit</code> valide la transaction en cours. C'est
     approximativement équivalent à exécuter la commande SQL
     <code class="command">COMMIT</code>. Une fois la transaction validée, une nouvelle
     transaction est automatiquement démarrée en utilisant les caractéristiques
     par défaut de la transaction, pour que l'appelant puisse continuer à
     utiliser les possibilités offertes par SPI. Si la validation échoue,
     la transaction en cours est en fait annulée et une nouvelle transaction
     est lancée, et enfin une erreur est levée de la façon habituelle.
     </p><p>
      <code class="function">SPI_commit_and_chain</code> est identique mais la nouvelle
      transaction est démarrée avec les mêmes caractéristiques que
      la transaction qui vient de se terminer, tout comme avec la commande SQL
      <code class="command">COMMIT AND CHAIN</code>.
     </p><p>
      Ces fonctions peuvent seulement être exécutées si la connexion SPI a été
      configurée comme non atomique dans l'appel à
      <code class="function">SPI_connect_ext</code>.
     </p></div>
