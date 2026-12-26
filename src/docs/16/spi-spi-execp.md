<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_execp</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-execute-plan-with-paramlist.html" title="SPI_execute_plan_with_paramlist" /><link rel="next" href="spi-spi-cursor-open.html" title="SPI_cursor_open" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_execp</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-execute-plan-with-paramlist.html" title="SPI_execute_plan_with_paramlist">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-cursor-open.html" title="SPI_cursor_open">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_execute_plan_with_paramlist </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_cursor_open</td></tr></table></div><div class="refentry" id="SPI-SPI-EXECP"><div class="titlepage"></div><a id="id-1.8.12.8.18.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_execp</span></h2><p>SPI_execp — exécute une requête en mode lecture/écriture</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">int SPI_execp(SPIPlanPtr <em class="parameter"><code>plan</code></em>, Datum * <em class="parameter"><code>values</code></em>, const char * <em class="parameter"><code>nulls</code></em>, long <em class="parameter"><code>count</code></em>)</pre></div><div class="refsect1" id="id-1.8.12.8.18.5"><h2>Description</h2><p>
      <code class="function">SPI_execp</code> est identique à
      <code class="function">SPI_execute_plan</code> mais le paramètre
      <em class="parameter"><code>read_only</code></em> de ce dernier vaut toujours
      <code class="literal">false</code>.
  </p></div><div class="refsect1" id="id-1.8.12.8.18.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
          requête préparée (renvoyée par <code class="function">SPI_prepare</code>)
        </p></dd><dt><span class="term"><code class="literal">Datum * <em class="parameter"><code>values</code></em></code></span></dt><dd><p>
          Un tableau des vraies valeurs de paramètre. Doit avoir la même
          longueur que le nombre d'arguments de la requête.
        </p></dd><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>nulls</code></em></code></span></dt><dd><p>
          Un tableau décrivant les paramètres NULL. Doit avoir la même
          longueur que le nombre d'arguments de la requête.
        </p><p>
      Si <em class="parameter"><code>nulls</code></em> vaut <code class="symbol">NULL</code>, alors
      <code class="function">SPI_executep</code> suppose qu'aucun paramètre
      n'est NULL. Dans le cas contraire, chaque entrée du tableau
      <em class="parameter"><code>nulls</code></em> doit valoir <code class="literal">' '</code> si
      le paramètre correspondant est non NULL et <code class="literal">'n'</code> si le
      paramètre correspondant est NULL (dans ce dernier cas, la valeur réelle
      de l'entrée <em class="parameter"><code>values</code></em> correspondante n'a pas
      d'importance). Notez que <em class="parameter"><code>nulls</code></em> n'est pas une chaîne
      de texte. C'est un tableau et, de ce fait, il n'a pas besoin d'un
      caractère de fin <code class="literal">'\0'</code>.
        </p></dd><dt><span class="term"><code class="literal">long <em class="parameter"><code>count</code></em></code></span></dt><dd><p>
          nombre maximum de lignes à renvoyer ou <code class="literal">0</code> pour aucune
          ligne à renvoyer
        </p></dd></dl></div></div><div class="refsect1" id="id-1.8.12.8.18.7"><h2>Valeur de retour</h2><p>
    Voir <code class="function">SPI_execute_plan</code>.
  </p><p>
    <code class="varname">SPI_processed</code> et <code class="varname">SPI_tuptable</code> sont
    initialisés comme dans <code class="function">SPI_execute</code> en cas de succès.
  </p></div></div></div></body></html>