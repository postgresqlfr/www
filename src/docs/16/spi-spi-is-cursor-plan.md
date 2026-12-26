<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_is_cursor_plan</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-getargtypeid.html" title="SPI_getargtypeid" /><link rel="next" href="spi-spi-execute-plan.html" title="SPI_execute_plan" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_is_cursor_plan</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-getargtypeid.html" title="SPI_getargtypeid">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-execute-plan.html" title="SPI_execute_plan">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_getargtypeid </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_execute_plan</td></tr></table></div><div class="refentry" id="SPI-SPI-IS-CURSOR-PLAN"><div class="titlepage"></div><a id="id-1.8.12.8.14.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_is_cursor_plan</span></h2><p>SPI_is_cursor_plan — renvoie <code class="symbol">true</code> si la requête préparée par
             <code class="function">SPI_prepare</code> peut être utilisé avec
             <code class="function">SPI_cursor_open</code></p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">bool SPI_is_cursor_plan(SPIPlanPtr <em class="parameter"><code>plan</code></em>)</pre></div><div class="refsect1" id="id-1.8.12.8.14.5"><h2>Description</h2><p>
      <code class="function">SPI_is_cursor_plan</code> renvoie <code class="symbol">true</code>
      si une requête préparée par <code class="function">SPI_prepare</code> peut être
      passé comme un argument à <code class="function">SPI_cursor_open</code> ou
      <code class="symbol">false</code> si ce n'est pas le cas. Les critères sont que le
      <em class="parameter"><code>plan</code></em> représente une seule commande et que cette
      commande renvoie des lignes à l'appelant ; par l'exemple,
      <code class="command">SELECT</code> est autorisé sauf s'il contient une clause
      <code class="literal">INTO</code> et <code class="command">UPDATE</code> est autorisé seulement
      s'il contient un <code class="literal">RETURNING</code>
    </p></div><div class="refsect1" id="id-1.8.12.8.14.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
            requête préparée (renvoyée par <code class="function">SPI_prepare</code>)
          </p></dd></dl></div></div><div class="refsect1" id="id-1.8.12.8.14.7"><h2>Valeur de retour</h2><p>
      <code class="symbol">true</code> ou <code class="symbol">false</code> pour indiquer si
      <em class="parameter"><code>plan</code></em> peut produire un curseur ou non, avec
      <code class="varname">SPI_result</code> initialisé à zéro. S'il nest pas
      possible de déterminer la réponse (par exemple, si le
      <em class="parameter"><code>plan</code></em> vaut <code class="symbol">NULL</code> ou est invalide,
      ou s'il est appelé en étant déconnecté de SPI), alors
      <code class="varname">SPI_result</code> est configuré avec un code d'erreur
      convenable et <code class="symbol">false</code> est renvoyé.
    </p></div></div></div></body></html>