<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>23.2. Création d'une base de données</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="manage-ag-overview.html" title="23.1. Aperçu" /><link rel="next" href="manage-ag-templatedbs.html" title="23.3. Bases de données modèles" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="managing-databases.html">Administration des bases de données</a></span> » <span class="breadcrumb-node">Création d'une base de données</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="manage-ag-overview.html" title="23.1. Aperçu">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="managing-databases.html" title="Chapitre 23. Administration des bases de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="manage-ag-templatedbs.html" title="23.3. Bases de données modèles">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">23.1. Aperçu </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 23.3. Bases de données modèles</td></tr></table></div><div class="sect1" id="MANAGE-AG-CREATEDB"><div class="titlepage"><div><div><h2 class="title" style="clear: both">23.2. Création d'une base de données <a href="#MANAGE-AG-CREATEDB" class="id_link">#</a></h2></div></div></div><a id="id-1.6.10.5.2" class="indexterm"></a><p>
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
</p><pre class="programlisting">CREATE DATABASE <em class="replaceable"><code>nom_base</code></em> OWNER <em class="replaceable"><code>nom_role</code></em>;</pre><p>
   dans l'environment SQL ou
</p><pre class="programlisting">createdb -O <em class="replaceable"><code>nom_role</code></em> <em class="replaceable"><code>nom_base</code></em></pre><p>
   dans le shell. Seul le superutilisateur est autorisé à créer une base de
   données pour quelqu'un d'autre c'est-à-dire pour un rôle dont vous n'êtes
   pas membre.
  </p></div></div></body></html>