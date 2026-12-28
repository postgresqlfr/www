---
title: "36.10. Traiter des Programmes en SQL Embarqué"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">Traiter des Programmes en SQL Embarqué</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-process.html">18</a> / <a href="../17/ecpg-process.html">17</a> / <a href="../16/ecpg-process.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="ecpg-preproc.html" title="36.9. Directives de Préprocesseur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 36.9. Directives de Préprocesseur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/ecpg-process.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ecpg-library.html" title="36.11. Fonctions de la Librairie">36.11. Fonctions de la Librairie <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 36\.10\. Traiter des Programmes en SQL Embarqué { id="ECPG-PROCESS" }

<div class="pgContent"><p>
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="ecpg-preproc.html" title="36.9. Directives de Préprocesseur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 36.9. Directives de Préprocesseur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/ecpg-process.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ecpg-library.html" title="36.11. Fonctions de la Librairie">36.11. Fonctions de la Librairie <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/ecpg-process.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ecpg.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
