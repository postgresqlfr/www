<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>37.1. Le schéma</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="information-schema.html" title="Chapitre 37. Schéma d'information" /><link rel="next" href="infoschema-datatypes.html" title="37.2. Types de données" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node">Le schéma</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="information-schema.html" title="Chapitre 37. Schéma d'information">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-datatypes.html" title="37.2. Types de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 37. Schéma d'information </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.2. Types de données</td></tr></table></div><div class="sect1" id="INFOSCHEMA-SCHEMA"><div class="titlepage"><div><div><h2 class="title" style="clear: both">37.1. Le schéma <a href="#INFOSCHEMA-SCHEMA" class="id_link">#</a></h2></div></div></div><p>
   Le schéma d'information est lui-même un schéma nommé
   <code class="literal">information_schema</code>. Ce schéma existe automatiquement dans
   toutes les bases de données. Le propriétaire de ce schéma est l'utilisateur
   initial du cluster. Il a naturellement
   tous les droits sur ce schéma, dont la possibilité de le supprimer
   (mais l'espace gagné ainsi sera minuscule).
  </p><p>
   Par défaut, le schéma d'information n'est pas dans le chemin de recherche
   des schémas. Il est donc nécessaire d'accéder à tous les objets qu'il contient
   via des noms qualifiés. Comme les noms de certains objets du schéma
   d'information sont des noms génériques pouvant survenir dans les applications
   utilisateur, il convient d'être prudent avant de placer le schéma
   d'information dans le chemin.
  </p></div></div></body></html>