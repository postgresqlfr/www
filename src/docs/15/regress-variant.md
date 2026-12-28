---
title: "33.3. Fichiers de comparaison de variants"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="regress.html">Tests de régression</a></span> » <span class="breadcrumb-node">Fichiers de comparaison de variants</span><div class="supported-versions">Supported Versions: <a href="../18/regress-variant.html">18</a> / <a href="../17/regress-variant.html">17</a> / <a href="../16/regress-variant.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="regress-evaluation.html" title="33.2. Évaluation des tests"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 33.2. Évaluation des tests</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="regress.html" title="Chapitre 33. Tests de régression"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/regress-variant.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="regress-tap.html" title="33.4. Tests TAP">33.4. Tests TAP <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 33\.3\. Fichiers de comparaison de variants { id="REGRESS-VARIANT" }

<div class="pgContent"><p>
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
    <span class="systemitem">HP-UX 10</span>, <code class="filename">resultmap</code> inclut
</p><pre class="programlisting">+float4:out:hppa.*-hp-hpux10.*=float4-misrounded-input.out</pre><p>
    qui se déclenche sur toute machine où la sortie de
    <code class="command">config.guess</code> correspond à
    <code class="literal">hppa.*-hp-hpux10.*</code>. D'autres lignes dans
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
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="regress-evaluation.html" title="33.2. Évaluation des tests"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 33.2. Évaluation des tests</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="regress.html" title="Chapitre 33. Tests de régression"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/regress-variant.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="regress-tap.html" title="33.4. Tests TAP">33.4. Tests TAP <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/regress-variant.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/regress.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
