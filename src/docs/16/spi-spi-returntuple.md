<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>SPI_returntuple</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="spi-spi-copytuple.html" title="SPI_copytuple" /><link rel="next" href="spi-spi-modifytuple.html" title="SPI_modifytuple" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-memory.html">Gestion de la mémoire</a></span> » <span class="breadcrumb-node">SPI_returntuple</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-copytuple.html" title="SPI_copytuple">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-memory.html" title="47.3. Gestion de la mémoire">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-modifytuple.html" title="SPI_modifytuple">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_copytuple </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_modifytuple</td></tr></table></div><div class="refentry" id="SPI-SPI-RETURNTUPLE"><div class="titlepage"></div><a id="id-1.8.12.10.10.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">SPI_returntuple</span></h2><p>SPI_returntuple — prépare le renvoi d'une ligne en tant que Datum</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">HeapTupleHeader SPI_returntuple(HeapTuple <em class="parameter"><code>row</code></em>, TupleDesc <em class="parameter"><code>rowdesc</code></em>)</pre></div><div class="refsect1" id="id-1.8.12.10.10.5"><h2>Description</h2><p>
      <code class="function">SPI_returntuple</code> crée une copie d'une ligne dans
      le contexte de l'exécuteur supérieur, la renvoyant sous la forme d'une
      ligne de type <code class="type">Datum</code>. Le pointeur renvoyé a seulement besoin
      d'être converti en <code class="type">Datum</code> via
      <code class="function">PointerGetDatum</code> avant d'être renvoyé.
    </p><p>
   Cette fonction ne peut être utilisée que pendant une connexion SPI.
   Sinon, elle renvoie NULL et affecte <code class="symbol">SPI_ERROR_UNCONNECTED</code> à
   <code class="varname">SPI_result</code>.

  </p><p>
      Notez que ceci devrait être utilisé pour les fonctions qui déclarent
      renvoyer des types composites. Ce n'est pas utilisé pour les
      triggers ; utilisez <code class="function">SPI_copytuple</code> pour renvoyer une ligne modifiée
      dans un trigger.
    </p></div><div class="refsect1" id="id-1.8.12.10.10.6"><h2>Arguments</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">HeapTuple <em class="parameter"><code>row</code></em></code></span></dt><dd><p>
      ligne à copier
     </p></dd><dt><span class="term"><code class="literal">TupleDesc <em class="parameter"><code>rowdesc</code></em></code></span></dt><dd><p>
      descripteur pour la ligne (passez le même descripteur chaque fois pour un
      cache plus efficace)
     </p></dd></dl></div></div><div class="refsect1" id="id-1.8.12.10.10.7"><h2>Valeur de retour</h2><p>
   <code class="type">HeapTupleHeader</code> pointant vers la ligne copiée
   ou <code class="symbol">NULL</code> en cas d'erreur
   (voir <code class="varname">SPI_result</code> pour une indication sur l'erreur)
  </p></div></div></div></body></html>