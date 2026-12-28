---
title: "1.4. Accéder à une base"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-start.html">Démarrage</a></span> » <span class="breadcrumb-node">Accéder à une base</span><div class="supported-versions">Supported Versions: <a href="../18/tutorial-accessdb.html">18</a> / <a href="../17/tutorial-accessdb.html">17</a> / <strong>16</strong> / <a href="../15/tutorial-accessdb.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="tutorial-createdb.html" title="1.3. Création d&#x27;une base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 1.3. Création d&#x27;une base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-start.html" title="Chapitre 1. Démarrage"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/tutorial-accessdb.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL">Chapitre 2. Le langage SQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 1\.4\. Accéder à une base { id="TUTORIAL-ACCESSDB" }

<div class="pgContent"><a id="id-1.4.3.5.2" class="indexterm"></a><p>
    Une fois que vous avez créé la base, vous pouvez y accéder :

    </p><div class="itemizedlist"><ul class="itemizedlist compact" style="list-style-type: bullet; "><li class="listitem" style="list-style-type: disc"><p>
       Démarrez le programme en ligne de commande de
       <span class="productname">PostgreSQL</span>, appelé
       <span class="application"><em class="firstterm">psql</em></span>, qui vous permet
       de saisir, d'éditer et d'exécuter de manière interactive des commandes
       <acronym class="acronym">SQL</acronym>.
      </p></li><li class="listitem" style="list-style-type: disc"><p>
       Utilisez un outil existant avec une interface graphique comme
       <span class="application">pgAdmin</span> ou une suite bureautique avec un
       support <acronym class="acronym">ODBC</acronym> ou <acronym class="acronym">JDBC</acronym> pour créer
       et manipuler une base.  Ces possibilités ne sont pas couvertes dans ce
       tutoriel.
      </p></li><li class="listitem" style="list-style-type: disc"><p>
       Écrivez une application personnalisée en utilisant un des nombreux
       langages disponibles.  Ces possibilités sont davantage examinées dans la
       <a class="xref" href="client-interfaces.html" title="Partie IV. Interfaces client">Partie IV</a>.
      </p></li></ul></div><p>

    Vous aurez probablement besoin de lancer <code class="command">psql</code> pour
    essayer les exemples de ce tutoriel.  Pour cela, saisissez la commande
    suivante :
</p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>psql ma_base</code></strong></pre><p>
    Si vous n'indiquez pas le nom de la base, alors <code class="command">psql</code>
    utilisera par défaut le nom de votre compte utilisateur.  Vous avez déjà
    découvert ce principe dans la section précédente en utilisant
    <code class="command">createdb</code>.
   </p><p>
    Dans <code class="command">psql</code>, vous serez accueilli avec le message
    suivant :
</p><pre class="screen">psql (16.15)
Type "help" for help.

ma_base=&gt;</pre><p>
    <a id="id-1.4.3.5.4.3" class="indexterm"></a>
    La dernière ligne peut aussi être :
</p><pre class="screen">ma_base=#</pre><p>
    Cela veut dire que vous êtes le superutilisateur de la base de données,
    ce qui est souvent le cas si vous avez installé
    <span class="productname">PostgreSQL</span> vous-même. Être superutilisateur
    ou administrateur signifie que vous n'êtes pas sujet aux contrôles d'accès.
    Concernant ce tutoriel, cela n'a pas d'importance.
   </p><p>
    Si vous rencontrez des problèmes en exécutant <code class="command">psql</code>,
    alors retournez à la section précédente. Les diagnostics de
    <code class="command">psql</code> et de <code class="command">createdb</code> sont semblables.
    Si le dernier fonctionnait, alors le premier devrait fonctionner également.
   </p><p>
    La dernière ligne affichée par <code class="command">psql</code> est l'invite. Cela
    indique que <code class="command">psql</code> est à l'écoute et que vous pouvez
    saisir des requêtes <acronym class="acronym">SQL</acronym> dans l'espace de travail
    maintenu par <code class="command">psql</code>.  Essayez ces commandes :
    <a id="id-1.4.3.5.6.5" class="indexterm"></a>
</p><pre class="screen"><code class="prompt">ma_base=&gt;</code> <strong class="userinput"><code>SELECT version();</code></strong>
                                         version
------------------------------------------------------------------------------------------
 PostgreSQL 16.15 on x86_64-pc-linux-gnu, compiled by gcc (Debian 4.9.2-10) 4.9.2, 64-bit
(1 row)

<code class="prompt">ma_base=&gt;</code> <strong class="userinput"><code>SELECT current_date;</code></strong>
    date
------------
 2016-01-07
(1 row)

<code class="prompt">ma_base=&gt;</code> <strong class="userinput"><code>SELECT 2 + 2;</code></strong>
 ?column?
----------
        4
(1 row)</pre><p>
   </p><p>
    Le programme <code class="command">psql</code> dispose d'un certain nombre de
    commandes internes qui ne sont pas des commandes SQL. Elles commencent avec
    le caractère antislash (une barre oblique inverse,
    <span class="quote">« <span class="quote"><code class="literal">\</code></span> »</span>). Par exemple, vous pouvez obtenir de
    l'aide sur la syntaxe de nombreuses commandes <acronym class="acronym">SQL</acronym> de
    <span class="productname">PostgreSQL</span> en exécutant :
</p><pre class="screen"><code class="prompt">ma_base=&gt;</code> <strong class="userinput"><code>\h</code></strong></pre><p>
   </p><p>
    Pour sortir de <code class="command">psql</code>, saisissez :
</p><pre class="screen"><code class="prompt">ma_base=&gt;</code> <strong class="userinput"><code>\q</code></strong></pre><p>
    et <code class="command">psql</code> se terminera et vous ramènera à votre shell.
    Pour plus de commandes internes, saisissez <code class="literal">\?</code> à
    l'invite de <code class="command">psql</code>. Les possibilités complètes de
    <code class="command">psql</code> sont documentées dans <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a>.
    Dans ce tutoriel, nous ne verrons pas ces caractéristiques explicitement,
    mais vous pouvez les utiliser vous-même quand cela vous est utile.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="tutorial-createdb.html" title="1.3. Création d&#x27;une base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 1.3. Création d&#x27;une base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-start.html" title="Chapitre 1. Démarrage"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/tutorial-accessdb.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL">Chapitre 2. Le langage SQL <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/tutorial-accessdb.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/start.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
