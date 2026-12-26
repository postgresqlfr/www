<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>22.2. Attributs des rôles</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="database-roles.html" title="22.1. Rôles de la base de données" /><link rel="next" href="role-membership.html" title="22.3. Appartenance d'un rôle" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="user-manag.html">Rôles de la base de données</a></span> » <span class="breadcrumb-node">Attributs des rôles</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="database-roles.html" title="22.1. Rôles de la base de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="user-manag.html" title="Chapitre 22. Rôles de la base de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="role-membership.html" title="22.3. Appartenance d'un rôle">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">22.1. Rôles de la base de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 22.3. Appartenance d'un rôle</td></tr></table></div><div class="sect1" id="ROLE-ATTRIBUTES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">22.2. Attributs des rôles <a href="#ROLE-ATTRIBUTES" class="id_link">#</a></h2></div></div></div><p>
    Un rôle de bases de données peut avoir un certain nombre
    d'attributs qui définissent ses droits et interagissent avec
    le système d'authentification du client.

    </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">droit de connexion<a id="id-1.6.9.6.2.1.1.1.1" class="indexterm"></a></span></dt><dd><p>
        Seuls les rôles disposant de l'attribut <code class="literal">LOGIN</code> peuvent être
        utilisés comme nom de rôle initial pour une connexion à une base de
        données. Un rôle avec l'attribut <code class="literal">LOGIN</code> peut être considéré
        de la même façon qu'un <span class="quote">« <span class="quote">utilisateur de la base de données</span> »</span>.
        Pour créer un rôle disposant du droit de connexion, utilisez :
