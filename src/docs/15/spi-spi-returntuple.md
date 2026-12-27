---
title: "SPI_returntuple"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-memory.html">Gestion de la mémoire</a></span> » <span class="breadcrumb-node">SPI_returntuple</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-returntuple.html">18</a> / <a href="../17/spi-spi-returntuple.html">17</a> / <a href="../16/spi-spi-returntuple.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-copytuple.html" title="SPI_copytuple">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-memory.html" title="47.3. Gestion de la mémoire">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-modifytuple.html" title="SPI_modifytuple">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_copytuple </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_modifytuple</td></tr></table></div><a id="SPI-SPI-RETURNTUPLE"></a><div class="titlepage"></div><a id="id-1.8.12.10.10.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_returntuple</span>

<div class="pgContent"><p>SPI_returntuple — prépare le renvoi d'une ligne en tant que Datum</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">HeapTupleHeader SPI_returntuple(HeapTuple <em class="parameter"><code>row</code></em>, TupleDesc <em class="parameter"><code>rowdesc</code></em>)</pre></div>

## Description { id="id-1.8.12.10.10.5" }

<div class="pgContent"><p>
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
    </p></div>

## Arguments { id="id-1.8.12.10.10.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">HeapTuple <em class="parameter"><code>row</code></em></code></span></dt><dd><p>
      ligne à copier
     </p></dd><dt><span class="term"><code class="literal">TupleDesc <em class="parameter"><code>rowdesc</code></em></code></span></dt><dd><p>
      descripteur pour la ligne (passez le même descripteur chaque fois pour un
      cache plus efficace)
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.10.10.7" }

<div class="pgContent"><p>
   <code class="type">HeapTupleHeader</code> pointant vers la ligne copiée
   ou <code class="symbol">NULL</code> en cas d'erreur
   (voir <code class="varname">SPI_result</code> pour une indication sur l'erreur)
  </p></div>
