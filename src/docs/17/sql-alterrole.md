---
title: "ALTER ROLE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER ROLE</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alterrole.html">18</a> / <strong>17</strong> / <a href="../16/sql-alterrole.html">16</a> / <a href="../15/sql-alterrole.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-alterpublication.html" title="ALTER PUBLICATION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER PUBLICATION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-alterrole.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterroutine.html" title="ALTER ROUTINE">ALTER ROUTINE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-ALTERROLE"></a><div class="titlepage"></div><a id="id-1.9.3.26.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER ROLE</span>

<div class="pgContent"><p>ALTER ROLE — Modifier un rôle de base de données</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ALTER ROLE <em class="replaceable"><code>spécification_rôle</code></em> [ WITH ] <em class="replaceable"><code>option</code></em> [ ... ]

<span class="phrase">où <em class="replaceable"><code>option</code></em> peut être :</span>

      SUPERUSER | NOSUPERUSER
    | CREATEDB | NOCREATEDB
    | CREATEROLE | NOCREATEROLE
    | INHERIT | NOINHERIT
    | LOGIN | NOLOGIN
    | REPLICATION | NOREPLICATION
    | BYPASSRLS | NOBYPASSRLS
    | CONNECTION LIMIT <em class="replaceable"><code>limiteconnexion</code></em>
    | [ ENCRYPTED ] PASSWORD '<em class="replaceable"><code>motdepasse</code></em>' | PASSWORD NULL
    | VALID UNTIL '<em class="replaceable"><code>dateheure</code></em>'

ALTER ROLE <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>

ALTER ROLE { <em class="replaceable"><code>spécification_rôle</code></em> | ALL } [ IN DATABASE <em class="replaceable"><code>nom_base</code></em> ] SET <em class="replaceable"><code>paramètre_configuration</code></em> { TO | = } { <em class="replaceable"><code>value</code></em> | DEFAULT }
ALTER ROLE { <em class="replaceable"><code>spécification_rôle</code></em> | ALL } [ IN DATABASE <em class="replaceable"><code>nom_base</code></em> ] SET <em class="replaceable"><code>paramètre_configuration</code></em> FROM CURRENT
ALTER ROLE { <em class="replaceable"><code>spécification_rôle</code></em> | ALL } [ IN DATABASE <em class="replaceable"><code>nom_base</code></em> ] RESET <em class="replaceable"><code>paramètre_configuration</code></em>
ALTER ROLE { <em class="replaceable"><code>spécification_rôle</code></em> | ALL } [ IN DATABASE <em class="replaceable"><code>nom_base</code></em> ] RESET ALL

<span class="phrase">où <em class="replaceable"><code>spécification_rôle</code></em> peut valoir :</span>

    <em class="replaceable"><code>nom_rôle</code></em>
  | CURRENT_ROLE
  | CURRENT_USER
  | SESSION_USER
  </pre></div>

## Description { id="SQL-ALTERROLE-DESC" }

