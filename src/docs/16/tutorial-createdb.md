<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>1.3. Création d'une base de données</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tutorial-arch.html" title="1.2. Concepts architecturaux de base" /><link rel="next" href="tutorial-accessdb.html" title="1.4. Accéder à une base" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-start.html">Démarrage</a></span> » <span class="breadcrumb-node">Création d'une base de données</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-arch.html" title="1.2. Concepts architecturaux de base">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-start.html" title="Chapitre 1. Démarrage">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-accessdb.html" title="1.4. Accéder à une base">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">1.2. Concepts architecturaux de base </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 1.4. Accéder à une base</td></tr></table></div><div class="sect1" id="TUTORIAL-CREATEDB"><div class="titlepage"><div><div><h2 class="title" style="clear: both">1.3. Création d'une base de données <a href="#TUTORIAL-CREATEDB" class="id_link">#</a></h2></div></div></div><a id="id-1.4.3.4.2" class="indexterm"></a><a id="id-1.4.3.4.3" class="indexterm"></a><p>
   Le premier test pour voir si vous pouvez accéder au serveur de bases de
   données consiste à essayer de créer une base. Un serveur
   <span class="productname">PostgreSQL</span> peut gérer plusieurs bases de données.
   Généralement, une base de données distincte est utilisée pour chaque projet
   ou pour chaque utilisateur.
  </p><p>
   Il est possible que votre administrateur ait déjà créé une base pour vous.
   Dans ce cas, vous pouvez omettre cette étape et aller directement à la
   prochaine section.
  </p><p>
   Pour créer une nouvelle base, nommée <code class="literal">ma_base</code> dans cet
   exemple, utilisez la commande suivante :
   </p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>createdb ma_base</code></strong></pre><p>
    Si cette commande ne fournit aucune réponse, cette étape est réussie et
    vous pouvez sauter le reste de cette section.
   </p><p>
    Si vous voyez un message similaire à :
</p><pre class="screen">createdb: command not found</pre><p>
    alors <span class="productname">PostgreSQL</span> n'a pas été installé
    correctement. Soit il n'a pas été installé du tout, soit le chemin système
    n'a pas été configuré pour l'inclure. Essayez d'appeler
    la commande avec le chemin absolu :
</p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>/usr/local/pgsql/bin/createdb ma_base</code></strong></pre><p>
    Le chemin sur votre serveur peut être différent. Contactez votre
    administrateur ou vérifiez dans les instructions d'installation pour
    corriger la commande.
   </p><p>
    Voici une autre réponse possible :
</p><pre class="screen">createdb: error: connection to server on socket "/tmp/.s.PGSQL.5432" failed: No such file or directory
        Is the server running locally and accepting connections on that socket?</pre><p>
    Cela signifie que le serveur n'était pas démarré, ou qu'il n'écoutait pas
    là où <code class="command">createdb</code> s'attendait à le contacter. Une fois encore,
    vérifiez les instructions d'installation ou consultez votre administrateur.
   </p><p>
    Voici encore une autre réponse possible :
