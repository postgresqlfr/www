---
title: "SPI_getbinval"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-interface-support.html">Fonctions de support d'interface</a></span> » <span class="breadcrumb-node">SPI_getbinval</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-getbinval.html">18</a> / <strong>17</strong> / <a href="../16/spi-spi-getbinval.html">16</a> / <a href="../15/spi-spi-getbinval.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-getvalue.html" title="SPI_getvalue">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-interface-support.html" title="45.2. Fonctions de support d'interface">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-gettype.html" title="SPI_gettype">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_getvalue </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_gettype</td></tr></table></div><a id="SPI-SPI-GETBINVAL"></a><div class="titlepage"></div><a id="id-1.8.12.9.7.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_getbinval</span>

<div class="pgContent"><p>SPI_getbinval — retourne la valeur binaire de la colonne spécifiée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">Datum SPI_getbinval(HeapTuple <em class="parameter"><code>row</code></em>, TupleDesc <em class="parameter"><code>rowdesc</code></em>, int <em class="parameter"><code>colnumber</code></em>, bool * <em class="parameter"><code>isNULL</code></em>)</pre></div>

## Description { id="id-1.8.12.9.7.5" }

<div class="pgContent"><p>
   <code class="function">SPI_getbinval</code> retourne la valeur de la
   colonne spécifiée dans le format interne (en tant que type
   <code class="type">Datum</code>).
  </p><p>
   Cette fonction n'alloue pas de nouvel espace pour le datum. Dans le
   cas d'un type de données passé par référence, la valeur de retour sera un
   pointeur dans la ligne passée.
  </p></div>

## Arguments { id="id-1.8.12.9.7.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">HeapTuple <em class="parameter"><code>row</code></em></code></span></dt><dd><p>
      ligne d'entrée à examiner
     </p></dd><dt><span class="term"><code class="literal">TupleDesc <em class="parameter"><code>rowdesc</code></em></code></span></dt><dd><p>
      description de la ligne d'entrée
     </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>colnumber</code></em></code></span></dt><dd><p>
      numéro de colonne (le compte commence à 1)
     </p></dd><dt><span class="term"><code class="literal">bool * <em class="parameter"><code>isNULL</code></em></code></span></dt><dd><p>
      indique une valeur NULL dans la colonne
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.9.7.7" }

<div class="pgContent"><p>
   La valeur binaire de la colonne est retournée. La variable vers laquelle
   pointe <em class="parameter"><code>isNULL</code></em> est positionnée à vrai si la colonne
   est NULL et sinon à faux.
  </p><p>
   <code class="varname">SPI_result</code> est positionnée à
   <code class="symbol">SPI_ERROR_NOATTRIBUTE</code> en cas d'erreur.
  </p></div>
