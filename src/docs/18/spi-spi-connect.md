---
title: "SPI_connect_ext"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_connect_ext</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/spi-spi-connect.html">17</a> / <a href="../16/spi-spi-connect.html">16</a> / <a href="../15/spi-spi-connect.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-interface.html" title="45.1. Fonctions d'interface">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="45.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-finish.html" title="SPI_finish">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">45.1. Fonctions d'interface </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_finish</td></tr></table></div><a id="SPI-SPI-CONNECT"></a><div class="titlepage"></div><a id="id-1.8.12.8.2.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_connect\_ext</span>

<div class="pgContent"><p>SPI_connect_ext — connecter une fonction C au gestionnaire SPI</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">int SPI_connect(void)</pre><pre class="synopsis">int SPI_connect_ext(int <em class="parameter"><code>options</code></em>)</pre></div>

## Description { id="id-1.8.12.8.2.5" }

<div class="pgContent"><p>
   <code class="function">SPI_connect</code> ouvre une connexion au gestionnaire SPI
   lors de l'appel d'une fonction C. Vous devez appeler cette fonction si vous
   voulez lancer des commandes au travers du SPI. Certaines fonctions SPI
   utilitaires peuvent être appelées à partir de fonctions C non connectées.
  </p><p>
   <code class="function">SPI_connect_ext</code> fait la même chose mais dispose d'un argument
   permettant de passer les options. Actuellement, les valeurs possibles des options
   sont :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_OPT_NONATOMIC</code></span></dt><dd><p>
       Configure la connexion SPI comme <em class="firstterm">non atomique</em>,
       ce qui signifie que les appels de contrôle de transaction,
       (<code class="function">SPI_commit</code>, <code class="function">SPI_rollback</code>)
       sont autorisés. Dans le cas
       contraire, un appel à ces fonctions renverra immédiatement une erreur.
      </p></dd></dl></div><p>
  </p><p>
   <code class="literal">SPI_connect()</code> est équivalent à
   <code class="literal">SPI_connect_ext(0)</code>.
  </p></div>

## Valeur de retour { id="id-1.8.12.8.2.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_OK_CONNECT</code></span></dt><dd><p>
      en cas de succès
     </p></dd></dl></div><p>
   Le fait que ces fonctions renvoient <code class="type">int</code> et non pas
   <code class="type">void</code> est historique. Tous les échecs sont renvoyés via les
   fonctions <code class="function">ereport</code> et <code class="function">elog</code>. (Dans
   les versions précédant <span class="productname">PostgreSQL</span> v10, certains
   échecs, mais pas tous, sont renvoyés avec une valeur résultat de
   <code class="symbol">SPI_ERROR_CONNECT</code>.)
  </p></div>