</p><pre class="programlisting">CREATE ROLE <em class="replaceable"><code>nom</code></em> LOGIN;
CREATE USER <em class="replaceable"><code>nom</code></em>;</pre><p>
        (<code class="command">CREATE USER</code> est équivalent à <code class="command">CREATE ROLE</code>
        sauf que <code class="command">CREATE USER</code> utilise <code class="literal">LOGIN</code> par défaut
        alors que <code class="command">CREATE ROLE</code> ne le fait pas)
       </p></dd><dt><span class="term">statut de superutilisateur<a id="id-1.6.9.6.2.1.2.1.1" class="indexterm"></a></span></dt><dd><p>
        Les superutilisateurs ne sont pas pris en compte dans les vérifications
        des droits, sauf le droit de connexion ou d'initier la réplication.
        Ceci est un droit dangereux et ne devrait pas être
        utilisé sans faire particulièrement attention ; il est préférable
        de faire la grande majorité de votre travail avec un rôle qui n'est pas
        superutilisateur. Pour créer un nouveau superutilisateur, utilisez
        <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em>
        SUPERUSER</code>. Vous devez le faire en tant que superutilisateur.
       </p></dd><dt><span class="term">création de bases de données<a id="id-1.6.9.6.2.1.3.1.1" class="indexterm"></a></span></dt><dd><p>
        Les droits de création de bases doivent être
        explicitement données à un rôle (à l'exception des
        superutilisateurs qui passent au travers de toute
        vérification de droits). Pour créer un tel rôle,
        utilisez <code class="literal">CREATE ROLE
        <em class="replaceable"><code>nom_utilisateur</code></em> CREATEDB</code>.
       </p></dd><dt><span class="term" id="ROLE-CREATION">création de rôle<a id="id-1.6.9.6.2.1.4.1.1" class="indexterm"></a></span></dt><dd><p>
        Un rôle doit se voir explicitement donné le droit de créer plus de rôles
        (sauf pour les superutilisateurs vu qu'ils ne sont pas pris en compte
        lors des vérifications de droits). Pour créer un tel rôle, utilisez
        <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em>
        CREATEROLE</code>.  Un rôle disposant de l'attribut
        <code class="literal">CREATEROLE</code> peut aussi modifier et supprime
        les rôles qui avaient l'attribut <code class="literal">CREATEROLE</code>
        avec l'option <code class="literal">ADMIN</code>. Cela survient automatiquement
        quand un utilisateur avec l'attribut <code class="literal">CREATEROLE</code> mais
        sans l'attribut <code class="literal">SUPERUSER</code> crée un nouveau rôle, pour
        que, par défaut, un utilisateur avec l'attribut
        <code class="literal">CREATEROLE</code> puissent modifier et supprimer les rôles
        qu'ils ont créés.
        Modifier un rôle inclut beaucoup de changements possibles en utilisant
        la commande <code class="literal">ALTER ROLE</code>, ceci incluant, par exemple,
        le changement de mot de passe. Cela inclut aussi les modifications à un
        rôle qui peuvent se faire en utilisant les commandes
        <code class="literal">COMMENT</code> et <code class="literal">SECURITY LABEL</code>.
       </p><p>
        Néanmoins, <code class="literal">CREATEROLE</code> ne donne pas la possibilité de
        créer des rôles <code class="literal">SUPERUSER</code>, pas plus qu'il ne donne de
        pouvoirs sur les rôles existants disposant de l'attribut
        <code class="literal">SUPERUSER</code>.  De plus, <code class="literal">CREATEROLE</code>
        n'offre pas la possibilité de créer des utilisateurs disposant de
        l'attribut <code class="literal">REPLICATION</code>, pas plus que la capacité de
        donner ou supprimer l'attribut <code class="literal">REPLICATION</code> ou que la
        possibilité de modifier les propriétés de ce genre d'utilisateurs.
        Néanmoins, il permet l'utilisation des commandes <code class="literal">ALTER ROLE ...
        SET</code> et <code class="literal">ALTER ROLE ... RENAME</code> sur des rôles
        disposant de l'attribut <code class="literal">REPLICATION</code>, ainsi que
        l'utilisation des commandes <code class="literal">COMMENT ON ROLE</code>,
        <code class="literal">SECURITY LABEL ON ROLE</code> et <code class="literal">DROP
        ROLE</code>.  Enfin, <code class="literal">CREATEROLE</code> n'offre pas la
        possibilité de donner ou supprimer l'attribut
        <code class="literal">BYPASSRLS</code>.
       </p></dd><dt><span class="term">initier une réplication<a id="id-1.6.9.6.2.1.5.1.1" class="indexterm"></a></span></dt><dd><p>
        Un rôle doit se voir explicitement donné le droit d'initier une
        réplication en flux (sauf pour les superutilisateurs, puisqu'ils ne sont pas
        soumis aux vérifications de permissions). Un rôle utilisé pour la réplication en flux doit
        avoir le droit <code class="literal">LOGIN</code>. Pour créer un tel
        rôle, utilisez <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em>
        REPLICATION LOGIN</code>.
       </p></dd><dt><span class="term">mot de passe<a id="id-1.6.9.6.2.1.6.1.1" class="indexterm"></a></span></dt><dd><p>
        Un mot de passe est seulement significatif si la méthode
        d'authentification du client exige que le client fournisse
        un mot de passe quand il se connecte à la base.  Les
        méthodes d'authentification par <code class="option">mot de passe</code> et
        <code class="option">md5</code> utilisent des mots de
        passe.  Les mots de passe de la base de données ne sont pas
        les mêmes que ceux du système d'exploitation.  Indiquez un
        mot de passe lors de la création d'un rôle avec
        <code class="literal">CREATE ROLE
        <em class="replaceable"><code>nom_utilisateur</code></em> PASSWORD
        '<em class="replaceable"><code>le_mot_de_passe</code></em>'</code>.
       </p></dd><dt><span class="term">héritage des droits<a id="id-1.6.9.6.2.1.7.1.1" class="indexterm"></a></span></dt><dd><p>
        Un rôle hérite des droits des rôles dont il est membre par défaut.
        Néanmoins, pour créer un rôle qui n'hérite pas des droits par défaut,
        utilisez <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em>
        NOINHERIT</code>. Autrement, l'héritage peut être surchargé sur les
        droits individuels en utilisant <code class="literal">WITH INHERIT TRUE</code>
        ou <code class="literal">WITH INHERIT FALSE</code>.
       </p></dd><dt><span class="term">contourner la sécurité niveau lignes<a id="id-1.6.9.6.2.1.8.1.1" class="indexterm"></a></span></dt><dd><p>
        Un rôle doit se voir donner explicitement le droit de contourner chaque
        politique de sécurité niveau lignes (RLS) (sauf pour les
        superutilisateurs car ils contournent toutes les vérifications de
        droits). Pour créer un tel rôle, utilisez <code class="literal">CREATE ROLE
        <em class="replaceable"><code>nom</code></em> BYPASSRLS</code> en tant que
        superutilisateur.
       </p></dd><dt><span class="term">limite de connexions<a id="id-1.6.9.6.2.1.9.1.1" class="indexterm"></a></span></dt><dd><p>
        La limite de connexions peut indiquer combien de connexions concurrentes
        un rôle peut faire.  -1 (la valeur par défaut) signifie qu'il n'y a pas de limite.
        Précisez une limite de connexion lors de la création d'un rôle avec
        <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em> CONNECTION LIMIT
        '<em class="replaceable"><code>integer</code></em>'</code>.
       </p></dd><dt><span class="term">héritage des droits<a id="id-1.6.9.6.2.1.10.1.1" class="indexterm"></a></span></dt><dd><p>
        Un rôle se voit donner par défaut le droit d'hériter des droits des rôles dont
        il est membre. Néanmoins, pour créer un rôle sans le droit, utilisez
        <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em> NOINHERIT</code>.
       </p></dd><dt><span class="term">contourner la sécurité niveau ligne<a id="id-1.6.9.6.2.1.11.1.1" class="indexterm"></a></span></dt><dd><p>
        Un rôle doit se voir donner explicitement le droit de contourner chaque
        politique de sécurité niveau ligne (RLS), sauf pour les
        super-utilisateurs, car ces derniers contournent toutes les
        vérifications de droits). Pour créer un tel rôle, utilisez
        <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em> BYPASSRLS</code>
        comme un super-utilisateur.
       </p></dd><dt><span class="term">limite de connexion<a id="id-1.6.9.6.2.1.12.1.1" class="indexterm"></a></span></dt><dd><p>
        La limite de connexions peut indiquer combien de connexions concurrentes
        un même rôle peut réaliser. La valeur par défaut, -1, signifie qu'il n'y a
        aucune limite.  Indiquez une limite de connexion lors de la création d'un rôle
        avec
        <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em> CONNECTION LIMIT '<em class="replaceable"><code>integer</code></em>'</code>.
       </p></dd></dl></div><p>

    Les attributs d'un rôle peuvent être modifiés après sa
    création avec <code class="command">ALTER ROLE</code>.<a id="id-1.6.9.6.2.3" class="indexterm"></a>
    Regardez les pages de références de <a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a> et de
    <a class="xref" href="sql-alterrole.html" title="ALTER ROLE"><span class="refentrytitle">ALTER ROLE</span></a> pour plus de détails.
   </p><p>
   Un rôle peut aussi configurer ses options par défaut pour de
   nombreux paramètres de configuration décris dans le
   <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a>. Par exemple, si, pour une raison
   ou une autre, vous voulez désactiver les parcours d'index (conseil :
   ce n'est pas une bonne idée) à chaque fois que vous vous connectez, vous
   pouvez utiliser :
