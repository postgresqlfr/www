---
title: "Applications client de PostgreSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-node">Applications client de PostgreSQL</span><div class="supported-versions">Supported Versions: <a href="../18/reference-client.html">18</a> / <strong>17</strong> / <a href="../16/reference-client.html">16</a> / <a href="../15/reference-client.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-values.html" title="VALUES">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="reference.html" title="Partie VI. Référence">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="app-clusterdb.html" title="clusterdb">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">VALUES </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> <span class="application">clusterdb</span></td></tr></table></div></div>

# Applications client de PostgreSQL { id="REFERENCE-CLIENT" }

<div class="pgContent"><hr /><div class="partintro" id="id-1.9.4.2"><div></div><p>
    Cette partie contient les informations de référence concernant les
    applications client et les outils de <span class="productname">PostgreSQL</span>.
    Ces commandes ne sont
    pas toutes destinées à l'ensemble des utilisateurs. Certaines
    nécessitent des privilèges spécifiques. La caractéristique commune à
    toutes ces applications est leur fonctionnement sur toute machine,
    indépendamment du serveur sur lequel se trouve le serveur de base de données.
   </p><p>
    Lorsqu'ils sont spécifiés en ligne de commande, la casse du nom
    d'utilisateur et du nom de la base est respectée  --  si un nom
    contient un espace ou des caractères spéciaux alors il faut l'encadrer
    par des guillemets.  La casse des noms des tables et des autres
    identifiants n'est pas conservée, sauf indication contraire dans la
    documentation. Pour conserver cette casse il faut utiliser des
    guillemets.
   </p><div class="toc"><p><strong>Table des matières</strong></p><dl class="toc"><dt><span class="refentrytitle"><a href="app-clusterdb.html"><span class="application">clusterdb</span></a></span><span class="refpurpose"> — Grouper une base de données
   <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-createdb.html"><span class="application">createdb</span></a></span><span class="refpurpose"> — Créer une nouvelle base de données <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-createuser.html"><span class="application">createuser</span></a></span><span class="refpurpose"> — Définir un nouveau compte utilisateur
   <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-dropdb.html"><span class="application">dropdb</span></a></span><span class="refpurpose"> — Supprimer une base de données
   <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-dropuser.html"><span class="application">dropuser</span></a></span><span class="refpurpose"> — Supprimer un compte utilisateur
   <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-ecpg.html"><span class="application">ecpg</span></a></span><span class="refpurpose"> — Préprocesseur C pour le SQL embarqué</span></dt><dt><span class="refentrytitle"><a href="app-pgamcheck.html"><span class="application">pg_amcheck</span></a></span><span class="refpurpose"> — vérifie la corruption d'une ou plusieurs bases de données
  <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-pgbasebackup.html"><span class="application">pg_basebackup</span></a></span><span class="refpurpose"> — réalise une sauvegarde de base d'une instance
   <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="pgbench.html"><span class="application">pgbench</span></a></span><span class="refpurpose"> — Réalise un test de benchmark pour
   <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-pgcombinebackup.html"><span class="application">pg_combinebackup</span></a></span><span class="refpurpose"> — reconstruit une sauvegarde complète à partir d'une sauvegarde incrémentale et de toutes celles dont elle dépend</span></dt><dt><span class="refentrytitle"><a href="app-pgconfig.html"><span class="application">pg_config</span></a></span><span class="refpurpose"> — récupèrer des informations sur la version installée de
   <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-pgdump.html"><span class="application">pg_dump</span></a></span><span class="refpurpose"> — 
   sauvegarder une base de données <span class="productname">PostgreSQL</span> dans
   un script ou tout autre fichier d'archive
  </span></dt><dt><span class="refentrytitle"><a href="app-pg-dumpall.html"><span class="application">pg_dumpall</span></a></span><span class="refpurpose"> — extraire une instance de bases de données
   <span class="productname">PostgreSQL</span> dans un fichier de script
  </span></dt><dt><span class="refentrytitle"><a href="app-pg-isready.html"><span class="application">pg_isready</span></a></span><span class="refpurpose"> — vérifier le statut de connexion d'un serveur
   <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-pgreceivewal.html"><span class="application">pg_receivewal</span></a></span><span class="refpurpose"> — suit le flux des journaux de transactions d'un serveur
   <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-pgrecvlogical.html"><span class="application">pg_recvlogical</span></a></span><span class="refpurpose"> — contrôle les flux de décodage logique de <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-pgrestore.html"><span class="application">pg_restore</span></a></span><span class="refpurpose"> — 
   restaure une base de données <span class="productname">PostgreSQL</span> à partir
   d'un fichier d'archive créé par <span class="application">pg_dump</span>
  </span></dt><dt><span class="refentrytitle"><a href="app-pgverifybackup.html"><span class="application">pg_verifybackup</span></a></span><span class="refpurpose"> — 
   Vérifie l'intégrité d'une sauvegarde de base d'une instance
   <span class="productname">PostgreSQL</span>
  </span></dt><dt><span class="refentrytitle"><a href="app-psql.html"><span class="application">psql</span></a></span><span class="refpurpose"> — 
   terminal interactif <span class="productname">PostgreSQL</span>
  </span></dt><dt><span class="refentrytitle"><a href="app-reindexdb.html"><span class="application">reindexdb</span></a></span><span class="refpurpose"> — réindexe une base de données
   <span class="productname">PostgreSQL</span></span></dt><dt><span class="refentrytitle"><a href="app-vacuumdb.html"><span class="application">vacuumdb</span></a></span><span class="refpurpose"> — récupère l'espace inutilisé et, optionnellement, analyse une
   base de données <span class="productname">PostgreSQL</span></span></dt></dl></div></div></div>
