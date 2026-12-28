---
title: "2. Bref historique de PostgreSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="preface.html">Préface</a></span> » <span class="breadcrumb-node">Bref historique de <span class="productname">PostgreSQL</span></span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/history.html">17</a> / <a href="../16/history.html">16</a> / <a href="../15/history.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="intro-whatis.html" title="1. Définition de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 1. Définition de PostgreSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="preface.html" title="Préface"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/history.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="notation.html" title="3. Conventions">3. Conventions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 2\. Bref historique de <span class="productname">PostgreSQL</span> { id="HISTORY" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="history.html#HISTORY-BERKELEY">2.1. Le projet <span class="productname">POSTGRES</span> à Berkeley</a></span></dt><dt><span class="sect2"><a href="history.html#HISTORY-POSTGRES95">2.2. <span class="productname">Postgres95</span></a></span></dt><dt><span class="sect2"><a href="history.html#HISTORY-POSTGRESQL">2.3. <span class="productname">PostgreSQL</span></a></span></dt></dl></div><a id="id-1.3.5.2" class="indexterm"></a><p>
  Le système de bases de données relationnelles objet
  <span class="productname">PostgreSQL</span> est issu de
  <span class="productname">POSTGRES</span>, programme écrit à l'Université de
  Californie à Berkeley. Après plus d'une vingtaine d'années de développement,
  <span class="productname">PostgreSQL</span> annonce être devenu la base de données
  libre de référence.
 </p><p>
  Une autre présentation de l'histoire est disponible dans le papier de Dr. Joe
  Hellerstein intitulé <span class="quote">« <span class="quote">Looking Back at Postgres</span> »</span>
  <a class="xref" href="biblio.html#HELL18">[hell18]</a>.
 </p></div>

### 2\.1\. Le projet <span class="productname">POSTGRES</span> à Berkeley { id="HISTORY-BERKELEY" }

<div class="pgContent"><p>
   Le projet <span class="productname">POSTGRES</span>, mené par le professeur
   Michael Stonebraker, était sponsorisé par le <acronym class="acronym">DARPA</acronym>
   (acronyme de <span class="foreignphrase"><em class="foreignphrase">Defense Advanced Research Projects
    Agency</em></span>), l'<acronym class="acronym">ARO</acronym> (acronyme de
   <span class="foreignphrase"><em class="foreignphrase">Army Research Office</em></span>), la
   <acronym class="acronym">NSF</acronym> (acronyme de <span class="foreignphrase"><em class="foreignphrase">National Science
    Foundation</em></span>) et ESL, Inc. Le développement de
   <span class="productname">POSTGRES</span> a débuté en 1986. Les concepts initiaux
   du système ont été présentés dans <a class="xref" href="biblio.html#STON86">[ston86]</a> et la définition
   du modèle de données initial apparut dans <a class="xref" href="biblio.html#ROWE87">[rowe87]</a>. Le
   système de règles fut décrit dans <a class="xref" href="biblio.html#STON87A">[ston87a]</a> et l'architecture
   du gestionnaire de stockage dans <a class="xref" href="biblio.html#STON87B">[ston87b]</a>.
  </p><p>
   Depuis, plusieurs versions majeures de <span class="productname">POSTGRES</span>
   ont vu le jour. La première <span class="quote">« <span class="quote">démo</span> »</span> devint opérationnelle en
   1987 et fut présentée en 1988 lors de la conférence
   <acronym class="acronym">ACM-SIGMOD</acronym>. La version 1, décrite dans <a class="xref" href="biblio.html#STON90A">[ston90a]</a>, fut livrée à quelques utilisateurs externes en juin
   1989. Suite à la critique du premier mécanisme de règles (<a class="xref" href="biblio.html#STON89">[ston89]</a>), celui-ci fut réécrit (<a class="xref" href="biblio.html#STON90B">[ston90b]</a>) pour
   la version 2, présentée en juin 1990. La version 3 apparut en 1991. Elle
   apporta le support de plusieurs gestionnaires de stockage, un exécuteur de
   requêtes amélioré et une réécriture du gestionnaire de règles. La plupart
   des versions qui suivirent, jusqu'à <span class="productname">Postgres95</span>
   (voir plus loin), portèrent sur la portabilité et la fiabilité.
  </p><p>
   <span class="productname">POSTGRES</span> fut utilisé dans plusieurs applications,
   en recherche et en production. On peut citer, par exemple : un système
   d'analyse de données financières, un programme de suivi des performances
   d'un moteur à réaction, une base de données de suivi d'astéroïdes, une base
   de données médicale et plusieurs systèmes d'informations géographiques.
   <span class="productname">POSTGRES</span> a aussi été utilisé comme support de
   formation dans plusieurs universités. Illustra Information Technologies
   (devenu
   <a class="ulink" href="https://www.ibm.com/analytics/informix" target="_top"><span class="productname">Informix</span></a>,
   maintenant détenu par <a class="ulink" href="https://www.ibm.com/" target="_top">IBM</a>) a repris
   le code et l'a commercialisé. Fin 1992, <span class="productname">POSTGRES</span>
   est devenu le gestionnaire de données principal du projet de calcul
   scientifique Sequoia 2000 décrit dans <a class="xref" href="biblio.html#STON92">[ston92]</a>.
  </p><p>
   La taille de la communauté d'utilisateurs doubla quasiment au cours de
   l'année 1993. De manière évidente, la maintenance du prototype et le support
   prenaient un temps considérable, temps qui aurait dû être employé à la
   recherche en bases de données. Dans un souci de réduction du travail de
   support, le projet <span class="productname">POSTGRES</span> de Berkeley se
   termina officiellement avec la version 4.2.
  </p></div>