<div class="pgContent"><p>
   <code class="command">ALTER ROLE</code> modifie les propriétés d'un rôle
   <span class="productname">PostgreSQL</span>.
  </p><p>
   La première variante listée dans le synopsis permet de modifier la plupart
   des attributs de rôle spécifiables dans la commande <a class="link" href="sql-createrole.html" title="CREATE ROLE"><code class="command">CREATE ROLE</code></a>. (Tous les
   attributs possibles sont couverts, à l'exception de la gestion des
   appartenances ; <a class="link" href="sql-grant.html" title="GRANT"><code class="command">GRANT</code></a> et <a class="link" href="sql-revoke.html" title="REVOKE"><code class="command">REVOKE</code></a> sont utilisés pour
   cela.) Les attributs qui ne sont pas mentionnés dans la commande conservent
   leur paramétrage précédent. Tous ces attributs peuvent être modifiés par les
   superutilisateurs de base de données, saif l'attribut
   <code class="literal">SUPERUSER</code> pour le
   <a class="glossterm" href="glossary.html#GLOSSARY-BOOTSTRAP-SUPERUSER"><em class="glossterm"><a class="glossterm" href="glossary.html#GLOSSARY-BOOTSTRAP-SUPERUSER" title="Superutilisateur original (Bootstrap superuser">superutilisateur de
    démarrage (<span class="foreignphrase"><em class="foreignphrase">bootstrap</em></span></a></em></a>.
   Les rôles qui ne sont pas superutilisateur et qui ont l'attribut
   <code class="literal">CREATEROLE</code> peuvent modifier la plupart de ces propriétés,
   mais seulement pour les rôles qui n'ont pas les attributs SUPERUSER et
   REPLICATION sur lesquels ils ont le droit
   <code class="literal">ADMIN OPTION</code>. Les utilisateurs standards ne peuvent pas
   modifier l'attribut <code class="literal">SUPERUSER</code> et peuvent modifier les
   attributs <code class="literal">CREATEDB</code>, <code class="literal">REPLICATION</code> et
   <code class="literal">BYPASSRLS</code> seulement s'ils possèdent eux-mêmes l'attribut
   correspondant.
   Les rôles ordinaires ne peuvent modifier que leur mot de
   passe.
  </p><p>
   La deuxième variante permet de modifier le nom du rôle. Les
   superutilisateurs peuvent renommer n'importe quel rôle. Les rôles disposant
   de l'attribut <code class="literal">CREATEROLE</code> peuvent renommer tout rôle qui
   n'est pas superutilisateur et pour lequel ils ont le droit <code class="literal">ADMIN
   OPTION</code>. L'utilisateur de la session en cours ne peut pas
   être renommé. (On se connectera sous un autre utilisateur pour cela.) Comme
   les mots de passe chiffrés par <code class="literal">MD5</code> utilisent le nom du
   rôle comme sel de chiffrement, renommer un rôle efface son mot de passe si ce
   dernier est chiffré avec <code class="literal">MD5</code>.
  </p><p>
   Les autres variantes modifient la valeur par défaut d'une variable de
   configuration de session pour un rôle, soit pour toutes les bases soit, quand
   la clause <code class="literal">IN DATABASE</code> est spécifiée, uniquement pour les
   sessions dans la base nommée. Si <code class="literal">ALL</code> est indiqué à la
   place d'un nom de rôle, ceci modifie le paramétrage de tous les rôles.
   Utiliser <code class="literal">ALL</code> avec <code class="literal">IN DATABASE</code> est en
   effet identique à utiliser la commande <code class="literal">ALTER DATABASE ... SET
   ...</code>.
  </p><p>
   Quand le rôle lance une nouvelle session après cela, la valeur spécifiée
   devient la valeur par défaut de la session, surchargeant tout paramétrage
   présent dans <code class="filename">postgresql.conf</code> ou provenant de la ligne de
   commande de <code class="command">postgres</code>. Ceci arrive seulement lors de la
   connexion ; exécuter <a class="link" href="sql-set-role.html" title="SET ROLE"><code class="command">SET
   ROLE</code></a> ou <a class="link" href="sql-set-session-authorization.html" title="SET SESSION AUTHORIZATION"><code class="command">SET SESSION
   AUTHORIZATION</code></a> ne cause pas la configuration de nouvelles
   valeurs pour les paramètres. L'ensemble des paramètres pour toutes les bases
   est surchargé par les paramètres spécifiques à cette base attachés à un rôle.
   La configuration pour une base de données spécifique ou pour un rôle
   spécifique surcharge la configuration pour tous les rôles.
  </p><p>
   Les superutilisateurs peuvent modifier les valeurs de session de n'importe
   quel utilisateur. Les rôles disposant de l'attribut
   <code class="literal">CREATEROLE</code> peuvent modifier les valeurs par défaut pour
   les rôles ordinaires (non superutilisateurs et non réplication) pour lesquels
   ils ont l'option <code class="literal">ADMIN OPTION</code>. Les rôles
   standards peuvent seulement configurer des valeurs par défaut pour eux-mêmes.
   Certaines variables ne peuvent être configurées de cette façon ou seulement
   par un superutilisateur. Seuls les superutilisateurs peuvent modifier un
   paramétrage pour tous les rôles dans toutes les bases de données.
  </p></div>

## Paramètres { id="SQL-ALTERROLE-PARAMS" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt id="SQL-ALTERROLE-PARAMS-NAME"><span class="term"><em class="replaceable"><code>nom</code></em></span> <a href="#SQL-ALTERROLE-PARAMS-NAME" class="id_link">#</a></dt><dd><p>
      Le nom du rôle dont les attributs sont modifiés.
     </p></dd><dt id="SQL-ALTERROLE-PARAMS-CURRENT-ROLE"><span class="term"><code class="literal">CURRENT_ROLE</code><br /></span><span class="term"><code class="literal">CURRENT_USER</code></span> <a href="#SQL-ALTERROLE-PARAMS-CURRENT-ROLE" class="id_link">#</a></dt><dd><p>
      Modifie l'utilisateur actuel au lieu d'un rôle identifié explicitement.
     </p></dd><dt id="SQL-ALTERROLE-PARAMS-SESSION-USER"><span class="term"><code class="literal">SESSION_USER</code></span> <a href="#SQL-ALTERROLE-PARAMS-SESSION-USER" class="id_link">#</a></dt><dd><p>
      Modifie l'utilisateur de la session courante au lieu d'un rôle identifié
      explicitement.
     </p></dd><dt id="SQL-ALTERROLE-PARAMS-SUPERUSER"><span class="term"><code class="literal">SUPERUSER</code><br /></span><span class="term"><code class="literal">NOSUPERUSER</code><br /></span><span class="term"><code class="literal">CREATEDB</code><br /></span><span class="term"><code class="literal">NOCREATEDB</code><br /></span><span class="term"><code class="literal">CREATEROLE</code><br /></span><span class="term"><code class="literal">NOCREATEROLE</code><br /></span><span class="term"><code class="literal">INHERIT</code><br /></span><span class="term"><code class="literal">NOINHERIT</code><br /></span><span class="term"><code class="literal">LOGIN</code><br /></span><span class="term"><code class="literal">NOLOGIN</code><br /></span><span class="term"><code class="literal">REPLICATION</code><br /></span><span class="term"><code class="literal">NOREPLICATION</code><br /></span><span class="term"><code class="literal">BYPASSRLS</code><br /></span><span class="term"><code class="literal">NOBYPASSRLS</code><br /></span><span class="term"><code class="literal">CONNECTION LIMIT</code> <em class="replaceable"><code>limite_connexion</code></em><br /></span><span class="term">[ <code class="literal">ENCRYPTED</code> ] <code class="literal">PASSWORD</code> <em class="replaceable"><code>mot_de_passe</code></em> | PASSWORD NULL<br /></span><span class="term"><code class="literal">VALID UNTIL</code> '<em class="replaceable"><code>dateheure</code></em>'</span> <a href="#SQL-ALTERROLE-PARAMS-SUPERUSER" class="id_link">#</a></dt><dd><p>
      Ces clauses modifient les attributs originairement configurés par <a class="link" href="sql-createrole.html" title="CREATE ROLE"><code class="command">CREATE ROLE</code></a>. Pour plus
      d'informations, voir la page de référence <code class="command">CREATE ROLE</code>.
     </p></dd><dt id="SQL-ALTERROLE-PARAMS-NEW-NAME"><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span> <a href="#SQL-ALTERROLE-PARAMS-NEW-NAME" class="id_link">#</a></dt><dd><p>
      Le nouveau nom du rôle.
     </p></dd><dt id="SQL-ALTERROLE-PARAMS-DATABASE-NAME"><span class="term"><em class="replaceable"><code>nom_base</code></em></span> <a href="#SQL-ALTERROLE-PARAMS-DATABASE-NAME" class="id_link">#</a></dt><dd><p>
      Le nom d'une base où se fera la configuration de la variable.
     </p></dd><dt id="SQL-ALTERROLE-PARAMS-CONFIGURATION-PARAMETER"><span class="term"><em class="replaceable"><code>paramètre_configuration</code></em><br /></span><span class="term"><em class="replaceable"><code>valeur</code></em></span> <a href="#SQL-ALTERROLE-PARAMS-CONFIGURATION-PARAMETER" class="id_link">#</a></dt><dd><p>
      Positionne la valeur de session par défaut à
      <em class="replaceable"><code>valeur</code></em> pour le paramètre de configuration
      <em class="replaceable"><code>paramètre</code></em>. Si <code class="literal">DEFAULT</code> est
      donné pour <em class="replaceable"><code>valeur</code></em> ou, de façon équivalente, si
      <code class="literal">RESET</code> est utilisé, le positionnement spécifique de la
      variable pour le rôle est supprimé. De cette façon, le rôle hérite de la
      valeur système par défaut pour les nouvelles sessions. <code class="literal">RESET
      ALL</code> est utilisé pour supprimer tous les paramétrages du rôle.
      <code class="literal">SET FROM CURRENT</code> sauvegarde la valeur de la session de
      ce paramètre en tant que valeur du rôle. Si <code class="literal">IN DATABASE</code>
      est précisé, le paramètre de configuration est initialisé ou supprimé
      seulement pour le rôle et la base indiqués.
     </p><p>
      Les paramètres spécifiques au rôle ne prennent effet qu'à la
      connexion ; <a class="link" href="sql-set-role.html" title="SET ROLE"><code class="command">SET
      ROLE</code></a> et <a class="link" href="sql-set-session-authorization.html" title="SET SESSION AUTHORIZATION"><code class="command">SET SESSION
      AUTHORIZATION</code></a> ne traitent pas les paramètres de
      rôles.
     </p><p>
      Voir <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a> et <a class="xref" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Chapitre 19</a> pour
      plus d'informations sur les noms et les valeurs autorisés pour les
      paramètres.
     </p></dd></dl></div></div>

## Notes { id="SQL-ALTERROLE-NOTES" }

<div class="pgContent"><p>
   <a class="link" href="sql-createrole.html" title="CREATE ROLE"><code class="command">CREATE ROLE</code></a> est
   utilisé pour ajouter de nouveaux rôles et <a class="link" href="sql-droprole.html" title="DROP ROLE"><code class="command">DROP ROLE</code></a> pour les
   supprimer.
  </p><p>
   <code class="command">ALTER ROLE</code> ne peut pas modifier les appartenances à un
   rôle. <a class="link" href="sql-grant.html" title="GRANT"><code class="command">GRANT</code></a> et <a class="link" href="sql-revoke.html" title="REVOKE"><code class="command">REVOKE</code></a> sont conçus pour cela.
  </p><p>
   Faites attention lorsque vous précisez un mot de passe non chiffré avec cette
   commande. Le mot de passe sera transmis en clair au serveur. Il pourrait se
   trouver tracer dans l'historique des commandes du client et dans les traces
   du serveur. <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle" id="APP-PSQL-TITLE"><span class="application">psql</span></span></a> contient une commande
   <code class="command">\password</code> qui peut être utilisé pour changer le mot de
   passe d'un rôle sans exposer le mot de passe en clair.
  </p><p>
   Il est également possible de lier une valeur de session par défaut à une base
   de données plutôt qu'à un rôle ; voir <a class="xref" href="sql-alterdatabase.html" title="ALTER DATABASE"><span class="refentrytitle">ALTER DATABASE</span></a>. S'il y a un conflit, les paramètres
   spécifiques à la paire base de données/rôle surchargent ceux spécifiques au
   rôle, qui eux-même surchargent ceux spécifiques à la base de données.
  </p></div>

## Exemples { id="SQL-ALTERROLE-EXAMPLES" }

<div class="pgContent"><p>
   Modifier le mot de passe d'un rôle :

   </p></div>

```sql
ALTER ROLE davide WITH PASSWORD 'hu8jmn3';
   
```

<div class="pgContent"><p>
  </p><p>
   Supprimer le mot de passe d'un rôle :

   </p></div>

```sql
ALTER ROLE davide WITH PASSWORD NULL;
   
```

<div class="pgContent"><p>
  </p><p>
   Modifier la date d'expiration d'un mot de passe, en spécifiant que le mot de
   passe doit expirer à midi le 4 mai 2015 fuseau horaire <acronym class="acronym">UTC</acronym>
   plus 1 heure :

   </p></div>

```sql
ALTER ROLE chris VALID UNTIL 'May 4 12:00:00 2015 +1';
   
```

<div class="pgContent"><p>
  </p><p>
   Créer un mot de passe toujours valide :

   </p></div>

```sql
ALTER ROLE fred VALID UNTIL 'infinity';
   
```

<div class="pgContent"><p>
  </p><p>
   Donner à un rôle la capacité de créer d'autres rôles et de nouvelles bases de
   données :

   </p></div>

```sql
ALTER ROLE miriam CREATEROLE CREATEDB;
   
```

<div class="pgContent"><p>
  </p><p>
   Donner à un rôle une valeur différente de celle par défaut pour le paramètre
   <a class="xref" href="runtime-config-resource.html#GUC-MAINTENANCE-WORK-MEM">maintenance_work_mem</a> :

   </p></div>

```sql
ALTER ROLE worker_bee SET maintenance_work_mem = 100000;
   
```

<div class="pgContent"><p>
  </p><p>
   Donner à un rôle une configuration différente, spécifique à une base de
   données, du paramètre <a class="xref" href="runtime-config-client.html#GUC-CLIENT-MIN-MESSAGES">client_min_messages</a> :

   </p></div>

```sql
ALTER ROLE fred IN DATABASE devel SET client_min_messages = DEBUG;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="SQL-ALTERROLE-COMPAT" }

<div class="pgContent"><p>
   L'instruction <code class="command">ALTER ROLE</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="SQL-ALTERROLE-SEE" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a>, <a class="xref" href="sql-droprole.html" title="DROP ROLE"><span class="refentrytitle">DROP ROLE</span></a>, <a class="xref" href="sql-alterdatabase.html" title="ALTER DATABASE"><span class="refentrytitle">ALTER DATABASE</span></a>, <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-alterpublication.html" title="ALTER PUBLICATION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> ALTER PUBLICATION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/sql-alterrole.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-alterroutine.html" title="ALTER ROUTINE">ALTER ROUTINE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/sql-alterrole.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/alter_role.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
