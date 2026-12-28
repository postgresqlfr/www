---
title: "23.2. Création d'une base de données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="managing-databases.html">Administration des bases de données</a></span> » <span class="breadcrumb-node">Création d'une base de données</span><div class="supported-versions">Supported Versions: <a href="../18/manage-ag-createdb.html">18</a> / <a href="../17/manage-ag-createdb.html">17</a> / <strong>16</strong> / <a href="../15/manage-ag-createdb.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="manage-ag-overview.html" title="23.1. Aperçu"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 23.1. Aperçu</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="managing-databases.html" title="Chapitre 23. Administration des bases de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/manage-ag-createdb.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="manage-ag-templatedbs.html" title="23.3. Bases de données modèles">23.3. Bases de données modèles <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 23\.2\. Création d'une base de données { id="MANAGE-AG-CREATEDB" }

<div class="pgContent"><a id="id-1.6.10.5.2" class="indexterm"></a><p>
   Pour pouvoir créer une base de données, il faut que le serveur
   <span class="productname">PostgreSQL</span> soit lancé (voir la <a class="xref" href="server-start.html" title="19.3. Lancer le serveur de bases de données">Section 19.3</a>).
  </p><p>
   Les bases de données sont créées à l'aide de la commande SQL <a class="xref" href="sql-createdatabase.html" title="CREATE DATABASE"><span class="refentrytitle">CREATE DATABASE</span></a> : </p><pre class="synopsis">CREATE DATABASE
   <em class="replaceable"><code>nom</code></em>;</pre><p> ou
   <em class="replaceable"><code>nom</code></em> suit les règles habituelles pour les
   identifiants <acronym class="acronym">SQL</acronym>. Le rôle actuel devient automatiquement
   le propriétaire de la nouvelle base de données. C'est au propriétaire de la
   base de données qu'il revient de la supprimer par la suite (ce qui supprime
   aussi tous les objets qu'elle contient, même s'ils ont un propriétaire
   différent).
  </p><p>
   La création de bases de données est une opération protégée. Voir la <a class="xref" href="role-attributes.html" title="22.2. Attributs des rôles">Section 22.2</a> sur la manière d'attribuer des droits.
  </p><p>
   Comme vous devez être connecté au serveur de base de données pour exécuter
   la commande <code class="command">CREATE DATABASE</code>, reste à savoir comment
   créer la première base de données d'un site. La première base de données
   est toujours créée par la commande <code class="command">initdb</code> quand l'aire
   de stockage des données est initialisée (voir la <a class="xref" href="creating-cluster.html" title="19.2. Créer un groupe de base de données">Section 19.2</a>). Cette base de données est appelée
   <code class="literal">postgres</code>.
   <a id="id-1.6.10.5.6.5" class="indexterm"></a> Donc, pour créer la
   première base de données <span class="quote">« <span class="quote">ordinaire</span> »</span>, vous pouvez vous
   connecter à <code class="literal">postgres</code>.
  </p><p>
   Deux bases de données supplémentaires,
   <code class="literal">template1</code>,<a id="id-1.6.10.5.7.2" class="indexterm"></a>
   et
   <code class="literal">template1</code>,<a id="id-1.6.10.5.7.4" class="indexterm"></a>
   sont aussi créées durant l'initialisation de l'instance de bases de données.
   Quand une nouvelle base de données est créée à l'intérieur du groupe,
   <code class="literal">template1</code> est généralement cloné. Cela signifie que tous
   les changements effectués sur <code class="literal">template1</code> sont propagés à
   toutes les bases de données créées ultérieurement. À cause de cela, évitez de
   créer des objets dans <code class="literal">template1</code> sauf si vous voulez les
   propager à chaque nouvelle base de données créée.
   <code class="literal">template0</code> a pour but d'être une copie vierge du contenu
   original de <code class="literal">template1</code>. Elle peut être clonée à la place de
   <code class="literal">template1</code> quand il est important de créer une base sans
   ces ajouts locaux.  Pour plus de détails, voir la <a class="xref" href="manage-ag-templatedbs.html" title="23.3. Bases de données modèles">Section 23.3</a>.
  </p><p>
   Pour plus de confort, il existe aussi un programme que vous pouvez exécuter
   à partir du shell pour créer de nouvelles bases de données,
   <code class="command">createdb</code>.<a id="id-1.6.10.5.8.2" class="indexterm"></a>
   </p><pre class="synopsis">createdb <em class="replaceable"><code>nom_base</code></em></pre><p>
   <code class="command">createdb</code> ne fait rien de magique. Il se connecte à la
   base de données <code class="literal">postgres</code> et exécute la commande
   <code class="command">CREATE DATABASE</code>, exactement comme ci-dessus. La page de
   référence sur <a class="xref" href="app-createdb.html" title="createdb"><span class="refentrytitle"><span class="application">createdb</span></span></a> contient les détails de son
   invocation. Notez que <code class="command">createdb</code> sans aucun argument crée
   une base de données portant le nom de l'utilisateur courant.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Le <a class="xref" href="client-authentication.html" title="Chapitre 21. Authentification du client">Chapitre 21</a> contient des informations sur
    la manière de restreindre l'accès à une base de données.
   </p></div><p>
   Parfois, vous voulez créer une base de données pour quelqu'un d'autre. Ce
   rôle doit devenir le propriétaire de la nouvelle base de données afin de
   pouvoir la configurer et l'administrer lui-même. Pour faire ceci, utilisez
   l'une des commandes suivantes :
</p></div>

```sql
CREATE DATABASE nom_base OWNER nom_role;
```

<div class="pgContent"><p>
   dans l'environment SQL ou
</p><pre class="programlisting">createdb -O <em class="replaceable"><code>nom_role</code></em> <em class="replaceable"><code>nom_base</code></em></pre><p>
   dans le shell. Seul le superutilisateur est autorisé à créer une base de
   données pour quelqu'un d'autre c'est-à-dire pour un rôle dont vous n'êtes
   pas membre.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="manage-ag-overview.html" title="23.1. Aperçu"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 23.1. Aperçu</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="managing-databases.html" title="Chapitre 23. Administration des bases de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/manage-ag-createdb.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="manage-ag-templatedbs.html" title="23.3. Bases de données modèles">23.3. Bases de données modèles <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/manage-ag-createdb.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/manage-ag.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
