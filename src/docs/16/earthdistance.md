<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>F.15. earthdistance -- calculer les distances circulaires</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="dict-xsyn.html" title="F.14. dict_xsyn -- dictionnaire d'exemple pour la recherche de synonymes avec la recherche plein texte" /><link rel="next" href="file-fdw.html" title="F.16. file_fdw -- accéder aux fichiers de données sur le système de fichiers du serveur" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">earthdistance  --  calculer les distances circulaires</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="dict-xsyn.html" title="F.14. dict_xsyn  --  dictionnaire d'exemple pour la recherche de&#10; synonymes avec la recherche plein texte">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="file-fdw.html" title="F.16. file_fdw  --  accéder aux fichiers de données sur le système de&#10;  fichiers du serveur">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.14. dict_xsyn  --  dictionnaire d'exemple pour la recherche de
 synonymes avec la recherche plein texte </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> F.16. file_fdw  --  accéder aux fichiers de données sur le système de
  fichiers du serveur</td></tr></table></div><div class="sect1" id="EARTHDISTANCE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">F.15. earthdistance  --  calculer les distances circulaires <a href="#EARTHDISTANCE" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="earthdistance.html#EARTHDISTANCE-CUBE-BASED">F.15.1. Distances sur Terre à partir de cubes</a></span></dt><dt><span class="sect2"><a href="earthdistance.html#EARTHDISTANCE-POINT-BASED">F.15.2. Distances sur Terre à partir de points</a></span></dt></dl></div><a id="id-1.11.7.26.2" class="indexterm"></a><p>
  Le module <code class="filename">earthdistance</code> fournit deux approches
  différentes pour calculer de grandes distances circulaires à la surface de la
  Terre. La première dépend du module <code class="filename">cube</code>.
  La seconde est basée sur le type de données interne <code class="type">point</code> et
  utilise longitude et latitude pour les coordonnées.
 </p><p>
  Dans ce module, la Terre est supposée parfaitement sphérique (si cette
  hypothèse n'est pas acceptable, le projet <span class="application"><a class="ulink" href="https://postgis.net/" target="_top">PostGIS</a></span>
  doit être considéré.)
 </p><p>
  Le module <code class="filename">cube</code> doit être installé avant que
  <code class="filename">earthdistance</code> ne puisse l'être (bien que vous pouvez
  utiliser la clause <code class="literal">CASCADE</code> de <code class="command">CREATE
   EXTENSION</code> pour installer les deux en une seule commande).
 </p><div class="caution"><h3 class="title">Attention</h3><p>
   Il est fortement recommandé que <code class="filename">earthdistance</code> et
   <code class="filename">cube</code> soient installés dans le même schéma et que ce
   schéma n'ait pas de droit CREATE donné à un utilisateur auquel on ne ferait
   pas confiance. Sinon, il existe un risque au moment de l'installation pour
   que le schéma de <code class="filename">earthdistance</code> contienne des objets
   définis par un utilisateur hostile. De plus, lors de l'utilisation des
   fonctions de <code class="filename">earthdistance</code> après l'installation, le
   chemin de recherche entier devrait contenir seulement les schémas de
   confiance.
  </p></div><div class="sect2" id="EARTHDISTANCE-CUBE-BASED"><div class="titlepage"><div><div><h3 class="title">F.15.1. Distances sur Terre à partir de cubes <a href="#EARTHDISTANCE-CUBE-BASED" class="id_link">#</a></h3></div></div></div><p>
   Les données sont stockées dans des cubes qui sont des points (les coins sont
   identiques), les trois coordonnées représentant la distance x, y et z au
   centre de la Terre. Un <a class="glossterm" href="glossary.html#GLOSSARY-DOMAIN"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-DOMAIN" title="Domain">domaine</a></em></a> <code class="type">earth</code> sur le type
   <code class="type">cube</code> est fourni. Il inclut des contraintes de vérification pour
   que la valeur respecte ces restrictions et reste raisonnablement proche de la
   surface réelle de la Terre.
  </p><p>
   Le rayon de la Terre, obtenu à partir de la fonction
   <code class="function">earth()</code>, est donné en mètres. Il est toutefois
   possible de modifier le module pour changer l'unité, ou pour utiliser une
   autre valeur de rayon.
  </p><p>
   Ce paquet peut être appliqué aux bases de données d'astronomie. Les
   astronomes peuvent modifier <code class="function">earth()</code> pour
   que le rayon renvoyé soit <code class="literal">180/pi()</code>, de sorte que
   les distances soient en degrés.
  </p><p>
   Les fonctions acceptent latitude et longitude en entrée
   et en sortie (en degrés), calculent la distance circulaire entre deux
   points et permettent de préciser facilement une boîte utilisable par les
   recherches par index.
  </p><p>
   Les fonctions fournies sont montrées dans
   <a class="xref" href="earthdistance.html#EARTHDISTANCE-CUBE-FUNCTIONS" title="Tableau F.5. Fonctions earthdistance par cubes">Tableau F.5</a>.
  </p><div class="table" id="EARTHDISTANCE-CUBE-FUNCTIONS"><p class="title"><strong>Tableau F.5. Fonctions earthdistance par cubes</strong></p><div class="table-contents"><table class="table" summary="Fonctions earthdistance par cubes" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Fonction
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.26.7.7.2.2.1.1.1.1" class="indexterm"></a>
        <code class="function">earth</code> ()
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Renvoie le rayon estimé de la Terre.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.26.7.7.2.2.2.1.1.1" class="indexterm"></a>
        <code class="function">sec_to_gc</code> ( <code class="type">float8</code> )
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Convertit la distance en ligne droite (sécant) entre deux
        points à la surface de la Terre en distance circulaire.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.26.7.7.2.2.3.1.1.1" class="indexterm"></a>
        <code class="function">gc_to_sec</code> ( <code class="type">float8</code> )
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Convertit la distance circulaire entre deux points à la surface
        de la Terre en une distance en ligne droite (sécant).
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.26.7.7.2.2.4.1.1.1" class="indexterm"></a>
        <code class="function">ll_to_earth</code> ( <code class="type">float8</code>, <code class="type">float8</code> )
        → <code class="returnvalue">earth</code>
       </p>
       <p>
        Renvoie l'emplacement d'un point à la surface de la Terre étant
        données sa latitude (argument 1) et sa longitude (argument 2) en degrés.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.26.7.7.2.2.5.1.1.1" class="indexterm"></a>
        <code class="function">latitude</code> ( <code class="type">earth</code> )
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Renvoie la latitude en degrés d'un point à la surface de la
        Terre.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.26.7.7.2.2.6.1.1.1" class="indexterm"></a>
        <code class="function">longitude</code> ( <code class="type">earth</code> )
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Renvoie la longitude en degrés d'un point à la surface de la
        Terre.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.26.7.7.2.2.7.1.1.1" class="indexterm"></a>
        <code class="function">earth_distance</code> ( <code class="type">earth</code>, <code class="type">earth</code> )
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Renvoie la distance circulaire entre deux points à la surface
        de la Terre.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.26.7.7.2.2.8.1.1.1" class="indexterm"></a>
        <code class="function">earth_box</code> ( <code class="type">earth</code>, <code class="type">float8</code> )
        → <code class="returnvalue">cube</code>
       </p>
       <p>
        Renvoie une boîte autorisant une recherche par index avec
        l'opérateur <code class="literal">@&gt;</code> du type cube pour les
        points situés au maximum à une distance circulaire donnée d'un
        emplacement. Certains points de cette boîte sont plus éloignés que
        la distance circulaire indiquée. Une deuxième vérification utilisant
        <code class="function">earth_distance</code> doit, donc, être incluse dans la requête.
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div><div class="sect2" id="EARTHDISTANCE-POINT-BASED"><div class="titlepage"><div><div><h3 class="title">F.15.2. Distances sur Terre à partir de points <a href="#EARTHDISTANCE-POINT-BASED" class="id_link">#</a></h3></div></div></div><p>
   La seconde partie du module se fonde sur la représentation des emplacements
   sur Terre comme valeurs de type <code class="type">point</code>, pour lesquelles
   le premier composant représente la longitude en degrés, et
   le second la latitude en degrés. Les points ont la forme (longitude,
   latitude) et non l'inverse, car intuitivement, la longitude se compare
   à l'axe X, la latitude à l'axe Y.
  </p><p>
   Un opérateur unique est fourni, il est indiqué dans
   <a class="xref" href="earthdistance.html#EARTHDISTANCE-POINT-OPERATORS" title="Tableau F.6. Opérateurs earthdistance par points">Tableau F.6</a>.
  </p><div class="table" id="EARTHDISTANCE-POINT-OPERATORS"><p class="title"><strong>Tableau F.6. Opérateurs earthdistance par points</strong></p><div class="table-contents"><table class="table" summary="Opérateurs earthdistance par points" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Opérateur
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <code class="type">point</code> <code class="literal">&lt;@&gt;</code> <code class="type">point</code>
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Donne la distance en miles entre deux points à la surface de
        la Terre.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Contrairement à la partie fondée sur <code class="type">cube</code>, les unités
   ne sont pas modifiables : une modification de la fonction
   <code class="function">earth()</code> n'affecte pas les résultats de l'opérateur.
  </p><p>
   La représentation longitude/latitude a pour inconvénient d'obliger à tenir
   compte des conditions particulières près des pôles et près des longitudes de
   +/- 180 degrés. La représentation par <code class="type">cube</code> évite ces
   discontinuités.
  </p></div></div></div></body></html>