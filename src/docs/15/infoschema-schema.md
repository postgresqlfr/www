---
title: "37.1. Le schéma"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="information-schema.html">Schéma d'information</a></span> » <span class="breadcrumb-node">Le schéma</span><div class="supported-versions">Supported Versions: <a href="../18/infoschema-schema.html">18</a> / <a href="../17/infoschema-schema.html">17</a> / <a href="../16/infoschema-schema.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="information-schema.html" title="Chapitre 37. Schéma d'information">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="information-schema.html" title="Chapitre 37. Schéma d'information">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="infoschema-datatypes.html" title="37.2. Types de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 37. Schéma d'information </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 37.2. Types de données</td></tr></table></div></div>

## 37\.1\. Le schéma { id="INFOSCHEMA-SCHEMA" }

<div class="pgContent"><p>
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
  </p></div>
