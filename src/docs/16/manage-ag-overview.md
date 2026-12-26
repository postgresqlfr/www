<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>23.1. Aperçu</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="managing-databases.html" title="Chapitre 23. Administration des bases de données" /><link rel="next" href="manage-ag-createdb.html" title="23.2. Création d'une base de données" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="managing-databases.html">Administration des bases de données</a></span> » <span class="breadcrumb-node">Aperçu</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="managing-databases.html" title="Chapitre 23. Administration des bases de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="managing-databases.html" title="Chapitre 23. Administration des bases de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="manage-ag-createdb.html" title="23.2. Création d'une base de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 23. Administration des bases de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 23.2. Création d'une base de données</td></tr></table></div><div class="sect1" id="MANAGE-AG-OVERVIEW"><div class="titlepage"><div><div><h2 class="title" style="clear: both">23.1. Aperçu <a href="#MANAGE-AG-OVERVIEW" class="id_link">#</a></h2></div></div></div><a id="id-1.6.10.4.2" class="indexterm"></a><p>
   Un petit nombre d'objets, comme les rôles, les bases de données et les
   tablespaces, sont définis au niveau de l'instance et stockés dans le
   tablespace <code class="literal">pg_global</code>. À l'intérieur de l'instance
   résident plusieurs bases de données, isolées les unes des autres mais
   pouvant accéder aux objets du niveau instance. Dans chaque base se trouvent
   plusieurs schémas contenant des objets comme les tables et les fonctions.
   La hiérarchie complète est donc : instance, base de données, schéma,
   table (et autre type d'objet comme une fonction).
  </p><p>
   Lors de la connexion à un serveur de bases de données, un client doit
   indiquer le nom de la base dans sa demande de connexion. Il n'est pas
   possible d'accéder à plus d'une base par connexion. Néanmoins, les clients
   peuvent ouvrir plusieurs connexions à la même base ou à des bases
   différentes. La sécurité au niveau de la base a deux composantes : le
   contrôle d'accès (voir <a class="xref" href="auth-pg-hba-conf.html" title="21.1. Le fichier pg_hba.conf">Section 21.1</a>), géré au niveau
   de la connexion, et le contrôle d'autorisation (voir <a class="xref" href="ddl-priv.html" title="5.7. Droits">Section 5.7</a>), géré par le système de droits. Les
   <span class="foreignphrase"><em class="foreignphrase">foreign data wrappers</em></span> (voir <a class="xref" href="postgres-fdw.html" title="F.38. postgres_fdw -- accéder à des données enregistrées dans des serveurs PostgreSQL externes">postgres_fdw</a>) permettent à des objets d'une base d'agir comme
   des proxys pour les objets d'une autre base ou d'une autre instance.
   L'ancien module dblink (voir <a class="xref" href="dblink.html" title="F.12. dblink -- se connecter à d'autres bases de données PostgreSQL">dblink</a>) fournit la même
   fonctionnalité. Par défaut, tous les utilisateurs peuvent se connecter à
   toutes les bases en utilisant toutes les méthodes d'authentification.
  </p><p>
   Si une instance <span class="productname">PostgreSQL</span> doit contenir des
   projets différents, sans relation, ou des utilisateurs qui, pour la plupart
   ne devraient pas être au courant des autres, il est recommandé de les
   placer dans des bases séparées et d'ajuster les autorisations et les
   contrôles d'accès de façon approprié. Si les projets et les utilisateurs
   sont liés et, de ce fait, devraient être capables d'utiliser les ressources
   des autres, ils devraient être placés dans la même base mais probablement
   dans des schémas différents ; ceci fournit une structure modulaire
   avec une isolation par espace de nom et un contrôle d'autorisation. <a class="xref" href="ddl-schemas.html" title="5.9. Schémas">Section 5.9</a> fournit plus d'informations sur la gestion des
   schémas.
  </p><p>
   Quand plusieurs bases sont créées dans la même instance, il est conseillé
   de faire bien attention que les bénéfices dépassent les risques et
   limitations. En particulier, l'impact qu'avoir des journaux de transactions
   partagés (voir <a class="xref" href="wal.html" title="Chapitre 30. Fiabilité et journaux de transaction">Chapitre 30</a>) a sur les options de sauvegarde et de
   restauration. Alors que des bases individuelles dans l'instance sont
   isolées de la perspective de l'utilisateur, elles sont fortement liées du
   point de vue de l'administrateur de bases de données.
  </p><p>
   Les bases de données sont créées avec la commande <code class="command">CREATE
    DATABASE</code> (voir la <a class="xref" href="manage-ag-createdb.html" title="23.2. Création d'une base de données">Section 23.2</a>) et
   détruites avec la commande <code class="command">DROP DATABASE</code> (voir la <a class="xref" href="manage-ag-dropdb.html" title="23.5. Détruire une base de données">Section 23.5</a>). Pour déterminer l'ensemble des bases de
   données existantes, examinez le catalogue système
   <code class="structname">pg_database</code>, par exemple </p><pre class="synopsis">SELECT datname
   FROM pg_database;</pre><p> La méta-commande <code class="literal">\l</code> du
   programme <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a> et l'option en ligne de commande
   <code class="option">-l</code> sont aussi utiles pour afficher les bases de données
   existantes.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Le standard <acronym class="acronym">SQL</acronym> appelle les bases de données des
    <span class="quote">« <span class="quote">catalogues</span> »</span> mais il n'y a aucune différence en pratique.
   </p></div></div></div></body></html>