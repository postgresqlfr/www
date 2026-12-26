<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_cursor_parse_open</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-cursor-open-with-paramlist.html" title="SPI_cursor_open_with_paramlist" /><link rel="next" href="spi-spi-cursor-find.html" title="SPI_cursor_find" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface.html">Fonctions d'interface</a></span> » <span class="breadcrumb-node">SPI_cursor_parse_open</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-cursor-open-with-paramlist.html" title="SPI_cursor_open_with_paramlist">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface.html" title="47.1. Fonctions d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-cursor-find.html" title="SPI_cursor_find">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_cursor_open_with_paramlist </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_cursor_find</td></tr></table></div><div class="refentry" id="SPI-SPI-CURSOR-PARSE-OPEN"><div class="titlepage"></div><a id="id-1.8.12.8.22.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_cursor_parse_open</span></h2><p>SPI_cursor_parse_open — provisionne un curseur en utilisant une requête sous forme chaîne et des paramètres</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
Portal SPI_cursor_parse_open(const char *<em class="parameter"><code>name</code></em>,
                             const char *<em class="parameter"><code>command</code></em>,
                             const SPIParseOpenOptions * <em class="parameter"><code>options</code></em>)
</pre></div><div class="refsect1" id="id-1.8.12.8.22.5"><h2>Description</h2><p>
   La fonction <code class="function">SPI_cursor_parse_open</code> provisionne un
   curseur (en interne, un portail) qui exécutera une requête spécifiée dans
   une chaine. Elle est comparable à l'appel de
   <code class="function">SPI_prepare_cursor</code> suivie de
   <code class="function">SPI_cursor_open_with_paramlist</code>, à l'exception que les
   références des paramètres dans la chaine de la requête sont entièrement
   gérées en fournissant un objet <code class="literal">ParamListInfo</code>.
  </p><p>
   Pour une exécution unique d'une requête, cette fonction devrait être préférée
   à l'appel de <code class="function">SPI_prepare_cursor</code> suivie par
   <code class="function">SPI_cursor_open_with_paramlist</code>.
   Si la même commande doit être exécutée avec de nombreux paramètres différents,
   l'une ou l'autre méthode pourrait être plus rapide, en fonction du coût de
   recalcul du plan par rapport aux bénéfices des plans personnalisés.
  </p><p>
   L'objet <em class="parameter"><code>options-&gt;params</code></em> doit normalement
   marqué chaque paramètre avec le drapeau <code class="literal">PARAM_FLAG_CONST</code>,
   comme un plan unique est toujours utilisé par la requête.
  </p><p>
   Le paramètre passé en entrée sera copié dans le portail du curseur, ainsi il
   peut être libéré alors que le curseur existe toujours.
  </p></div><div class="refsect1" id="id-1.8.12.8.22.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>name</code></em></code></span></dt><dd><p>
      Nom du portail, ou <code class="symbol">NULL</code> pour laisser le système
      choisir un nom
     </p></dd><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>command</code></em></code></span></dt><dd><p>
      Chaîne de la commande
     </p></dd><dt><span class="term"><code class="literal">const SPIParseOpenOptions * <em class="parameter"><code>options</code></em></code></span></dt><dd><p>
      Structure contenant les arguments optionnels
     </p></dd></dl></div><p>
   Les appelants doivent toujours mettre à zéro la structure entière
   <em class="parameter"><code>options</code></em>, puis remplir les champs nécessaires à
   affecter. Ceci assure la compatibilité ascendante du code, comme tout
   champ ajouté à la structure dans le futur sera défini comme
   rétro-compatible s'il est mis à zéro. Les champs de
   <em class="parameter"><code>options</code></em> actuellement disponibles sont :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">ParamListInfo <em class="parameter"><code>params</code></em></code></span></dt><dd><p>
      Structure de données contenant les types et valeurs de paramètres de la
      requête ; NULL si aucun
     </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>cursorOptions</code></em></code></span></dt><dd><p>
      Masque de bits entiers des options de curseur ; zéro génère le
      comportement par défaut
     </p></dd><dt><span class="term"><code class="literal">bool <em class="parameter"><code>read_only</code></em></code></span></dt><dd><p><code class="literal">true</code> pour une exécution en lecture seule</p></dd></dl></div></div><div class="refsect1" id="id-1.8.12.8.22.7"><h2>Valeur de retour</h2><p>
   Pointeur de portail contenant le curseur. Notez qu'il n'y a pas de
   convention de retour d'erreur ;
   n'importe quelle erreur sera affichée via <code class="function">elog</code>.
  </p></div></div></div></body></html>