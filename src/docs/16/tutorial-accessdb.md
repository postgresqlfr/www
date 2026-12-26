<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>1.4. Accéder à une base</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tutorial-createdb.html" title="1.3. Création d'une base de données" /><link rel="next" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-start.html">Démarrage</a></span> » <span class="breadcrumb-node">Accéder à une base</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-createdb.html" title="1.3. Création d'une base de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-start.html" title="Chapitre 1. Démarrage">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-sql.html" title="Chapitre 2. Le langage SQL">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">1.3. Création d'une base de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 2. Le langage <acronym class="acronym">SQL</acronym></td></tr></table></div><div class="sect1" id="TUTORIAL-ACCESSDB"><div class="titlepage"><div><div><h2 class="title" style="clear: both">1.4. Accéder à une base <a href="#TUTORIAL-ACCESSDB" class="id_link">#</a></h2></div></div></div><a id="id-1.4.3.5.2" class="indexterm"></a><p>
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
   </p></div></div></body></html>