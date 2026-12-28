---
title: "F.14. earthdistance -- calculer les distances circulaires"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">earthdistance  --  calculer les distances circulaires</span><div class="supported-versions">Supported Versions: <a href="../18/earthdistance.html">18</a> / <strong>17</strong> / <a href="../16/earthdistance.html">16</a> / <a href="../15/earthdistance.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="dict-xsyn.html" title="F.13. dict_xsyn  --  dictionnaire d&#x27;exemple pour la recherche de
 synonymes avec la recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.13. dict_xsyn  --  dictionnaire d&#x27;exemple pour la recherche de
 synonymes avec la recherche plein texte</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/earthdistance.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="file-fdw.html" title="F.15. file_fdw  --  accéder aux fichiers de données sur le système de
  fichiers du serveur">F.15. file_fdw  --  accéder aux fichiers de données sur le système de
  fichiers du serveur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.14\. earthdistance \-\- calculer les distances circulaires { id="EARTHDISTANCE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="earthdistance.html#EARTHDISTANCE-CUBE-BASED">F.14.1. Distances sur Terre à partir de cubes</a></span></dt><dt><span class="sect2"><a href="earthdistance.html#EARTHDISTANCE-POINT-BASED">F.14.2. Distances sur Terre à partir de points</a></span></dt></dl></div><a id="id-1.11.7.25.2" class="indexterm"></a><p>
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
  </p></div></div>

### F\.14\.1\. Distances sur Terre à partir de cubes { id="EARTHDISTANCE-CUBE-BASED" }

<div class="pgContent"><p>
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
   <a class="xref" href="earthdistance.html#EARTHDISTANCE-CUBE-FUNCTIONS" title="Tableau F.4. Fonctions earthdistance par cubes">Tableau F.4</a>.
  </p><div class="table" id="EARTHDISTANCE-CUBE-FUNCTIONS"><p class="title"><strong>Tableau F.4. Fonctions earthdistance par cubes</strong></p><div class="table-contents"><table class="table" summary="Fonctions earthdistance par cubes" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
        Fonction
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.25.7.7.2.2.1.1.1.1" class="indexterm"></a>
        <code class="function">earth</code> ()
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Renvoie le rayon estimé de la Terre.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.25.7.7.2.2.2.1.1.1" class="indexterm"></a>
        <code class="function">sec_to_gc</code> ( <code class="type">float8</code> )
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Convertit la distance en ligne droite (sécant) entre deux
        points à la surface de la Terre en distance circulaire.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.25.7.7.2.2.3.1.1.1" class="indexterm"></a>
        <code class="function">gc_to_sec</code> ( <code class="type">float8</code> )
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Convertit la distance circulaire entre deux points à la surface
        de la Terre en une distance en ligne droite (sécant).
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.25.7.7.2.2.4.1.1.1" class="indexterm"></a>
        <code class="function">ll_to_earth</code> ( <code class="type">float8</code>, <code class="type">float8</code> )
        → <code class="returnvalue">earth</code>
       </p>
       <p>
        Renvoie l'emplacement d'un point à la surface de la Terre étant
        données sa latitude (argument 1) et sa longitude (argument 2) en degrés.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.25.7.7.2.2.5.1.1.1" class="indexterm"></a>
        <code class="function">latitude</code> ( <code class="type">earth</code> )
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Renvoie la latitude en degrés d'un point à la surface de la
        Terre.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.25.7.7.2.2.6.1.1.1" class="indexterm"></a>
        <code class="function">longitude</code> ( <code class="type">earth</code> )
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Renvoie la longitude en degrés d'un point à la surface de la
        Terre.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.25.7.7.2.2.7.1.1.1" class="indexterm"></a>
        <code class="function">earth_distance</code> ( <code class="type">earth</code>, <code class="type">earth</code> )
        → <code class="returnvalue">float8</code>
       </p>
       <p>
        Renvoie la distance circulaire entre deux points à la surface
        de la Terre.
       </p></td></tr><tr><td class="func_table_entry"><p class="func_signature">
        <a id="id-1.11.7.25.7.7.2.2.8.1.1.1" class="indexterm"></a>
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
       </p></td></tr></tbody></table></div></div><br class="table-break" /></div>

### F\.14\.2\. Distances sur Terre à partir de points { id="EARTHDISTANCE-POINT-BASED" }

<div class="pgContent"><p>
   La seconde partie du module se fonde sur la représentation des emplacements
   sur Terre comme valeurs de type <code class="type">point</code>, pour lesquelles
   le premier composant représente la longitude en degrés, et
   le second la latitude en degrés. Les points ont la forme (longitude,
   latitude) et non l'inverse, car intuitivement, la longitude se compare
   à l'axe X, la latitude à l'axe Y.
  </p><p>
   Un opérateur unique est fourni, il est indiqué dans
   <a class="xref" href="earthdistance.html#EARTHDISTANCE-POINT-OPERATORS" title="Tableau F.5. Opérateurs earthdistance par points">Tableau F.5</a>.
  </p><div class="table" id="EARTHDISTANCE-POINT-OPERATORS"><p class="title"><strong>Tableau F.5. Opérateurs earthdistance par points</strong></p><div class="table-contents"><table class="table" summary="Opérateurs earthdistance par points" border="1"><colgroup><col /></colgroup><thead><tr><th class="func_table_entry"><p class="func_signature">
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="dict-xsyn.html" title="F.13. dict_xsyn  --  dictionnaire d&#x27;exemple pour la recherche de
 synonymes avec la recherche plein texte"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.13. dict_xsyn  --  dictionnaire d&#x27;exemple pour la recherche de
 synonymes avec la recherche plein texte</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/earthdistance.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="file-fdw.html" title="F.15. file_fdw  --  accéder aux fichiers de données sur le système de
  fichiers du serveur">F.15. file_fdw  --  accéder aux fichiers de données sur le système de
  fichiers du serveur <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/earthdistance.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/earthdistance.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
