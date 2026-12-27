---
title: "47.4. Gestion des transactions"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-node">Gestion des transactions</span><div class="supported-versions">Supported Versions: <a href="../18/spi-transaction.html">18</a> / <a href="../17/spi-transaction.html">17</a> / <a href="../16/spi-transaction.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-freeplan.html" title="SPI_freeplan">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi.html" title="Chapitre 47. Interface de programmation serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-commit.html" title="SPI_commit">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_freeplan </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_commit</td></tr></table></div></div>

## 47\.4\. Gestion des transactions { id="SPI-TRANSACTION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="refentrytitle"><a href="spi-spi-commit.html">SPI_commit</a></span><span class="refpurpose"> — valider la transaction courante</span></dt><dt><span class="refentrytitle"><a href="spi-spi-rollback.html">SPI_rollback</a></span><span class="refpurpose"> — annuler la transaction courante</span></dt><dt><span class="refentrytitle"><a href="spi-spi-start-transaction.html">SPI_start_transaction</a></span><span class="refpurpose"> — fonction obsolète</span></dt></dl></div><p>
   Il n'est pas possible d'exécuter des commandes de contrôle des
   transactions, telles que <code class="command">COMMIT</code> et
   <code class="command">ROLLBACK</code> via une fonction SPI comme
   <code class="function">SPI_execute</code>. Cependant, il existe des fonctions
   d'interface séparées qui permettent le contrôle des transactions via SPI.
  </p><p>
   Il n'est généralement pas sûr et sensible de démarrer et terminer des
   transactions dans des fonctions définies par l'utilisateur et appelables en
   SQL sans prendre en compte le contexte dans lequel elles sont appelées. Par
   exemple, une limite de transaction dans le milieu d'une fonction qui fait
   partie d'une expression SQL complexe, elle-même partie d'une commande SQL,
   aura probablement comme résultat des erreurs internes obscures ou des
   crashs. Les fonctions d'interface présentées ici ont principalement comme
   but d'être utilisées par les implémentations de langage de procédure pour
   supporter la gestion des transactions dans les procédures niveau SQL appelées par la
   commande <code class="command">CALL</code>, en prenant en compte le contexte de
   l'appel à <code class="command">CALL</code>. Les procédures utilisant SPI implémentées en C
   peuvent implémenter la même logique mais les détails de cette
   implémentation dépassent le cadre de cette documentation.
  </p></div>
