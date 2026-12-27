---
title: "Chapitre 22. Rôles de la base de données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-node">Rôles de la base de données</span><div class="supported-versions">Supported Versions: <a href="../18/user-manag.html">18</a> / <a href="../17/user-manag.html">17</a> / <strong>16</strong> / <a href="../15/user-manag.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="client-authentication-problems.html" title="21.15. Problèmes d'authentification">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="admin.html" title="Partie III. Administration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="database-roles.html" title="22.1. Rôles de la base de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.15. Problèmes d'authentification </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 22.1. Rôles de la base de données</td></tr></table></div></div>

## Chapitre 22\. Rôles de la base de données { id="USER-MANAG" }

<div class="pgContent"><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="sect1"><a href="database-roles.html">22.1. Rôles de la base de données</a></span></dt><dt><span class="sect1"><a href="role-attributes.html">22.2. Attributs des rôles</a></span></dt><dt><span class="sect1"><a href="role-membership.html">22.3. Appartenance d'un rôle</a></span></dt><dt><span class="sect1"><a href="role-removal.html">22.4. Supprimer des rôles</a></span></dt><dt><span class="sect1"><a href="predefined-roles.html">22.5. Rôles prédéfinis</a></span></dt><dt><span class="sect1"><a href="perm-functions.html">22.6. Sécurité des fonctions</a></span></dt></dl></div><p>
  <span class="productname">PostgreSQL</span> gère les droits d'accès aux bases de
  données en utilisant le concept de <em class="firstterm">rôles</em>. Un rôle peut être
  vu soit comme un utilisateur de la base de données, soit comme un groupe
  d'utilisateurs de la base de données, suivant la façon dont le rôle est
  configuré. Les rôles peuvent posséder des objets de la base de données (par
  exemple des tables et des fonctions) et peuvent affecter des droits sur ces objets à d'autres
  rôles pour contrôler qui a accès à ces objets. De plus, il est possible de
  donner l'<em class="firstterm">appartenance</em> d'un rôle à un autre rôle, l'autorisant
  du coup à utiliser les droits affectés à un autre rôle.
 </p><p>
  Le concept des rôles comprend les concepts des <span class="quote">« <span class="quote">utilisateurs</span> »</span> et des
  <span class="quote">« <span class="quote">groupes</span> »</span>. Dans les versions de <span class="productname">PostgreSQL</span>
  antérieures à la 8.1, les utilisateurs et les groupes étaient des types
  d'entité distincts mais, maintenant, ce ne sont que des rôles. Tout rôle peut
  agir comme un utilisateur, un groupe ou les deux.
 </p><p>
  Ce chapitre décrit comment créer et gérer des rôles. <a class="xref" href="ddl-priv.html" title="5.7. Droits">Section 5.7</a> donne plus d'informations sur les effets des droits
  des rôles pour les différents objets de la base de données.
 </p></div>
