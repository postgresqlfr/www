<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>5.12. Données distantes</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ddl-partitioning.html" title="5.11. Partitionnement de tables" /><link rel="next" href="ddl-others.html" title="5.13. Autres objets de la base de données" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Données distantes</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ddl-partitioning.html" title="5.11. Partitionnement de tables">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ddl.html" title="Chapitre 5. Définition des données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ddl-others.html" title="5.13. Autres objets de la base de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">5.11. Partitionnement de tables </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 5.13. Autres objets de la base de données</td></tr></table></div><div class="sect1" id="DDL-FOREIGN-DATA"><div class="titlepage"><div><div><h2 class="title" style="clear: both">5.12. Données distantes <a href="#DDL-FOREIGN-DATA" class="id_link">#</a></h2></div></div></div><a id="id-1.5.4.14.2" class="indexterm"></a><a id="id-1.5.4.14.3" class="indexterm"></a><a id="id-1.5.4.14.4" class="indexterm"></a><p>
   <span class="productname">PostgreSQL</span> implémente des portions de la norme
   SQL/MED, vous permettant d'accéder à des données qui résident en dehors de
   PostgreSQL en utilisant des requêtes SQL standards. On utilise le terme de
   <em class="firstterm">données distantes</em> pour de telles données.
   (Notez qu'en anglais il y a ambiguïté : les données distantes
   (<span class="foreignphrase"><em class="foreignphrase">foreign data</em></span>) n'ont rien à voir avec les
   clés étrangères (<span class="foreignphrase"><em class="foreignphrase">foreign keys</em></span>), qui sont un
   type de contrainte à l'intérieur de la base de données.)
  </p><p>
   Les données distantes sont accédées grâce à un <em class="firstterm">wrapper de
   données distantes</em>. Ce dernier est une bibliothèque qui peut
   communiquer avec une source de données externe, cachant les détails de la
   connexion vers la source de données et de la récupération des données à
   partir de cette source. Il existe des wrappers de données distantes
   disponibles en tant que modules <code class="filename">contrib</code>. D'autres
   types de wrappers de données distantes peuvent faire partie de produits
   tiers. Si aucun des wrappers de données distantes ne vous convient, vous
   pouvez écrire le vôtre. Voir <a class="xref" href="fdwhandler.html" title="Chapitre 59. Écrire un wrapper de données distantes">Chapitre 59</a>.
  </p><p>
   Pour accéder aux données distantes, vous devez créer un objet de type
   <em class="firstterm">serveur distant</em> qui définit la façon de se
   connecter à une source de données externes particulière suivant un
   ensemble d'options utilisées par un wrapper de données distantes. Ensuite,
   vous aurez besoin de créer une ou plusieurs <em class="firstterm">tables
   distantes</em>, qui définissent la structure des données distantes.
   Une table distante peut être utilisée dans des requêtes comme toute autre
   table, mais une table distante n'est pas stockée sur le serveur
   PostgreSQL. À chaque utilisation, <span class="productname">PostgreSQL</span>
   demande au wrapper de données distantes de récupérer les données provenant
   de la source externe, ou de transmettre les données à la source externe
   dans le cas de commandes de mise à jour.
  </p><p>
   Accéder à des données distantes pourrait nécessiter une authentification
   auprès de la source de données externes. Cette information peut être
   passée par une <em class="firstterm">correspondance d'utilisateur</em>, qui
   peut fournir des données comme les noms d'utilisateurs et mots de passe en
   se basant sur le rôle <span class="productname">PostgreSQL</span> actuel.
  </p><p>
   Pour plus d'informations, voir
   <a class="xref" href="sql-createforeigndatawrapper.html" title="CREATE FOREIGN DATA WRAPPER"><span class="refentrytitle">CREATE FOREIGN DATA WRAPPER</span></a>,
   <a class="xref" href="sql-createserver.html" title="CREATE SERVER"><span class="refentrytitle">CREATE SERVER</span></a>,
   <a class="xref" href="sql-createusermapping.html" title="CREATE USER MAPPING"><span class="refentrytitle">CREATE USER MAPPING</span></a>,
   <a class="xref" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><span class="refentrytitle">CREATE FOREIGN TABLE</span></a> et
   <a class="xref" href="sql-importforeignschema.html" title="IMPORT FOREIGN SCHEMA"><span class="refentrytitle">IMPORT FOREIGN SCHEMA</span></a>.
  </p></div></div></body></html>