---
title: "dblink_connect"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-link"><a href="dblink.html">dblink  --  se connecter à d'autres bases de données PostgreSQL</a></span> » <span class="breadcrumb-node">dblink_connect</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/contrib-dblink-connect.html">17</a> / <a href="../16/contrib-dblink-connect.html">16</a> / <a href="../15/contrib-dblink-connect.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="dblink.html" title="F.11. dblink  --  se connecter à d&#x27;autres bases de données PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.11. dblink  --  se connecter à d&#x27;autres bases de données PostgreSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="dblink.html" title="F.11. dblink  --  se connecter à d&#x27;autres bases de données PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/contrib-dblink-connect.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="contrib-dblink-connect-u.html" title="dblink_connect_u">dblink_connect_u <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="CONTRIB-DBLINK-CONNECT"></a><div class="titlepage"></div><a id="id-1.11.7.22.7.1" class="indexterm"></a></div>

## <span class="refentrytitle">dblink\_connect</span>

<div class="pgContent"><p>dblink_connect — ouvre une connexion persistante vers une base de données
    distante.</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
    dblink_connect(text connstr) returns text
    dblink_connect(text connname, text connstr) returns text
   </pre></div>

## Description { id="id-1.11.7.22.7.5" }

<div class="pgContent"><p>
    <code class="function">dblink_connect()</code> établit une connexion à une
    base de données <span class="productname">PostgreSQL</span> distante. Le
    serveur et la base de données à contacter sont identifiées par
    une chaine de connexion standard de la
    <span class="application">libpq</span>. Il est possible d'affecter un nom
    à la connexion. Plusieurs connexions nommées peuvent être ouvertes
    en une seule fois, mais il ne peut y avoir qu'une seule connexion
    anonyme à la fois. Toute connexion est maintenue jusqu'à ce qu'elle
    soit close ou que la session de base de données soit terminée.
   </p><p>
    La chaîne de connexion peut aussi être le nom d'un serveur distant existant.
    Il est recommandé d'utiliser le foreign-data wrapper
    <code class="literal">dblink_fdw</code> lors de la définition du serveur distant.
    Voir l'exemple ci-dessous ainsi que <a class="xref" href="sql-createserver.html" title="CREATE SERVER"><span class="refentrytitle">CREATE SERVER</span></a> et
    <a class="xref" href="sql-createusermapping.html" title="CREATE USER MAPPING"><span class="refentrytitle">CREATE USER MAPPING</span></a>.
   </p></div>

## Arguments { id="id-1.11.7.22.7.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="parameter"><code>connname</code></em></span></dt><dd><p>
       Le nom à utiliser pour la connexion ; en cas d'omission,
       une connexion sans nom est ouverte, qui remplace toute autre connexion
       sans nom.
      </p></dd><dt><span class="term"><em class="parameter"><code>connstr</code></em></span></dt><dd><p>
       Chaîne de connexion au format standard de la
       <span class="application">libpq</span>, par exemple
       <code class="literal">hostaddr=127.0.0.1 port=5432 dbname=mabase user=postgres
        password=monmotdepasse options=-csearch_path=</code>.
       Pour les détails, voir <a class="xref" href="libpq-connect.html#LIBPQ-CONNSTRING" title="32.1.1. Chaînes de connexion">Section 32.1.1</a>.
       Sinon, il est possible de donner le nom d'un serveur distant.
      </p></dd></dl></div></div>

## Valeur de retour { id="id-1.11.7.22.7.7" }

<div class="pgContent"><p>
    Renvoie le statut qui est toujours <code class="literal">OK</code> (puisque toute
    erreur amène la fonction à lever une erreur, sans retour).
   </p></div>

## Notes { id="id-1.11.7.22.7.8" }

