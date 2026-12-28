---
title: "F.14. dict_xsyn -- dictionnaire d'exemple pour la recherche de synonymes avec la recherche plein texte"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">dict_xsyn  --  dictionnaire d'exemple pour la recherche de
 synonymes avec la recherche plein texte</span><div class="supported-versions">Supported Versions: <a href="../18/dict-xsyn.html">18</a> / <a href="../17/dict-xsyn.html">17</a> / <strong>16</strong> / <a href="../15/dict-xsyn.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="dict-int.html" title="F.13. dict_int"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.13. dict_int</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/dict-xsyn.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="earthdistance.html" title="F.15. earthdistance  --  calculer les distances circulaires">F.15. earthdistance  --  calculer les distances circulaires <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## F\.14\. dict\_xsyn \-\- dictionnaire d'exemple pour la recherche de synonymes avec la recherche plein texte { id="DICT-XSYN" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="dict-xsyn.html#DICT-XSYN-CONFIG">F.14.1. Configuration</a></span></dt><dt><span class="sect2"><a href="dict-xsyn.html#DICT-XSYN-USAGE">F.14.2. Utilisation</a></span></dt></dl></div><a id="id-1.11.7.25.2" class="indexterm"></a><p>
  Le module <code class="filename">dict_xsyn</code> (<span class="foreignphrase"><em class="foreignphrase">Extended Synonym
   Dictionary</em></span>, dictionnaire étendu de
  synonymes) est un exemple de modèle de dictionnaire pour la recherche
  plein texte. Ce type de dictionnaire remplace des mots avec un ensemble
  de synonymes, ce qui rend possible la recherche d'un mot en utilisant
  un de ses synonymes.
 </p></div>

### F\.14\.1\. Configuration { id="DICT-XSYN-CONFIG" }

<div class="pgContent"><p>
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
  </p></div>

### F\.14\.2\. Utilisation { id="DICT-XSYN-USAGE" }

<div class="pgContent"><p>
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

   </p></div>

```sql
ALTER TEXT SEARCH CONFIGURATION english
    ALTER MAPPING FOR word, asciiword WITH xsyn, english_stem;
   
```

<div class="pgContent"><p>

  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="dict-int.html" title="F.13. dict_int"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.13. dict_int</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/dict-xsyn.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="earthdistance.html" title="F.15. earthdistance  --  calculer les distances circulaires">F.15. earthdistance  --  calculer les distances circulaires <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/dict-xsyn.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/dict-xsyn.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
