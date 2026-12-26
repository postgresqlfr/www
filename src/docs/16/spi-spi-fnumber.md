<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_fnumber</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-fname.html" title="SPI_fname" /><link rel="next" href="spi-spi-getvalue.html" title="SPI_getvalue" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface-support.html">Fonctions de support d'interface</a></span> » <span class="breadcrumb-node">SPI_fnumber</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-fname.html" title="SPI_fname">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface-support.html" title="47.2. Fonctions de support d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-getvalue.html" title="SPI_getvalue">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_fname </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_getvalue</td></tr></table></div><div class="refentry" id="SPI-SPI-FNUMBER"><div class="titlepage"></div><a id="id-1.8.12.9.5.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_fnumber</span></h2><p>SPI_fnumber — détermine le numéro de colonne pour le nom de colonne
                                 spécifiée</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">int SPI_fnumber(TupleDesc <em class="parameter"><code>rowdesc</code></em>, const char * <em class="parameter"><code>colname</code></em>)</pre></div><div class="refsect1" id="id-1.8.12.9.5.5"><h2>Description</h2><p>
   <code class="function">SPI_fnumber</code> renvoie le numéro de colonne pour la
   colonne portant le nom spécifié.
  </p><p>
   Si <em class="parameter"><code>colname</code></em> réfère à une colonne système
   (c'est-à-dire <code class="literal">ctid</code>), alors le numéro de colonne négatif approprié
   sera renvoyé. L'appelant devra faire attention à tester la valeur de retour
   pour égalité exacte à <code class="symbol">SPI_ERROR_NOATTRIBUTE</code> pour
   détecter une erreur ; tester le résultat pour une valeur inférieure ou
   égale à 0 n'est pas correcte sauf si les colonnes systèmes doivent être
   rejetées.
  </p></div><div class="refsect1" id="id-1.8.12.9.5.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">TupleDesc <em class="parameter"><code>rowdesc</code></em></code></span></dt><dd><p>
      description de la rangée d'entrée
     </p></dd><dt><span class="term"><code class="literal">const char *
     <em class="parameter"><code>colname</code></em></code></span></dt><dd><p>
      nom de colonne
     </p></dd></dl></div></div><div class="refsect1" id="id-1.8.12.9.5.7"><h2>Valeur de retour</h2><p>
   Numéro de colonne (le compte commence à 1 pour les colonnes utilisateurs) ou
   <code class="symbol">SPI_ERROR_NOATTRIBUTE</code> si la colonne nommée n'est pas
   trouvée.
  </p></div></div></div></body></html>