<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER ROLE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-alterpublication.html" title="ALTER PUBLICATION" /><link rel="next" href="sql-alterroutine.html" title="ALTER ROUTINE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER ROLE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterpublication.html" title="ALTER PUBLICATION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterroutine.html" title="ALTER ROUTINE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER PUBLICATION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER ROUTINE</td></tr></table></div><div class="refentry" id="SQL-ALTERROLE"><div class="titlepage"></div><a id="id-1.9.3.26.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER ROLE</span></h2><p>ALTER ROLE — Modifier un rôle de base de données</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">ALTER ROLE <em class="replaceable"><code>spécification_rôle</code></em> [ WITH ] <em class="replaceable"><code>option</code></em> [ ... ]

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
  </pre></div><div class="refsect1" id="SQL-ALTERROLE-DESC"><h2>Description</h2><p>
   <code class="command">ALTER ROLE</code> modifie les propriétés d'un rôle
   <span class="productname">PostgreSQL</span>.
  </p><p>
   La première variante listée dans le synopsis permet de modifier la plupart
   des attributs de rôle spécifiables dans la commande <a class="link" href="sql-createrole.html" title="CREATE ROLE"><code class="command">CREATE ROLE</code></a>. (Tous les
   attributs possibles sont couverts, à l'exception de la gestion des
   appartenances ; <a class="link" href="sql-grant.html" title="GRANT"><code class="command">GRANT</code></a> et <a class="link" href="sql-revoke.html" title="REVOKE"><code class="command">REVOKE</code></a> sont utilisés pour
   cela.) Les attributs qui ne sont pas mentionnés dans la commande conservent
   leur paramétrage précédent. Tous ces attributs peuvent être modifiés par les
   superutilisateurs de base de données.
   Les rôles qui ne sont pas superutilisater et qui ont l'attribut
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
  </p></div><div class="refsect1" id="SQL-ALTERROLE-PARAMS"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt id="SQL-ALTERROLE-PARAMS-NAME"><span class="term"><em class="replaceable"><code>nom</code></em></span> <a href="#SQL-ALTERROLE-PARAMS-NAME" class="id_link">#</a></dt><dd><p>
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
      Voir <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a> et <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a> pour
      plus d'informations sur les noms et les valeurs autorisés pour les
      paramètres.
     </p></dd></dl></div></div><div class="refsect1" id="SQL-ALTERROLE-NOTES"><h2>Notes</h2><p>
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
  </p></div><div class="refsect1" id="SQL-ALTERROLE-EXAMPLES"><h2>Exemples</h2><p>
   Modifier le mot de passe d'un rôle :

   </p><pre class="programlisting">ALTER ROLE davide WITH PASSWORD 'hu8jmn3';
   </pre><p>
  </p><p>
   Supprimer le mot de passe d'un rôle :

   </p><pre class="programlisting">
ALTER ROLE davide WITH PASSWORD NULL;
   </pre><p>
  </p><p>
   Modifier la date d'expiration d'un mot de passe, en spécifiant que le mot de
   passe doit expirer à midi le 4 mai 2015 fuseau horaire <acronym class="acronym">UTC</acronym>
   plus 1 heure :

   </p><pre class="programlisting">ALTER ROLE chris VALID UNTIL 'May 4 12:00:00 2015 +1';
   </pre><p>
  </p><p>
   Créer un mot de passe toujours valide :

   </p><pre class="programlisting">ALTER ROLE fred VALID UNTIL 'infinity';
   </pre><p>
  </p><p>
   Donner à un rôle la capacité de créer d'autres rôles et de nouvelles bases de
   données :

   </p><pre class="programlisting">ALTER ROLE miriam CREATEROLE CREATEDB;
   </pre><p>
  </p><p>
   Donner à un rôle une valeur différente de celle par défaut pour le paramètre
   <a class="xref" href="runtime-config-resource.html#GUC-MAINTENANCE-WORK-MEM">maintenance_work_mem</a> :

   </p><pre class="programlisting">ALTER ROLE worker_bee SET maintenance_work_mem = 100000;
   </pre><p>
  </p><p>
   Donner à un rôle une configuration différente, spécifique à une base de
   données, du paramètre <a class="xref" href="runtime-config-client.html#GUC-CLIENT-MIN-MESSAGES">client_min_messages</a> :

   </p><pre class="programlisting">ALTER ROLE fred IN DATABASE devel SET client_min_messages = DEBUG;
   </pre><p>
  </p></div><div class="refsect1" id="SQL-ALTERROLE-COMPAT"><h2>Compatibilité</h2><p>
   L'instruction <code class="command">ALTER ROLE</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="SQL-ALTERROLE-SEE"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a>, <a class="xref" href="sql-droprole.html" title="DROP ROLE"><span class="refentrytitle">DROP ROLE</span></a>, <a class="xref" href="sql-alterdatabase.html" title="ALTER DATABASE"><span class="refentrytitle">ALTER DATABASE</span></a>, <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a></span></div></div></div></body></html>