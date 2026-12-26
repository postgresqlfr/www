<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_connect_ext</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-interface.html" title="47.1. Fonctions d'interface" /><link rel="next" href="spi-spi-finish.html" title="SPI_finish" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_connect_ext</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-interface.html" title="47.1. Fonctions d'interface">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-finish.html" title="SPI_finish">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">47.1. Fonctions d'interface </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_finish</td></tr></table></div><div class="refentry" id="SPI-SPI-CONNECT"><div class="titlepage"></div><a id="id-1.8.12.8.2.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_connect_ext</span></h2><p>SPI_connect_ext — connecter une fonction C au gestionnaire SPI</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">int SPI_connect(void)</pre><pre class="synopsis">int SPI_connect_ext(int <em class="parameter"><code>options</code></em>)</pre></div><div class="refsect1" id="id-1.8.12.8.2.5"><h2>Description</h2><p>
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
  </p></div><div class="refsect1" id="id-1.8.12.8.2.6"><h2>Valeur de retour</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_OK_CONNECT</code></span></dt><dd><p>
      en cas de succès
     </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_CONNECT</code></span></dt><dd><p>
      en cas d'échec
     </p></dd></dl></div></div></div></div></body></html>