</p><pre class="programlisting">ALTER ROLE myname SET enable_indexscan TO off;</pre><p>
   Cela sauve les paramètres (mais ne les applique pas immédiatement).
   Dans les connexions ultérieures de ce rôle, c'est comme si
   <code class="literal">SET enable_indexscan TO off</code> avait été appelé
   juste avant le démarrage de la session. Vous pouvez toujours
   modifier les paramètres durant la session. Pour supprimer une configuration
   par défaut spécifique à un rôle, utilisez <code class="literal">ALTER ROLE
   <em class="replaceable"><code>nom_utilisateur</code></em> RESET <em class="replaceable"><code>nom_variable</code></em></code>.
   Notez que les valeurs par défaut spécifiques aux rôles sans droit de connexion
   (<code class="literal">LOGIN</code>) sont vraiment inutiles car ils ne seront jamais appelés.
  </p><p>
   Quand un non-superutilisateur crée un rôle en utilisant l'attribut
   <code class="literal">CREATEROLE</code>, le rôle créé est automatiquement attribué au
   créateur de l'utilisateur, tout comme si le superutilisateur original a
   exécuté la commande <code class="literal">GRANT created_user TO creating_user WITH ADMIN
   TRUE, SET FALSE, INHERIT FALSE</code>. Comme un utilisateur
   <code class="literal">CREATEROLE</code> peut seulement exercer des droits spéciaux
   en regard au rôle existant s'ils ont <code class="literal">ADMIN OPTION</code> sur ce
   droit, ce droit est juste suffisant pour qu'un utilisateur
   <code class="literal">CREATEROLE</code> administre les rôles qu'ils ont créés.
   Néanmoins, comme il est créé avec <code class="literal">INHERIT FALSE, SET
   FALSE</code>, l'utilisateur <code class="literal">CREATEROLE</code> n'hérite pas
   des droits du rôle créé, par plus qu'il ne peut accéder aux droits de ce
   rôle en utilisant <code class="literal">SET ROLE</code>. Néanmoins, comme tout utilisateur
   qui a <code class="literal">ADMIN OPTION</code> sur un rôle peut donner l'appartenance à
   ce rôle à n'importe quel rôle, l'utilisateur <code class="literal">CREATEROLE</code> peut
   gagner l'accès au rôle en donnant simplement ce rôle à eux-mêmes avec les
   options <code class="literal">INHERIT</code> et/ou <code class="literal">SET</code>. De ce fait,
   le fait que les droits ne sont pas hérités par défaut et que
   <code class="literal">SET ROLE</code> n'est pas donné par défaut est une fonctionnalité
   contre les accidents, pas une fonctionnalité de sécurité. De plus, notez que,
   comme ce don automatique est donné par l'utilisateur original, il ne peut être ni
   supprimé ni modifié par l'utilisateur <code class="literal">CREATEROLE</code> ; néanmoins,
   tout superutilisateur peut le revoquer, le modifier ou donner des droits
   supplémentaires à d'autres utilisateurs <code class="literal">CREATEROLE</code>. Tout
   utilisateur <code class="literal">CREATEROLE</code> qui a <code class="literal">ADMIN
   OPTION</code> sur un rôle peut l'administrer à tout moment.
  </p></div></div></body></html>