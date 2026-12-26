<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>33.3. Fichiers de comparaison de variants</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="regress-evaluation.html" title="33.2. Évaluation des tests" /><link rel="next" href="regress-tap.html" title="33.4. Tests TAP" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="regress.html">Tests de régression</a></span> » <span class="breadcrumb-node">Fichiers de comparaison de variants</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="regress-evaluation.html" title="33.2. Évaluation des tests">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="regress.html" title="Chapitre 33. Tests de régression">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="regress-tap.html" title="33.4. Tests TAP">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">33.2. Évaluation des tests </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 33.4. Tests TAP</td></tr></table></div><div class="sect1" id="REGRESS-VARIANT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">33.3. Fichiers de comparaison de variants <a href="#REGRESS-VARIANT" class="id_link">#</a></h2></div></div></div><p>
      Comme certains de ces tests produisent de façon inhérente des résultats
      dépendants de l'environnement, nous avons fourni des moyens de spécifier
      des fichiers résultats alternatifs <span class="quote">« <span class="quote">attendus</span> »</span>. Chaque test de
      régression peut voir plusieurs fichiers de comparaison affichant les
      résultats possibles sur différentes plateformes. Il existe deux mécanismes
      indépendants pour déterminer quel fichier de comparaison est utilisé pour
      chaque test.
     </p><p>
      Le premier mécanisme permet de sélectionner les fichiers de comparaison
      suivant des plateformes spécifiques. Le fichier de correspondance
      <code class="filename">src/test/regress/resultmap</code> définit le fichier de
      comparaison à utiliser pour chaque plateforme. Pour éliminer les tests
      <span class="quote">« <span class="quote">échoués</span> »</span> par erreur pour une plateforme particulière, vous
      choisissez ou vous créez un fichier variant de résultat, puis vous ajoutez
      une ligne au fichier <code class="filename">resultmap</code>.
     </p><p>
      Chaque ligne du fichier de correspondance est de la forme
      </p><pre class="synopsis">nomtest:sortie:modeleplateform=fichiercomparaison</pre><p>
    Le nom de tests est juste le nom du module de tests de régression
    particulier. La valeur en sortie indique le fichier à vérifier. Pour les
    tests de régression standards, c'est toujours <code class="literal">out</code>. La
    valeur correspond à l'extension de fichier du fichier en sortie. Le modèle
    de plateforme est un modèle dans le style des outils
    Unix <code class="command">expr</code> (c'est-à-dire une expression rationnelle avec une
    ancre implicite <code class="literal">^</code> au début). Il est testé avec le nom de
    plateforme affiche par <code class="command">config.guess</code>. Le nom du fichier de
    comparaison est le nom de base du fichier de comparaison substitué.
   </p><p>
    Par exemple : il manque à certains systèmes une fonction
    <code class="literal">strtof</code> qui fonctionne, pour laquelle notre
    contournement cause des erreurs d'arrondis dans le test de régression
    <code class="filename">float4</code>.
    Du coup, nous fournissons un fichier de comparaison
    variable, <code class="filename">float4-misrounded-input.out</code>, qui inclut les
    résultats attendus sur ces systèmes. Pour faire taire les messages
    d'<span class="quote">« <span class="quote">échec</span> »</span> erronés sur les plateformes
    <span class="systemitem">Cygwin</span>, <code class="filename">resultmap</code> inclut
</p><pre class="programlisting">float4:out:.*-.*-cygwin.*=float4-misrounded-input.out</pre><p>
    qui se déclenche sur toute machine où la sortie de
    <code class="command">config.guess</code> correspond à
    <code class="literal">.*-.*-cygwin.*</code>. D'autres lignes dans
    <code class="filename">resultmap</code> sélectionnent le fichier de comparaison variable pour
    les autres plateformes si c'est approprié.
   </p><p>
    Le second mécanisme de sélection des fichiers de comparaison variants est
    bien plus automatique : il utilise simplement la <span class="quote">« <span class="quote">meilleure
    correspondance</span> »</span> parmi les différents fichiers de comparaison fournis.
    Le script pilote des tests de régression considère le fichier de comparaison
    standard pour un test, <code class="literal"><em class="replaceable"><code>nomtest</code></em>.out</code>, et les
    fichiers variants nommés
    <code class="literal"><em class="replaceable"><code>nomtest</code></em>_<em class="replaceable"><code>chiffre</code></em>.out</code>
    (où <em class="replaceable"><code>chiffre</code></em> est un seul chiffre compris entre
    <code class="literal">0</code> et <code class="literal">9</code>). Si un tel fichier établit une
    correspondance exacte, le test est considéré réussi ; sinon, celui qui
    génère la plus petite différence est utilisé pour créer le rapport d'échec.
    (Si <code class="filename">resultmap</code> inclut une entrée pour le test
    particulier, alors le <em class="replaceable"><code>nomtest</code></em> de base est le nom de
    substitut donné dans <code class="filename">resultmap</code>.)
   </p><p>
    Par exemple, pour le test <code class="literal">char</code>, le fichier de comparaison
    <code class="filename">char.out</code> contient des résultats qui sont attendus dans
    les locales <code class="literal">C</code> et <code class="literal">POSIX</code>, alors que le fichier
    <code class="filename">char_1.out</code> contient des résultats triés comme ils
    apparaissent dans plusieurs autres locales.
   </p><p>
    Le mécanisme de meilleure correspondance a été conçu pour se débrouiller
    avec les résultats dépendant de la locale mais il peut être utilisé dans
    toute situation où les résultats des tests ne peuvent pas être prédits
    facilement à partir de la plateforme seule. Une limitation de ce mécanisme
    est que le pilote test ne peut dire quelle variante est en fait
    <span class="quote">« <span class="quote">correcte</span> »</span> dans l'environnement en cours ; il récupèrera la
    variante qui semble le mieux fonctionner. Du coup, il est plus sûr
    d'utiliser ce mécanisme seulement pour les résultats variants que vous
    voulez considérer comme identiquement valides dans tous les contextes.
   </p></div></div></body></html>