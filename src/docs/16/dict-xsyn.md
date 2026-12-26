<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.14. dict_xsyn -- dictionnaire d'exemple pour la recherche de synonymes avec la recherche plein texte</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="dict-int.html" title="F.13. dict_int" /><link rel="next" href="earthdistance.html" title="F.15. earthdistance -- calculer les distances circulaires" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">dict_xsyn  --  dictionnaire d'exemple pour la recherche de
 synonymes avec la recherche plein texte</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="dict-int.html" title="F.13. dict_int">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="earthdistance.html" title="F.15. earthdistance  --  calculer les distances circulaires">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.13. dict_int </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.15. earthdistance  --  calculer les distances circulaires</td></tr></table></div><div class="sect1" id="DICT-XSYN"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.14. dict_xsyn  --  dictionnaire d'exemple pour la recherche de
 synonymes avec la recherche plein texte <a href="#DICT-XSYN" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="dict-xsyn.html#DICT-XSYN-CONFIG">F.14.1. Configuration</a></span></dt><dt><span class="sect2"><a href="dict-xsyn.html#DICT-XSYN-USAGE">F.14.2. Utilisation</a></span></dt></dl></div><a id="id-1.11.7.25.2" class="indexterm"></a><p>
  Le module <code class="filename">dict_xsyn</code> (<span class="foreignphrase"><em class="foreignphrase">Extended Synonym
   Dictionary</em></span>, dictionnaire étendu de
  synonymes) est un exemple de modèle de dictionnaire pour la recherche
  plein texte. Ce type de dictionnaire remplace des mots avec un ensemble
  de synonymes, ce qui rend possible la recherche d'un mot en utilisant
  un de ses synonymes.
 </p><div class="sect2" id="DICT-XSYN-CONFIG"><div class="titlepage"><div><div><h3 class="title">F.14.1. Configuration <a href="#DICT-XSYN-CONFIG" class="id_link">#</a></h3></div></div></div><p>
   Un dictionnaire <code class="literal">dict_xsyn</code> accepte les options
   suivantes :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     <code class="literal">matchorig</code> contrôle si le mot original est accepté par
     le dictionnaire. Par défaut à <code class="literal">true</code>.
    </p></li><li class="listitem"><p>
     <code class="literal">matchsynonyms</code> contrôle si les synonymes sont acceptés
     par le dictionnaire. Par défaut à <code class="literal">false</code>.
    </p></li><li class="listitem"><p>
     <code class="literal">keeporig</code> contrôle si le mot original est inclus dans
     la sortie du dictionnaire. Par défaut à <code class="literal">true</code>.
    </p></li><li class="listitem"><p>
     <code class="literal">keepsynonyms</code> contrôle si les synonymes sont inclus
     dans la sortie du dictionnaire. Par défaut à <code class="literal">true</code>.
    </p></li><li class="listitem"><p>
     <code class="literal">rules</code> est le nom du fichier contenant la liste
     des synonymes. Ce fichier doit être stocké dans
     <code class="filename">$SHAREDIR/tsearch_data/</code>
     (où <code class="literal">$SHAREDIR</code> est le répertoire des données partagées de
     la distribution <span class="productname">PostgreSQL</span>).
     Son nom doit se terminer par <code class="literal">.rules</code> (cette extension
     n'est pas à inclure dans le paramètre <code class="literal">rules</code>).
    </p></li></ul></div><p>
   Le fichier rules a le format suivant :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     chaque ligne représente un groupe de synonymes pour un mot simple,
     donné en premier sur la ligne. Les synonymes sont séparés par
     un espace :
    </p><pre class="programlisting">
mot syn1 syn2 syn3
    </pre></li><li class="listitem"><p>
     le signe dièse (<code class="literal">#</code>) est un délimiteur de commentaires. Il peut
     apparaître n'importe où dans la ligne. Le reste de la ligne sera ignoré.
    </p></li></ul></div><p>
   Un exemple est donné dans <code class="filename">xsyn_sample.rules</code> qui est installé dans
   <code class="filename">$SHAREDIR/tsearch_data/</code>.
  </p></div><div class="sect2" id="DICT-XSYN-USAGE"><div class="titlepage"><div><div><h3 class="title">F.14.2. Utilisation <a href="#DICT-XSYN-USAGE" class="id_link">#</a></h3></div></div></div><p>
   Installer l'extension <code class="literal">dict_xsyn</code> crée un modèle
   <code class="literal">xsyn_template</code> de recherche plein texte et un dictionnaire
   <code class="literal">xsyn</code> basé sur le modèle, avec des paramètres par défaut.
   Il est possible de modifier les paramètres, par exemple :

   </p><pre class="programlisting">
ma_base# ALTER TEXT SEARCH DICTIONARY xsyn (RULES='my_rules', KEEPORIG=false);
ALTER TEXT SEARCH DICTIONARY
   </pre><p>

   ou de créer de nouveaux dictionnaires basés sur le modèle.
  </p><p>
   Pour tester le dictionnaire :

   </p><pre class="programlisting">
ma_base=# SELECT ts_lexize('xsyn', 'word');
      ts_lexize
-----------------------
 {syn1,syn2,syn3}

ma_base# ALTER TEXT SEARCH DICTIONARY xsyn (RULES='my_rules', KEEPORIG=true);
ALTER TEXT SEARCH DICTIONARY

ma_base=# SELECT ts_lexize('xsyn', 'word');
      ts_lexize
-----------------------
 {word,syn1,syn2,syn3}

ma_base# ALTER TEXT SEARCH DICTIONARY xsyn (RULES='my_rules', KEEPORIG=false, MATCHSYNONYMS=true);
ALTER TEXT SEARCH DICTIONARY

ma_base=# SELECT ts_lexize('xsyn', 'syn1');
      ts_lexize
-----------------------
 {syn1,syn2,syn3}

ma_base# ALTER TEXT SEARCH DICTIONARY xsyn (RULES='my_rules', KEEPORIG=true, MATCHORIG=false, KEEPSYNONYMS=false);
ALTER TEXT SEARCH DICTIONARY

ma_base=# SELECT ts_lexize('xsyn', 'syn1');
      ts_lexize
-----------------------
 {word}
   </pre><p>

   Une utilisation réelle implique son ajout dans une configuration de
   recherche plein texte comme décrit dans <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a>. Cela
   pourrait ressembler à ceci :

   </p><pre class="programlisting">
ALTER TEXT SEARCH CONFIGURATION english
    ALTER MAPPING FOR word, asciiword WITH xsyn, english_stem;
   </pre><p>

  </p></div></div></div></body></html>