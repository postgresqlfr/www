---
title: "SPI_modifytuple"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi.html">Interface de programmation serveur</a></span> » <span class="breadcrumb-link"><a href="spi-memory.html">Gestion de la mémoire</a></span> » <span class="breadcrumb-node">SPI_modifytuple</span><div class="supported-versions">Supported Versions: <a href="../18/spi-spi-modifytuple.html">18</a> / <a href="../17/spi-spi-modifytuple.html">17</a> / <a href="../16/spi-spi-modifytuple.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="spi-spi-returntuple.html" title="SPI_returntuple">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="spi-memory.html" title="47.3. Gestion de la mémoire">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="spi-spi-freetuple.html" title="SPI_freetuple">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SPI_returntuple </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> SPI_freetuple</td></tr></table></div><a id="SPI-SPI-MODIFYTUPLE"></a><div class="titlepage"></div><a id="id-1.8.12.10.11.1" class="indexterm"></a></div>

## <span class="refentrytitle">SPI\_modifytuple</span>

<div class="pgContent"><p>SPI_modifytuple — crée une ligne en remplaçant les champs sélectionnés d'une ligne
                                                     donnée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">HeapTuple SPI_modifytuple(Relation <em class="parameter"><code>rel</code></em>, HeapTuple <em class="parameter"><code>row</code></em>, <em class="parameter"><code>ncols</code></em>, <em class="parameter"><code>colnum</code></em>, Datum * <em class="parameter"><code>values</code></em>, const char * <em class="parameter"><code>nulls</code></em>)</pre></div>

## Description { id="id-1.8.12.10.11.5" }

<div class="pgContent"><p>
   <code class="function">SPI_modifytuple</code> crée une nouvelle ligne en
   retirant les nouvelles valeurs pour les colonnes sélectionnées et en copiant
   les colonnes de la ligne d'origine à d'autres positions. La ligne d'entrée
   n'est pas modifiée.
   La nouvelle ligne est retournée dans le contexte de l'exécuteur supérieur.
  </p><p>
   Cette fonction ne peut être utilisée que pendant une connexion SPI.
   Sinon, elle renvoie NULL et affecte <code class="symbol">SPI_ERROR_UNCONNECTED</code> à
   <code class="varname">SPI_result</code>.
  </p></div>

## Arguments { id="id-1.8.12.10.11.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">Relation <em class="parameter"><code>rel</code></em></code></span></dt><dd><p>
      Utilisé seulement en tant que source du descripteur de ligne pour la
      ligne (passez une relation plutôt qu'un descripteur de ligne est une
      erreur).
     </p></dd><dt><span class="term"><code class="literal">HeapTuple <em class="parameter"><code>row</code></em></code></span></dt><dd><p>
      rangée à modifier
     </p></dd><dt><span class="term"><code class="literal">int <em class="parameter"><code>ncols</code></em></code></span></dt><dd><p>
      nombre de numéros de colonnes à changer
     </p></dd><dt><span class="term"><code class="literal">int * <em class="parameter"><code>colnum</code></em></code></span></dt><dd><p>
      tableau de longueur <em class="parameter"><code>ncols</code></em>, contenant les numéros
      de colonnes à modifier (le numéro des colonnes commence à 1)
     </p></dd><dt><span class="term"><code class="literal">Datum * <em class="parameter"><code>values</code></em></code></span></dt><dd><p>
      tableau de longueur <em class="parameter"><code>ncols</code></em>, contenant les nouvelles
      valeurs pour les colonnes spécifiées
     </p></dd><dt><span class="term"><code class="literal">const char * <em class="parameter"><code>nulls</code></em></code></span></dt><dd><p>
      tableau de longueur <em class="parameter"><code>ncols</code></em>, décrivant les nouvelles
      valeurs NULL
     </p><p>
      Si <em class="parameter"><code>nulls</code></em> vaut <code class="symbol">NULL</code>, alors
      <code class="function">SPI_modifytuple</code> suppose qu'aucune valeur
      n'est NULL. Dans le cas contraire, chaque entrée du tableau
      <em class="parameter"><code>nulls</code></em> doit valoir <code class="literal">' '</code> si
      la nouvelle valeur correspondante est non NULL et <code class="literal">'n'</code>
      si la nouvelle valeur correspondante est NULL (dans ce dernier cas, la
      valeur réelle de l'entrée <em class="parameter"><code>values</code></em> correspondante
      n'a pas d'importance). Notez que <em class="parameter"><code>nulls</code></em> n'est pas
      une chaîne de texte. C'est un tableau et, de ce fait, il n'a pas besoin
      d'un caractère de fin <code class="literal">'\0'</code>.
     </p></dd></dl></div></div>

## Valeur de retour { id="id-1.8.12.10.11.7" }

<div class="pgContent"><p>
   nouvelle ligne avec modifications, allouée dans le contexte de mémoire
   courant, ou <code class="symbol">NULL</code> en cas d'erreur (voir
   <code class="varname">SPI_result</code> pour une indication de l'erreur)
  </p><p>
   En cas d'erreur, <code class="varname">SPI_result</code> est positionnée comme
   suit :
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="symbol">SPI_ERROR_ARGUMENT</code></span></dt><dd><p>
        si <em class="parameter"><code>colnum</code></em> contient un numéro de colonne invalide
	(0 ou moins, ou plus que le nombre de colonnes dans <em class="parameter"><code>row</code></em>)
        <em class="parameter"><code>row</code></em>)
      </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_NOATTRIBUTE</code></span></dt><dd><p>
       si <em class="parameter"><code>nocolonne</code></em> contient un numéro de colonne invalide
       (inférieur ou égal à 0 ou supérieur au numéro de colonne dans
       <em class="parameter"><code>row</code></em>)
      </p></dd><dt><span class="term"><code class="symbol">SPI_ERROR_UNCONNECTED</code></span></dt><dd><p>
       si SPI n'est pas actif
      </p></dd></dl></div><p>
  </p></div>