<div class="pgContent"><p>
    Si des utilisateurs non dignes de confiance, ont accès à
    une base de données qui n'a pas adopté une <a class="link" href="ddl-schemas.html#DDL-SCHEMAS-PATTERNS" title="5.10.6. Utilisation">méthode sécurisée d'usage des
     schémas</a>, commencez chaque session en supprimant les schémas
    modifiables par tout le monde du paramètre <code class="varname">search_path</code>.
    Par exemple, un utilisateur pourrait ajouter
    <code class="literal">options=-csearch_path=</code> au
    <em class="parameter"><code>connstr</code></em>. Cette considération n'est pas spécifique à
    <code class="filename">dblink</code> ; elle s'applique à toute interface
    permettant d'exécuter des commandes SQL arbitraires.
   </p><p>
    Le <span class="foreignphrase"><em class="foreignphrase">foreign-data wrapper</em></span>
    <code class="filename">dblink_fdw</code> a une option booléenne supplémentaire
    <code class="literal">use_scram_passthrough</code> qui contrôle si
    <code class="filename">dblink</code> utilisera l'authentification
    <span class="foreignphrase"><em class="foreignphrase">pass-through</em></span> SCRAM pour se connecter à la
    base distante. Cela peut être spécifié pour un serveur distant ou une
    correspondance d'utilisateur. La configuration d'une correspondance
    d'utilisateur surcharge la configuration d'un serveur distant. Avec cette
    authentification, <code class="filename">dblink</code>
    utilise des secrets hachés avec SCRAM plutôt que les mots de passe
    enregistrés en clair dans les catalogues systèmes de PostgreSQL. Voir la
    documentation de l'option équivalente <a class="link" href="postgres-fdw.html#POSTGRES-FDW-OPTION-USE-SCRAM-PASSTHROUGH"><code class="literal">use_scram_passthrough</code></a>
    de postgres_fdw pour plus de détails.
   </p><p>
    Seuls les superutilisateurs peuvent utiliser
    <code class="function">dblink_connect</code> pour créer des connexions qui n'utilisent
    pas les connexions par mot de passe, ainsi que les connexions par SCRAM ou
    GSSAPI. Si des utilisateurs standard ont ce besoin, il faut utiliser la
    fonction <code class="function">dblink_connect_u</code> à sa place.
   </p><p>
    Il est déconseillé de choisir des noms de connexion contenant
    des signes d'égalité car ils peuvent introduire des risques de confusion
    avec les chaînes de connexion dans les autres fonctions
    <code class="filename">dblink</code>.
   </p></div>

## Exemple { id="id-1.11.7.22.7.9" }

<div class="pgContent"><pre class="screen">
SELECT dblink_connect('dbname=postgres options=-csearch_path=');
  dblink_connect
 ----------------
  OK
 (1 row)

 SELECT dblink_connect('myconn', 'dbname=postgres options=-csearch_path=');
  dblink_connect
 ----------------
  OK
 (1 row)

 -- Fonctionnalité FOREIGN DATA WRAPPER
 -- Note: les connexions locales qui n'utilisent pas SCRAM nécessitent une
 --       authentification par mot de passe pour fonctionner correctement.
 --       Sinon vous recevrez l'erreur suivant de dblink_connect() :
 --       ERROR:  password is required
 --       DETAIL:  Non-superuser cannot connect if the server does not request a password.
 --       HINT:  Target server's authentication method must be changed.
CREATE SERVER fdtest FOREIGN DATA WRAPPER dblink_fdw OPTIONS (hostaddr '127.0.0.1', dbname 'contrib_regression');

CREATE USER regress_dblink_user WITH PASSWORD 'secret';
CREATE USER MAPPING FOR regress_dblink_user SERVER fdtest OPTIONS (user 'regress_dblink_user', password 'secret');
GRANT USAGE ON FOREIGN SERVER fdtest TO regress_dblink_user;
GRANT SELECT ON TABLE foo TO regress_dblink_user;

\set ORIGINAL_USER :USER
\c - regress_dblink_user
SELECT dblink_connect('myconn', 'fdtest');
  dblink_connect
 ----------------
  OK
 (1 row)

SELECT * FROM dblink('myconn','SELECT * FROM foo') AS t(a int, b text, c text[]);
  a  | b |       c
 ----+---+---------------
   0 | a | {a0,b0,c0}
   1 | b | {a1,b1,c1}
   2 | c | {a2,b2,c2}
   3 | d | {a3,b3,c3}
   4 | e | {a4,b4,c4}
   5 | f | {a5,b5,c5}
   6 | g | {a6,b6,c6}
   7 | h | {a7,b7,c7}
   8 | i | {a8,b8,c8}
   9 | j | {a9,b9,c9}
  10 | k | {a10,b10,c10}
 (11 rows)

\c - :ORIGINAL_USER
REVOKE USAGE ON FOREIGN SERVER fdtest FROM regress_dblink_user;
REVOKE SELECT ON TABLE foo FROM regress_dblink_user;
DROP USER MAPPING FOR regress_dblink_user SERVER fdtest;
DROP USER regress_dblink_user;
DROP SERVER fdtest;
   </pre><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="dblink.html" title="F.11. dblink  --  se connecter à d&#x27;autres bases de données PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> F.11. dblink  --  se connecter à d&#x27;autres bases de données PostgreSQL</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="dblink.html" title="F.11. dblink  --  se connecter à d&#x27;autres bases de données PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/contrib-dblink-connect.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="contrib-dblink-connect-u.html" title="dblink_connect_u">dblink_connect_u <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/contrib-dblink-connect.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/dblink.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
