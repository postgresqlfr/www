---
title: "SPI_start_transaction"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-transaction.html">Gestion des transactions</a></span> » <span class="breadcrumb-node">SPI_start_transaction</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-start-transaction.html">18</a> / <a href="../17/spi-spi-start-transaction.html">17</a> / <strong>16</strong> / <a href="../15/spi-spi-start-transaction.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-rollback.html" title="SPI_rollback">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-transaction.html" title="47.4. Gestion des transactions">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-visibility.html" title="47.5. Visibilité des modifications de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_rollback </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 47.5. Visibilité des modifications de données</td></tr></table></div><a id="SPI-SPI-START-TRANSACTION"></a><div class="titlepage"></div><a id="id-1.8.12.11.6.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_start\_transaction</span>

<div class="pgContent"><p>SPI_start_transaction — fonction obsolète</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">

     </pre></div>

## Description { id="id-1.8.12.11.6.5" }

<div class="pgContent"><p>
      <code class="function">SPI_start_transaction</code> ne fait rien. Elle n'existe que
      pour la compatibilité du code avec les versions précédentes de
      <span class="productname">PostgreSQL</span>. Elle était requise après un appel à
      <code class="function">SPI_commit</code> ou ou <code class="function">SPI_rollback</code>,
      mais maintenant, ces fonctions lancent automatiquement une nouvelle
      transaction.
     </p></div>