</p><pre class="screen">createdb: error: connection to server on socket "/tmp/.s.PGSQL.5432" failed: FATAL:  role "joe" does not exist</pre><p>
    mais avec votre propre nom de connexion mentionné à la place de joe. Ceci
    survient si l'administrateur n'a pas créé de compte utilisateur
    <span class="productname">PostgreSQL</span> pour vous (les comptes utilisateurs
    <span class="productname">PostgreSQL</span> sont distincts de ceux du système
    d'exploitation). Si vous êtes l'administrateur, la lecture du <a class="xref" href="user-manag.html" title="Chapitre 22. Rôles de la base de données">Chapitre 22</a> vous expliquera comment créer de tels comptes. Vous
    aurez besoin de prendre l'identité de l'utilisateur du système
    d'exploitation sous lequel <span class="productname">PostgreSQL</span> a été
    installé (généralement <code class="literal">postgres</code>) pour créer le compte
    du premier utilisateur. Cela pourrait aussi signifier que vous avez un nom
    d'utilisateur <span class="productname">PostgreSQL</span> qui est différent de
    celui de votre compte utilisateur du système d'exploitation. Dans ce cas,
    vous avez besoin d'utiliser l'option <code class="option">-U</code> ou de configurer
    la variable d'environnement <code class="envar">PGUSER</code> pour spécifier votre nom
    d'utilisateur <span class="productname">PostgreSQL</span>.
   </p><p>
    Si vous n'avez pas les droits requis pour créer une base, vous verrez le
    message suivant :
</p><pre class="screen">createdb: error: database creation failed: ERROR:  permission denied to create database</pre><p>
    Tous les utilisateurs n'ont pas l'autorisation de créer de nouvelles bases
    de données.  Si <span class="productname">PostgreSQL</span> refuse de créer des
    bases pour vous, alors il faut que l'administrateur vous accorde ce droit.
    Consultez votre administrateur si cela arrive.  Si vous avez installé
    vous-même l'instance <span class="productname">PostgreSQL</span>, alors vous devez ouvrir
    une session sous le compte utilisateur que vous avez utilisé pour démarrer
    le serveur.

    <a href="#ftn.id-1.4.3.4.10.4" class="footnote"><sup class="footnote" id="id-1.4.3.4.10.4">[1]</sup></a>
   </p><p>
    Vous pouvez aussi créer des bases de données avec d'autres noms.
    <span class="productname">PostgreSQL</span> vous permet de créer un nombre
    quelconque de bases sur un site donné.  Le nom des bases doit avoir comme
    premier caractère un caractère alphabétique et est limité à 63 octets de
    longueur. Un choix pratique est de créer une base avec le même nom que
    votre nom d'utilisateur courant.  Beaucoup d'outils utilisent ce nom comme
    nom par défaut pour la base : cela permet de gagner du temps en
    saisie. Pour créer cette base, tapez simplement :
</p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>createdb</code></strong></pre><p>
   </p><p>
    Si vous ne voulez plus utiliser votre base, vous pouvez la supprimer. Par
    exemple, si vous êtes le propriétaire (créateur) de la base
    <code class="literal">ma_base</code>, vous pouvez la détruire en utilisant la
    commande suivante :
</p><pre class="screen"><code class="prompt">$</code> <strong class="userinput"><code>dropdb ma_base</code></strong></pre><p>
    (Pour cette commande, le nom de la base n'est pas par défaut le nom du
    compte utilisateur. Vous devez toujours en spécifier un.) Cette action
    supprime physiquement tous les fichiers associés avec la base de données
    et elle ne peut pas être annulée, donc cela doit se faire avec beaucoup de
    prudence.
   </p><p>
    <a class="xref" href="app-createdb.html" title="createdb"><span class="refentrytitle"><span class="application">createdb</span></span></a> et <a class="xref" href="app-dropdb.html" title="dropdb"><span class="refentrytitle"><span class="application">dropdb</span></span></a> apportent
    beaucoup plus d'informations sur <code class="command">createdb</code> et
    <code class="command">dropdb</code>.
   </p><div class="footnotes"><br /><hr style="width:100; text-align:left;margin-left: 0" /><div id="ftn.id-1.4.3.4.10.4" class="footnote"><p><a href="#id-1.4.3.4.10.4" class="para"><sup class="para">[1] </sup></a>
      Quelques explications : les noms d'utilisateurs de
      <span class="productname">PostgreSQL</span> sont différents des comptes
      utilisateurs du système d'exploitation.  Quand vous vous connectez à une
      base de données, vous pouvez choisir le nom d'utilisateur
      <span class="productname">PostgreSQL</span> que vous utilisez. Si vous ne
      spécifiez rien, cela sera par défaut le même nom que votre compte système
      courant.  En fait, il existe toujours un compte utilisateur
      <span class="productname">PostgreSQL</span> qui a le même nom que l'utilisateur
      du système d'exploitation qui a démarré le serveur, et cet utilisateur a
      toujours le droit de créer des bases.  Au lieu de vous connecter au
      système en tant que cet utilisateur, vous pouvez spécifier partout
      l'option <code class="option">-U</code> pour sélectionner un nom d'utilisateur
      <span class="productname">PostgreSQL</span> sous lequel vous connecter.
     </p></div></div></div></div></body></html>