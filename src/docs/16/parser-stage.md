---
title: "52.3. Étape d'analyse"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="overview.html">Présentation des mécanismes internes de PostgreSQL</a></span> » <span class="breadcrumb-node">Étape d'analyse</span><div class="supported-versions">Supported Versions: <a href="../18/parser-stage.html">18</a> / <a href="../17/parser-stage.html">17</a> / <strong>16</strong> / <a href="../15/parser-stage.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="connect-estab.html" title="52.2. Établissement des connexions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 52.2. Établissement des connexions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="overview.html" title="Chapitre 52. Présentation des mécanismes internes de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/parser-stage.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="rule-system.html" title="52.4. Système de règles de PostgreSQL">52.4. Système de règles de PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 52\.3\. Étape d'analyse { id="PARSER-STAGE" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="parser-stage.html#PARSER-STAGE-PARSER">52.3.1. Analyseur</a></span></dt><dt><span class="sect2"><a href="parser-stage.html#PARSER-STAGE-TRANSFORMATION-PROCESS">52.3.2. Processus de transformation</a></span></dt></dl></div><p>
   L'<em class="firstterm">étape d'analyse</em> est constituée de deux parties :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      l'<em class="firstterm">analyseur</em>, défini dans
      <code class="filename">gram.y</code> et <code class="filename">scan.l</code>, est construit
      en utilisant les outils Unix <span class="application">bison</span> et
      <span class="application">flex</span> ;
     </p></li><li class="listitem"><p>
      le <em class="firstterm">processus de transformation</em> fait des
      modifications et des ajouts aux structures de données renvoyées par
      l'analyseur.
     </p></li></ul></div><p>
  </p></div>

### 52\.3\.1\. Analyseur { id="PARSER-STAGE-PARSER" }

<div class="pgContent"><p>
    L'analyseur doit vérifier que la syntaxe de la chaîne de la requête
    (arrivant comme un texte) est valide. Si la syntaxe est correcte, un
    <em class="firstterm">arbre d'analyse</em> est construit et renvoyé, sinon
    une erreur est retournée. Les analyseur et vérificateur syntaxiques sont
    développés à l'aide des outils Unix bien connus
    <span class="application">bison</span> et <span class="application">flex</span>.
   </p><p>
    L'<em class="firstterm">analyseur lexical</em>, défini dans le fichier
    <code class="filename">scan.l</code>, est responsable de la reconnaissance des
    <em class="firstterm">identificateurs</em>, des <em class="firstterm">mots clés
     SQL</em>, etc. Pour chaque mot clé ou identificateur trouvé, un
    <em class="firstterm">jeton</em> est engendré et renvoyé à l'analyseur.
   </p><p>
    L'analyseur est défini dans le fichier <code class="filename">gram.y</code> et
    consiste en un ensemble de <em class="firstterm">règles de grammaire</em> et
    en des <em class="firstterm">actions</em> à exécuter lorsqu'une règle est
    découverte. Le code des actions (qui est en langage C) est utilisé pour
    construire l'arbre d'analyse.
   </p><p>
    Le fichier <code class="filename">scan.l</code> est transformé en fichier source C
    <code class="filename">scan.c</code> en utilisant le programme
    <span class="application">flex</span> et <code class="filename">gram.y</code> est
    transformé en <code class="filename">gram.c</code> en utilisant
    <span class="application">bison</span>. Après avoir réalisé ces transformations,
    un compilateur C normal peut être utilisé pour créer l'analyseur. Il
    est inutile de modifier les fichiers C engendrés car ils sont écrasés
    à l'appel suivant de <span class="application">flex</span> ou
    <span class="application">bison</span>.

    </p><div class="note"><h3 class="title">Note</h3><p>
      Les transformations et compilations mentionnées sont normalement
      réalisées automatiquement en utilisant les
      <em class="firstterm">makefile</em> distribués avec les sources de
      <span class="productname">PostgreSQL</span>.
     </p></div><p>
   </p><p>
    La description détaillée de <span class="application">bison</span> ou des règles
    de grammaire données dans <code class="filename">gram.y</code> dépasse le cadre
    de ce manuel. Il existe de nombreux livres et documentations en
    relation avec <span class="application">flex</span> et
    <span class="application">bison</span>. Il est préférable d'être familier avec
    <span class="application">bison</span> avant de commencer à étudier la grammaire
    donnée dans <code class="filename">gram.y</code>, au risque de ne rien y
    comprendre.
   </p></div>

### 52\.3\.2\. Processus de transformation { id="PARSER-STAGE-TRANSFORMATION-PROCESS" }

<div class="pgContent"><p>
    L'étape d'analyse crée un arbre d'analyse qui n'utilise que les règles
    fixes de la structure syntaxique de SQL. Il ne fait aucune recherche dans
    les catalogues système. Il n'y a donc aucune possibilité de comprendre
    la sémantique détaillée des opérations demandées. Lorsque l'analyseur
    a fini, le <em class="firstterm">processus de transformation</em> prend
    en entrée l'arbre résultant de l'analyseur et réalise l'interprétation
    sémantique nécessaire pour connaître les tables, fonctions et opérateurs
    référencés par la requête. La structure de données construite pour
    représenter cette information est appelée l'<em class="firstterm">arbre de
     requête</em>.
   </p><p>
    La séparation de l'analyse brute et de l'analyse sémantique
    résulte du fait que les recherches des catalogues système ne peuvent
    se dérouler qu'à l'intérieur d'une transaction. Or, il n'est pas
    nécessaire de commencer une transaction dès la réception d'une requête.
    L'analyse brute est suffisante pour identifier les commandes de contrôle
    des transactions (<code class="command">BEGIN</code>, <code class="command">ROLLBACK</code>,
    etc.). Elles peuvent de plus être correctement exécutées sans
    analyse complémentaire. Lorsqu'il est établi qu'une vraie requête doit
    être gérée (telle que <code class="command">SELECT</code> ou
    <code class="command">UPDATE</code>), une nouvelle transaction est démarrée si
    aucune n'est déjà en cours. Ce n'est qu'à ce moment-là que le processus
    de transformation peut être invoqué.
   </p><p>
    La plupart du temps, l'arbre d'une requête créé par le processus de
    transformation a une structure similaire à l'arbre d'analyse brute
    mais, dans le détail, de nombreuses différences existent.
    Par exemple, un nœud
    <code class="structname">FuncCall</code> dans l'arbre d'analyse représente quelque chose qui
    ressemble syntaxiquement à l'appel d'une fonction. Il peut être transformé
    soit en nœud <code class="structname">FuncExpr</code>, soit en nœud
    <code class="structname">Aggref</code>, selon que le nom référencé est une fonction
    ordinaire ou une fonction d'agrégat. De même, des informations sur les
    types de données réels des colonnes et des résultats sont ajoutées à
    l'arbre de la requête.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="connect-estab.html" title="52.2. Établissement des connexions"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 52.2. Établissement des connexions</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="overview.html" title="Chapitre 52. Présentation des mécanismes internes de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/parser-stage.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="rule-system.html" title="52.4. Système de règles de PostgreSQL">52.4. Système de règles de PostgreSQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/parser-stage.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/arch-dev.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
