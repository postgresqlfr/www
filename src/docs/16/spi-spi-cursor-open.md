<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_cursor_open</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-execp.html" title="SPI_execp" /><link rel="next" href="spi-spi-cursor-open-with-args.html" title="SPI_cursor_open_with_args" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_cursor_open</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-execp.html" title="SPI_execp">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-cursor-open-with-args.html" title="SPI_cursor_open_with_args">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_execp </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_cursor_open_with_args</td></tr></table></div><div class="refentry" id="SPI-SPI-CURSOR-OPEN"><div class="titlepage"></div><a id="id-1.8.12.8.19.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_cursor_open</span></h2><p>SPI_cursor_open — met en place un curseur en utilisant une requête créée avec
                   <code class="function">SPI_prepare</code></p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">Portal SPI_cursor_open(const char * <em class="parameter"><code>name</code></em>, SPIPlanPtr <em class="parameter"><code>plan</code></em>,
Datum * <em class="parameter"><code>values</code></em>, const char * <em class="parameter"><code>nulls</code></em>,
bool <em class="parameter"><code>read_only</code></em>)</pre></div><div class="refsect1" id="id-1.8.12.8.19.5"><h2>Description</h2><p>
   <code class="function">SPI_cursor_open</code> met en place un curseur (en interne,
   un portail) qui lancera une requête préparée par
   <code class="function">SPI_prepare</code>. Les paramètres ont la même signification
   que les paramètres correspondant à <code class="function">SPI_execute_plan</code>.
  </p><p>
   Utiliser un curseur au lieu de lancer une requête directement à deux
   avantages. Premièrement, les lignes de résultats peuvent être récupérées un
   certain nombre à la fois, évitant la saturation de mémoire pour les requêtes
   qui retournent trop de lignes. Deuxièmement,
   un portail peut survivre à la fonction C courante (elle peut, en fait, vivre
   jusqu'à la fin de la transaction courante). Renvoyer le nom du portail
   à l'appelant de la fonction C donne un moyen de retourner une série de lignes
   en tant que résultat.
  </p><p>
   Les données passées seront copiées dans le portail du curseur, donc il peut
   être libéré alors que le curseur existe toujours.
  </p><p>
   Cette fonction est maintenant dépréciée en faveur de
   <code class="function">SPI_cursor_parse_open</code>, qui fournit une
   fonctionnalité équivalente en utilisant une API plus moderne
   pour gérer les paramètres de requêtes.
  </p></div><div class="refsect1" id="id-1.8.12.8.19.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>name</code></em></code></span></dt><dd><p>
      nom pour le portail ou <code class="symbol">NULL</code> pour laisser le système
      choisir un nom
     </p></dd><dt><span class="term"><code class="literal">SPIPlanPtr <em class="parameter"><code>plan</code></em></code></span></dt><dd><p>
      requête préparée (retournée par <code class="function">SPI_prepare</code>)
     </p></dd><dt><span class="term"><code class="literal">Datum * <em class="parameter"><code>values</code></em></code></span></dt><dd><p>
      Un tableau des valeurs de paramètres actuelles. Doit avoir la même
      longueur que le nombre d'arguments de la requête.
     </p></dd><dt><span class="term"><code class="literal">const char *<em class="parameter"><code>nulls</code></em></code></span></dt><dd><p>
      Un tableau décrivant quels paramètres sont NULL. Doit avoir la même
      longueur que le nombre d'arguments de la requête.
     </p><p>
      Si <em class="parameter"><code>nulls</code></em> vaut <code class="symbol">NULL</code>, alors
      <code class="function">SPI_cursor_open</code> suppose qu'aucun paramètre
      n'est NULL. Dans le cas contraire, chaque entrée du tableau
      <em class="parameter"><code>nulls</code></em> doit valoir <code class="literal">' '</code> si
      le paramètre correspondant est non NULL et <code class="literal">'n'</code> si le
      paramètre correspondant est NULL (dans ce dernier cas, la valeur réelle
      de l'entrée <em class="parameter"><code>values</code></em> correspondante n'a pas
      d'importance). Notez que <em class="parameter"><code>nulls</code></em> n'est pas une chaîne
      de texte. C'est un tableau et, de ce fait, il n'a pas besoin d'un
      caractère de fin <code class="literal">'\0'</code>.
     </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>read_only</code></em></code></span></dt><dd><p>
      <code class="literal">true</code> pour les exécutions en lecture seule
     </p></dd></dl></div></div><div class="refsect1" id="id-1.8.12.8.19.7"><h2>Valeur de retour</h2><p>
   Pointeur vers le portail contenant le curseur. Notez qu'il n'y a pas de
   convention pour le renvoi d'une erreur ; toute erreur sera rapportée
   via <code class="function">elog</code>.
  </p></div></div></div></body></html>