<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.13. dict_int</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="contrib-dblink-build-sql-update.html" title="dblink_build_sql_update" /><link rel="next" href="dict-xsyn.html" title="F.14. dict_xsyn -- dictionnaire d'exemple pour la recherche de synonymes avec la recherche plein texte" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">dict_int</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="contrib-dblink-build-sql-update.html" title="dblink_build_sql_update">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="dict-xsyn.html" title="F.14. dict_xsyn  --  dictionnaire d'exemple pour la recherche de&#10; synonymes avec la recherche plein texte">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">dblink_build_sql_update </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.14. dict_xsyn  --  dictionnaire d'exemple pour la recherche de
 synonymes avec la recherche plein texte</td></tr></table></div><div class="sect1" id="DICT-INT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.13. dict_int <a href="#DICT-INT" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="dict-int.html#DICT-INT-CONFIG">F.13.1. Configuration</a></span></dt><dt><span class="sect2"><a href="dict-int.html#DICT-INT-USAGE">F.13.2. Utilisation</a></span></dt></dl></div><a id="id-1.11.7.24.2" class="indexterm"></a><p>
  <code class="filename">dict_int</code> est un exemple de modèle de dictionnaire pour
  la recherche plein texte. La création de ce dictionnaire a été motivée par la
  volonté de pouvoir contrôler l'indexage d'entiers (signés et non signés),
  pour permettre à de tels nombres d'être indexés sans
  grossissement excessif du nombre de mots uniques, ce qui affecte
  grandement la performance de la recherche.
 </p><p>
  Ce module est considéré comme <span class="quote">« <span class="quote">trusted</span> »</span>, ce qui signifie qu'il
  peut être installé par des utilisateurs simples (sans attribut
  <code class="literal">SUPERUSER</code>) et qui ont l'attribut <code class="literal">CREATE</code>
  sur la base de données courante.
 </p><div class="sect2" id="DICT-INT-CONFIG"><div class="titlepage"><div><div><h3 class="title">F.13.1. Configuration <a href="#DICT-INT-CONFIG" class="id_link">#</a></h3></div></div></div><p>
   Le dictionnaire accepte trois options :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     le paramètre <code class="literal">maxlen</code> indique le nombre maximum de
     chiffres autorisés dans un mot de type entier. La valeur par défaut
     est 6 ;
    </p></li><li class="listitem"><p>
     Le paramètre <code class="literal">rejectlong</code> précise si un entier trop
     long doit être tronqué ou ignoré. Si <code class="literal">rejectlong</code> vaut
     <code class="literal">false</code> (valeur par défaut), le dictionnaire renvoie
     les <code class="literal">maxlen</code> premiers chiffres de l'entier. Si
     <code class="literal">rejectlong</code> vaut <code class="literal">true</code>, le
     dictionnaire traite l'entier comme un terme courant, l'entier n'est
     donc pas indexé. Cela signifie aussi qu'un tel nombre ne peut
     pas être recherché.
    </p></li><li class="listitem"><p>
     Le paramètre <code class="literal">absval</code> spécifie si les signes
     <span class="quote">« <span class="quote"><code class="literal">+</code></span> »</span> ou <span class="quote">« <span class="quote"><code class="literal">-</code></span> »</span>
     au début doivent être supprimés des entiers. Par défaut, la valeur est
     <code class="literal">false</code>. Quand la valeur vaut <code class="literal">true</code>, le signe
     est supprimé avant que <code class="literal">maxlen</code> soit appliquée.
    </p></li></ul></div></div><div class="sect2" id="DICT-INT-USAGE"><div class="titlepage"><div><div><h3 class="title">F.13.2. Utilisation <a href="#DICT-INT-USAGE" class="id_link">#</a></h3></div></div></div><p>
   Installer l'extension <code class="literal">dict_int</code> crée un modèle de recherche plein
   texte <code class="literal">intdict_template</code> et un dictionnaire
   <code class="literal">intdict</code> basé sur ce dernier avec les paramètres par
   défaut. Les paramètres peuvent être modifiés, par exemple :

   </p><pre class="programlisting">
mabase# ALTER TEXT SEARCH DICTIONARY intdict (MAXLEN = 4, REJECTLONG = true);
ALTER TEXT SEARCH DICTIONARY
   </pre><p>

   ou créez de nouveaux dictionnaires à partir du modèle.
  </p><p>
   Pour tester le dictionnaire :

   </p><pre class="programlisting">
mydb# select ts_lexize('intdict', '12345678');
 ts_lexize
-----------
 {123456}
   </pre><p>

   mais une utilisation réelle nécessite de l'inclure dans une configuration
   de recherche plein texte comme celle décrite dans <a class="xref" href="textsearch.html" title="Chapitre 12. Recherche plein texte">Chapitre 12</a>. Cela peut ressembler à ceci :

   </p><pre class="programlisting">
ALTER TEXT SEARCH CONFIGURATION english
    ALTER MAPPING FOR int, uint WITH intdict;
   </pre><p>

  </p></div></div></div></body></html>