### 2\.2\. <span class="productname">Postgres95</span> { id="HISTORY-POSTGRES95" }

<div class="pgContent"><p>
   En 1994, Andrew Yu et Jolly Chen ajoutèrent un interpréteur de langage SQL à
   <span class="productname">POSTGRES</span>. Sous le nouveau nom de
   <span class="productname">Postgres95</span>, le projet fut publié sur le Web comme
   descendant libre (Open Source) du code source initial de
   <span class="productname">POSTGRES</span>, version Berkeley.
  </p><p>
   Le code de <span class="productname">Postgres95</span> était écrit en pur C ANSI
   et réduit de 25%. De nombreux changements internes améliorèrent les
   performances et la maintenabilité. Les versions 1.0.x de
   <span class="productname">Postgres95</span> passèrent le Wisconsin Benchmark avec
   des performances meilleures de 30 à 50% par rapport à
   <span class="productname">POSTGRES</span>, version 4.2. À part les correctifs de
   bogues, les principales améliorations furent les suivantes :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      le langage PostQUEL est remplacé par <acronym class="acronym">SQL</acronym> (implémenté
      sur le serveur). (La bibliothèque d'interface <a class="link" href="libpq.html" title="Chapitre 32. libpq -- Bibliothèque C">libpq</a> a été nommée à partir du langage PostQUEL.)
      Les requêtes imbriquées n'ont pas été supportées avant
      <span class="productname">PostgreSQL</span> (voir plus loin), mais elles
      pouvaient être imitées dans <span class="productname">Postgres95</span> à
      l'aide de fonctions <acronym class="acronym">SQL</acronym> utilisateur ; les
      agrégats furent reprogrammés, la clause GROUP BY ajoutée ;
     </p></li><li class="listitem"><p>
      un nouveau programme, <span class="application">psql</span>, qui utilise
      <acronym class="acronym">GNU</acronym> <span class="application">Readline</span>, permet
      l'exécution interactive de requêtes SQL ; c'est la fin du programme
      <span class="application">monitor</span> ;
     </p></li><li class="listitem"><p>
      une nouvelle bibliothèque cliente, <code class="filename">libpgtcl</code>,
      supporte les programmes écrits en <acronym class="acronym">Tcl</acronym> ; un shell
      exemple, <code class="command">pgtclsh</code>, fournit de nouvelles commandes Tcl
      pour interfacer des programmes <span class="application">Tcl</span> avec
      <span class="productname">Postgres95</span> ;
     </p></li><li class="listitem"><p>
      l'interface de gestion des <span class="quote">« <span class="quote">Large Objects</span> »</span> est
      réécrite ; jusque-là, le seul mécanisme de stockage de ces objets
      passait par le système de fichiers Inversion («  Inversion file
      system  ») ; ce système est abandonné ;
     </p></li><li class="listitem"><p>
      le système de règles d'instance est supprimé ; les règles sont
      toujours disponibles en tant que règles de réécriture ;
     </p></li><li class="listitem"><p>
      un bref tutoriel présentant les possibilités du <acronym class="acronym">SQL</acronym>
      ainsi que celles spécifiques à <span class="productname">Postgres95</span>
      est distribué avec les sources ;
     </p></li><li class="listitem"><p>
      la version <acronym class="acronym">GNU</acronym> de make est utilisée pour la
      construction à la place de la version <acronym class="acronym">BSD</acronym> ;
      <span class="productname">Postgres95</span> peut également être compilé avec
      un <span class="productname">GCC</span> sans correctif (l'alignement des
      doubles est corrigé).
     </p></li></ul></div><p>
  </p></div>

### 2\.3\. <span class="productname">PostgreSQL</span> { id="HISTORY-POSTGRESQL" }

<div class="pgContent"><p>
   En 1996, le nom <span class="quote">« <span class="quote">Postgres95</span> »</span> commence à mal vieillir. Le nom
   choisi, <span class="productname">PostgreSQL</span>, souligne le lien entre
   <span class="productname">POSTGRES</span> et les versions suivantes qui intègrent
   le <acronym class="acronym">SQL</acronym>. En parallèle, la version est numérotée 6.0 pour
   reprendre la numérotation du projet <span class="productname">POSTGRES</span> de
   Berkeley.
  </p><p>
   <span class="productname">Postgres</span> est toujours considéré comme le nom
   officiel du projet, à la fois à cause de la tradition et parce que les gens
   le trouvent plus simple à prononcer <span class="productname">Postgres</span> que
   <span class="productname">PostgreSQL</span>.
  </p><p>
   Lors du développement de <span class="productname">Postgres95</span>, l'effort
   était axé sur l'identification et la compréhension des problèmes dans le
   code. Avec <span class="productname">PostgreSQL</span>, l'accent est mis sur les
   nouvelles fonctionnalités, sans pour autant abandonner les autres domaines.
  </p><p>
   L'historique de chaque version de <span class="productname">PostgreSQL</span> à
   partir de ce moment
   est disponible dans
   <a class="ulink" href="https://www.postgresql.org/docs/release/" target="_top">https://www.postgresql.org/docs/release/</a>.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="intro-whatis.html" title="1. Définition de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 1. Définition de PostgreSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="preface.html" title="Préface"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/history.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="notation.html" title="3. Conventions">3. Conventions <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/history.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/history.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
