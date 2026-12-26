<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>21.5. Authentification par mot de passe</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="auth-trust.html" title="21.4. Authentification trust" /><link rel="next" href="gssapi-auth.html" title="21.6. Authentification GSSAPI" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="client-authentication.html">Authentification du client</a></span> » <span class="breadcrumb-node">Authentification par mot de passe</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="auth-trust.html" title="21.4. Authentification trust">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="client-authentication.html" title="Chapitre 21. Authentification du client">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="gssapi-auth.html" title="21.6. Authentification GSSAPI">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">21.4. Authentification trust </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 21.6. Authentification GSSAPI</td></tr></table></div><div class="sect1" id="AUTH-PASSWORD"><div class="titlepage"><div><div><h2 class="title" style="clear: both">21.5. Authentification par mot de passe <a href="#AUTH-PASSWORD" class="id_link">#</a></h2></div></div></div><a id="id-1.6.8.12.2" class="indexterm"></a><a id="id-1.6.8.12.3" class="indexterm"></a><a id="id-1.6.8.12.4" class="indexterm"></a><a id="id-1.6.8.12.5" class="indexterm"></a><p>
   Il existe plusieurs méthodes d'authentification basées sur un mot de passe.
   Ces méthodes opèrent de façon similaire mais diffèrent sur la façon dont les
   mots de passe des utilisateurs sont enregistrés sur le serveur et comment le
   mot de passe fourni par un client est envoyé au serveur.
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">scram-sha-256</code></span></dt><dd><p>
      La méthode <code class="literal">scram-sha-256</code> réalise une
      authentification SCRAM-SHA-256, tel qu'elle est décrite dans la <a class="ulink" href="https:///datatracker.ietf.org/doc/html/rfc7677" target="_top">RFC 7677</a>. Il s'agit
      d'un système de question/réponse qui empêche la récupération du mot de
      passe sur des connexions non sécurisées et supporte l'enregistrement
      des mots de passe sur le serveur avec un hachage cryptographique
      normalement sécurisé.
     </p><p>
      C'est actuellement la méthode interne la plus sécurisée, mais elle
      n'est pas supportée par les anciennes bibliothèques clients.
     </p></dd><dt><span class="term"><code class="literal">md5</code></span></dt><dd><p>
      La méthode <code class="literal">md5</code> utilise un mécanisme de
      question/réponse moins sécurisé. Il empêche la récupération du mot de
      passe et évite d'enregistrer les mots de passe en clair sur le serveur,
      mais ne fournit aucune protection si l'attaquant réussit à voler le mot
      de passe haché du serveur. De plus, l'algorithme de hachage MD5 n'est
      plus considéré de nos jours comme suffisamment sécurisé avec des
      attaques déterminées.
     </p><p>
      La méthode <code class="literal">md5</code> ne peut pas être utilisé avec la
      fonctionnalité <a class="xref" href="runtime-config-connection.html#GUC-DB-USER-NAMESPACE">db_user_namespace</a>.
     </p><p>
      Pour faciliter la transition de la méthode <code class="literal">md5</code> à la
      méthode SCRAM, si <code class="literal">md5</code> est indiqué comme méthode
      d'authentification dans <code class="filename">pg_hba.conf</code> mais que le
      mot de passe de l'utilisateur sur le serveur est chiffré avec SCRAM
      (voir ci-dessous), l'authentification SCRAM est automatiquement
      utilisée à la place.
     </p></dd><dt><span class="term"><code class="literal">password</code></span></dt><dd><p>
      La méthode <code class="literal">password</code> envoie le mot de passe en clair
      et est de ce fait vulnérable aux attaques de type
      <span class="quote">« <span class="quote">sniffing</span> »</span>. Elle doit être évitée chaque fois que
      possible. Si la connexion est protégée par le chiffrage SSL, alors
      <code class="literal">password</code> peut être utilisé de façon sécurisée. (Ceci
      étant dit, l'authentification par certificat SSL serait un meilleur
      choix en cas d'utilisation de SSL).
     </p></dd></dl></div><p>
   Les mots de passe <span class="productname">PostgreSQL</span> sont distincts des
   mots de passe du système d'exploitation. Le mot de passe de chaque
   utilisateur est enregistré dans le catalogue système
   <code class="literal">pg_authid</code>. Ils peuvent être gérés avec les commandes
   SQL <a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a> et <a class="xref" href="sql-alterrole.html" title="ALTER ROLE"><span class="refentrytitle">ALTER ROLE</span></a>.
   Ainsi, par exemple, <strong class="userinput"><code>CREATE ROLE foo WITH LOGIN PASSWORD
    'secret';</code></strong> ou la méta-commande <code class="literal">\password</code> de
   <span class="application">psql</span>. Si aucun mot de passe n'est enregistré
   pour un utilisateur, le mot de passe enregistré est nul et
   l'authentification par mot de passe échoue systématiquement pour cet
   utilisateur.
  </p><p>
   La disponibilité des différentes méthodes d'authentification basées sur
   des mots de passe dépend de comment un mot de passe utilisateur est
   chiffré sur le serveur (ou haché pour être plus précis). Ceci est contrôlé
   par le paramètre de configuration <a class="xref" href="runtime-config-connection.html#GUC-PASSWORD-ENCRYPTION">password_encryption</a> au moment où le mot de passe est
   configuré. Si un mot de passe est chiffré en utilisant le paramètre
   <code class="literal">scram- sha-256</code>, alors il peut être utilisé par les
   méthodes d'authentification <code class="literal">scram-sha-256</code> et
   <code class="literal">password</code> (mais la transmission du mot de passe sera en
   clair dans ce dernier cas). La méthode d'authentification
   <code class="literal">md5</code> sera automatiquement basculée vers la méthode
   <code class="literal">scram-sha-256</code> dans ce cas, comme expliqué ci-dessus,
   donc cela fonctionnera aussi. Si un mot de passe était chiffré en
   utilisant la configuration <code class="literal">md5</code>, alors il peut seulement
   être utilisé pour les méthodes d'authentification <code class="literal">md5</code>
   et <code class="literal">password</code> (de nouveau, avec le mot de passe transmis
   en clair dans ce dernier cas). (Les anciennes versions de PostgreSQL
   supportaient le stockage en clair du mot de passe sur le serveur. Ceci
   n'est plus possible.) Pour vérifier les hachages de mot de passe
   actuellement enregistrés, voir le catalogue système
   <code class="literal">pg_authid</code>.
  </p><p>
   Pour mettre à jour une installation existante de <code class="literal">md5</code>
   vers <code class="literal">scram-sha-256</code>, après s'être assuré que toutes les
   bibliothèques courantes sont suffisamment récentes pour supporter SCRAM,
   configurez <code class="literal">password_encryption = 'scram-sha-256'</code> dans
   <code class="filename">postgresql.conf</code>, demandez à chaque utilisateur de
   configurer un nouveau mot de passe, et modifiez la méthode
   d'authentification dans <code class="filename">pg_hba.conf</code> avec
   <code class="literal">scram-sha-256</code>.
  </p></div></div></body></html>