<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>36.10. Traiter des Programmes en SQL Embarqué</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ecpg-preproc.html" title="36.9. Directives de Préprocesseur" /><link rel="next" href="ecpg-library.html" title="36.11. Fonctions de la Librairie" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">Traiter des Programmes en SQL Embarqué</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-preproc.html" title="36.9. Directives de Préprocesseur">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-library.html" title="36.11. Fonctions de la Librairie">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">36.9. Directives de Préprocesseur </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 36.11. Fonctions de la Librairie</td></tr></table></div><div class="sect1" id="ECPG-PROCESS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">36.10. Traiter des Programmes en SQL Embarqué <a href="#ECPG-PROCESS" class="id_link">#</a></h2></div></div></div><p>
   Maintenant que vous avez une idée de comment rédiger des programmes
   SQL embarqué en C, vous voudrez probablement savoir comment les compiler.
   Avant de les compiler, vous passez le fichier dans le préprocesseur
   <acronym class="acronym">C</acronym> <acronym class="acronym">SQL</acronym> embarqué, qui convertira
   les ordres <acronym class="acronym">SQL</acronym> que vous avez utilisé vers des appels
   de fonction spéciaux. Ces fonctions récupèrent des données à partir de
   leurs arguments, effectuent les commands <acronym class="acronym">SQL</acronym> en
   utilisant l'interface <span class="application">libpq</span>, et met le
   résultat dans les arguments spécifiés comme sortie.
  </p><p>
   Le programme préprocesseur est appelé <code class="filename">ecpg</code> et fait
   partie d'une installation normale de <span class="productname">PostgreSQL</span>.
   Les programmes SQL embarqués sont typiquement nommés avec une extension
   <code class="filename">.pgc</code>. Si vous avez un fichier de programme appelé
   <code class="filename">prog1.pgc</code>, vous pouvez le préprocesseur en appelant
   simplement :
   </p><pre class="programlisting">
ecpg prog1.pgc
   </pre><p>
   Cela créera un fichier appelé <code class="filename">prog1.c</code>. Si
   vos fichiers d'entrée ne suivent pas les règles de nommage suggérées,
   vous pouvez spécifier le fichier de sortie explicitement en utilisant
   l'option <code class="option">-o</code>.
  </p><p>
   Le fichier préprocessé peut être compilé normalement, par exemple :
   </p><pre class="programlisting">
cc -c prog1.c
   </pre><p>
   Les fichiers sources C générés incluent les fichiers d'entête de
   l'installation <span class="productname">PostgreSQL</span>, donc si vous avez
   installé <span class="productname">PostgreSQL</span> à un endroit qui n'est
   pas recherché par défaut, vous devrez ajouter une option comme
   <code class="literal">-I/usr/local/pgsql/include</code> à la ligne de commande de
   compilation.
  </p><p>
   Pour lier un programme SQL embarqué, vous aurez besoin d'inclure la
   librairie <code class="filename">libecpg</code>, comme ceci :
   </p><pre class="programlisting">
cc -o myprog prog1.o prog2.o ... -lecpg
   </pre><p>
   De nouveau, vous pourriez avoir besoin d'ajouter une option comme
   <code class="literal">-L/usr/local/pgsql/lib</code> à la ligne de commande.
  </p><p>
   Vous pouvez utiliser <code class="command">pg_config</code>
   <a id="id-1.7.5.16.6.2" class="indexterm"></a>
   ou <code class="command">pkg-config</code>
   <a id="id-1.7.5.16.6.4" class="indexterm"></a>
   avec le package <code class="literal">libecpg</code> pour obtenir les chemins de votre
   installation.
  </p><p>
   Si vous gérez le processus de compilation d'un projet de grande
   taille en utilisant <span class="application">make</span>, il serait
   pratique d'inclure la règle implicite suivante à vos makefiles :
   </p><pre class="programlisting">
ECPG = ecpg

%.c: %.pgc
        $(ECPG) $&lt;
   </pre><p>
  </p><p>
   La syntaxe complète de la commande <code class="command">ecpg</code> est
   détaillée dans <a class="xref" href="app-ecpg.html" title="ecpg"><span class="refentrytitle"><span class="application">ecpg</span></span></a>.
  </p><p>
   La librairie <span class="application">ecpg</span> est thread-safe par
   défaut. Toutefois, vous aurez peut-être besoin d'utiliser des
   options de ligne de commande spécifiques aux threads pour compiler
   votre code client.
  </p></div></div></body></html>