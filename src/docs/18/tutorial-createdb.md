---
title: "1.3. Création d'une base de données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-start.html">Démarrage</a></span> » <span class="breadcrumb-node">Création d'une base de données</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/tutorial-createdb.html">17</a> / <a href="../16/tutorial-createdb.html">16</a> / <a href="../15/tutorial-createdb.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="tutorial-arch.html" title="1.2. Concepts architecturaux de base"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 1.2. Concepts architecturaux de base</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-start.html" title="Chapitre 1. Démarrage"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/tutorial-createdb.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-accessdb.html" title="1.4. Accéder à une base">1.4. Accéder à une base <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 1\.3\. Création d'une base de données { id="TUTORIAL-CREATEDB" }

<div class="pgContent"><a id="id-1.4.3.4.2" class="indexterm"></a><a id="id-1.4.3.4.3" class="indexterm"></a><p>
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
   Pour créer une nouvelle base à partir de la ligne de commande, nommée
   <code class="literal">ma_base</code> dans cet exemple, utilisez la commande
   suivante :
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
    d'exploitation). Si vous êtes l'administrateur, la lecture du <a class="xref" href="user-manag.html" title="Chapitre 21. Rôles de la base de données">Chapitre 21</a> vous expliquera comment créer de tels comptes. Vous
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
     </p></div></div><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="tutorial-arch.html" title="1.2. Concepts architecturaux de base"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 1.2. Concepts architecturaux de base</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="tutorial-start.html" title="Chapitre 1. Démarrage"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/tutorial-createdb.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="tutorial-accessdb.html" title="1.4. Accéder à une base">1.4. Accéder à une base <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/tutorial-createdb.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/start.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
