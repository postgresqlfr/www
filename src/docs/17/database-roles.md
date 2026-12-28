---
title: "21.1. Rôles de la base de données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="user-manag.html">Rôles de la base de données</a></span> » <span class="breadcrumb-node">Rôles de la base de données</span><div class="supported-versions">Supported Versions: <a href="../18/database-roles.html">18</a> / <strong>17</strong> / <a href="../16/database-roles.html">16</a> / <a href="../15/database-roles.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="user-manag.html" title="Chapitre 21. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 21. Rôles de la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="user-manag.html" title="Chapitre 21. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/database-roles.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="role-attributes.html" title="21.2. Attributs des rôles">21.2. Attributs des rôles <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 21\.1\. Rôles de la base de données { id="DATABASE-ROLES" }

<div class="pgContent"><a id="id-1.6.8.5.2" class="indexterm"></a><a id="id-1.6.8.5.3" class="indexterm"></a><a id="id-1.6.8.5.4" class="indexterm"></a><p>
   Conceptuellement, les rôles de la base sont totalement
   séparés des utilisateurs du système d'exploitation. En pratique,
   il peut être commode de maintenir une correspondance mais cela
   n'est pas requis. Les rôles sont globaux à toute une
   installation de groupe de bases de données (et non individuelle pour
   chaque base). Pour créer un rôle, utilisez la commande SQL
   <a class="link" href="sql-createrole.html" title="CREATE ROLE"><code class="command">CREATE ROLE</code></a> :
   </p><pre class="synopsis">CREATE ROLE <em class="replaceable"><code>nom_utilisateur</code></em>;</pre><p>
   <em class="replaceable"><code>nom_utilisateur</code></em> suit les règles des
   identifiants SQL : soit sans guillemets et sans caractères spéciaux,
   soit entre double guillemets (en pratique, vous voudrez surtout ajouter
   des options supplémentaires, comme <code class="literal">LOGIN</code>, à cette commande.
   Vous trouverez plus de détails ci-dessous). Pour supprimer un rôle existant,
   utilisez la commande analogue <a class="link" href="sql-droprole.html" title="DROP ROLE"><code class="command">DROP
   ROLE</code></a> :
</p><pre class="synopsis">DROP ROLE <em class="replaceable"><code>nom_utilisateur</code></em>;</pre><p>
  </p><a id="id-1.6.8.5.6" class="indexterm"></a><a id="id-1.6.8.5.7" class="indexterm"></a><p>
   Pour une certaine facilité d'utilisation, les programmes
   <a class="xref" href="app-createuser.html" title="createuser"><span class="refentrytitle"><span class="application">createuser</span></span></a> et <a class="xref" href="app-dropuser.html" title="dropuser"><span class="refentrytitle"><span class="application">dropuser</span></span></a> sont
   fournis comme emballage de ces commandes SQL et peuvent être appelés depuis
   la ligne de commande du shell :
</p><pre class="synopsis">createuser <em class="replaceable"><code>nom_utilisateur</code></em>
dropuser <em class="replaceable"><code>nom_utilisateur</code></em></pre><p>
  </p><p>
   Pour déterminer l'ensemble des rôles existants, examinez le catalogue
   système <code class="structname">pg_roles</code> existant, par exemple
</p><pre class="synopsis">SELECT rolname FROM pg_roles;</pre><p>
   pour voir uniquement ceux capables de se connecter :
</p><pre class="synopsis">SELECT rolname FROM pg_roles WHERE rolcanlogin;</pre><p>
   La méta-commande <code class="literal">\du</code> du programme <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a> est
   aussi utile pour lister les rôles existants.
  </p><p>
   Afin d'amorcer le système de base de données, un système récemment
   installé contient toujours un rôle prédéfini capable de se connecter.
   Ce rôle est un
   superutilisateur et aura le même nom que l'utilisateur
   du système d'exploitation qui a initialisé le groupe de bases de
   données, à moins que cela ne soit modifié en lançant la commande
   <code class="command">initdb</code>. C'est habituel mais non requis de faire en
   sorte que ce rôle s'appelle
   <code class="literal">postgres</code>. Pour créer plus de rôles, vous devez
   d'abord vous connecter en tant que ce rôle initial.
  </p><p>
   Chaque connexion au serveur de la base de données est faite au nom d'un
   certain rôle et ce rôle détermine les droits d'accès initiaux pour les
   commandes lancées sur cette connexion. Le nom du rôle
   à employer pour une connexion à une base particulière est indiqué
   par le client initialisant la demande de connexion, et ce, de la
   manière qui lui est propre.  Par exemple, le programme
   <code class="command">psql</code> utilise l'option de ligne de commandes
   <code class="option">-U</code> pour préciser sous quel rôle il se
   connecte. Beaucoup d'applications (incluant <code class="command">createuser</code>
   et <code class="command">psql</code>) utilisent par défaut le nom courant de
   l'utilisateur du système d'exploitation. Par conséquence, il peut souvent
   être pratique de maintenir une correspondance de nommage entre les rôles et
   les utilisateurs du système d'exploitation.
  </p><p>
   La configuration de l'authentification du client détermine avec
   quel rôle de la base, la connexion cliente donnée se
   connectera, comme cela est expliqué dans le
   <a class="xref" href="client-authentication.html" title="Chapitre 20. Authentification du client">Chapitre 20</a> (donc, un client n'est pas
   obligé de se connecter avec le rôle du même nom que
   son nom d'utilisateur dans le système d'exploitation ; de la même
   façon que le nom de connexion d'un utilisateur peut ne pas correspondre à
   son vrai nom). Comme le rôle détermine l'ensemble des
   droits disponibles pour le client connecté, il est important de configurer
   soigneusement les droits quand un environnement multi-utilisateurs est mis en
   place.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="user-manag.html" title="Chapitre 21. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 21. Rôles de la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="user-manag.html" title="Chapitre 21. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/database-roles.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="role-attributes.html" title="21.2. Attributs des rôles">21.2. Attributs des rôles <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/database-roles.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/user-manag.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
