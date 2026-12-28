---
title: "21.2. Attributs des rôles"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="user-manag.html">Rôles de la base de données</a></span> » <span class="breadcrumb-node">Attributs des rôles</span><div class="supported-versions">Supported Versions: <a href="../18/role-attributes.html">18</a> / <strong>17</strong> / <a href="../16/role-attributes.html">16</a> / <a href="../15/role-attributes.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="database-roles.html" title="21.1. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.1. Rôles de la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="user-manag.html" title="Chapitre 21. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/role-attributes.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="role-membership.html" title="21.3. Appartenance d&#x27;un rôle">21.3. Appartenance d&#x27;un rôle <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 21\.2\. Attributs des rôles { id="ROLE-ATTRIBUTES" }

<div class="pgContent"><p>
    Un rôle de bases de données peut avoir un certain nombre
    d'attributs qui définissent ses droits et interagissent avec
    le système d'authentification du client.

    </p><div class="variablelist"><dl class="variablelist"><dt><span class="term">droit de connexion<a id="id-1.6.8.6.2.1.1.1.1" class="indexterm"></a></span></dt><dd><p>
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
       </p></dd><dt><span class="term">statut de superutilisateur<a id="id-1.6.8.6.2.1.2.1.1" class="indexterm"></a></span></dt><dd><p>
        Les superutilisateurs ne sont pas pris en compte dans les vérifications
        des droits, sauf le droit de connexion ou d'initier la réplication.
        Ceci est un droit dangereux et ne devrait pas être
        utilisé sans faire particulièrement attention ; il est préférable
        de faire la grande majorité de votre travail avec un rôle qui n'est pas
        superutilisateur. Pour créer un nouveau superutilisateur, utilisez
        <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em>
        SUPERUSER</code>. Vous devez le faire en tant que superutilisateur.
       </p></dd><dt><span class="term">création de bases de données<a id="id-1.6.8.6.2.1.3.1.1" class="indexterm"></a></span></dt><dd><p>
        Les droits de création de bases doivent être
        explicitement données à un rôle (à l'exception des
        superutilisateurs qui passent au travers de toute
        vérification de droits). Pour créer un tel rôle,
        utilisez <code class="literal">CREATE ROLE
        <em class="replaceable"><code>nom_utilisateur</code></em> CREATEDB</code>.
       </p></dd><dt><span class="term" id="ROLE-CREATION">création de rôle<a id="id-1.6.8.6.2.1.4.1.1" class="indexterm"></a></span></dt><dd><p>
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
       </p></dd><dt><span class="term">initier une réplication<a id="id-1.6.8.6.2.1.5.1.1" class="indexterm"></a></span></dt><dd><p>
        Un rôle doit se voir explicitement donné le droit d'initier une
        réplication en flux (sauf pour les superutilisateurs, puisqu'ils ne sont pas
        soumis aux vérifications de permissions). Un rôle utilisé pour la réplication en flux doit
        avoir le droit <code class="literal">LOGIN</code>. Pour créer un tel
        rôle, utilisez <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em>
        REPLICATION LOGIN</code>.
       </p></dd><dt><span class="term">mot de passe<a id="id-1.6.8.6.2.1.6.1.1" class="indexterm"></a></span></dt><dd><p>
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
       </p></dd><dt><span class="term">héritage des droits<a id="id-1.6.8.6.2.1.7.1.1" class="indexterm"></a></span></dt><dd><p>
        Un rôle hérite des droits des rôles dont il est membre par défaut.
        Néanmoins, pour créer un rôle qui n'hérite pas des droits par défaut,
        utilisez <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em>
        NOINHERIT</code>. Autrement, l'héritage peut être surchargé sur les
        droits individuels en utilisant <code class="literal">WITH INHERIT TRUE</code>
        ou <code class="literal">WITH INHERIT FALSE</code>.
       </p></dd><dt><span class="term">contourner la sécurité niveau lignes<a id="id-1.6.8.6.2.1.8.1.1" class="indexterm"></a></span></dt><dd><p>
        Un rôle doit se voir donner explicitement le droit de contourner chaque
        politique de sécurité niveau lignes (RLS) (sauf pour les
        superutilisateurs car ils contournent toutes les vérifications de
        droits). Pour créer un tel rôle, utilisez <code class="literal">CREATE ROLE
        <em class="replaceable"><code>nom</code></em> BYPASSRLS</code> en tant que
        superutilisateur.
       </p></dd><dt><span class="term">limite de connexions<a id="id-1.6.8.6.2.1.9.1.1" class="indexterm"></a></span></dt><dd><p>
        La limite de connexions peut indiquer combien de connexions concurrentes
        un rôle peut faire.  -1 (la valeur par défaut) signifie qu'il n'y a pas de limite.
        Précisez une limite de connexion lors de la création d'un rôle avec
        <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em> CONNECTION LIMIT
        '<em class="replaceable"><code>integer</code></em>'</code>.
       </p></dd><dt><span class="term">héritage des droits<a id="id-1.6.8.6.2.1.10.1.1" class="indexterm"></a></span></dt><dd><p>
        Un rôle se voit donner par défaut le droit d'hériter des droits des rôles dont
        il est membre. Néanmoins, pour créer un rôle sans le droit, utilisez
        <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em> NOINHERIT</code>.
       </p></dd><dt><span class="term">contourner la sécurité niveau ligne<a id="id-1.6.8.6.2.1.11.1.1" class="indexterm"></a></span></dt><dd><p>
        Un rôle doit se voir donner explicitement le droit de contourner chaque
        politique de sécurité niveau ligne (RLS), sauf pour les
        super-utilisateurs, car ces derniers contournent toutes les
        vérifications de droits). Pour créer un tel rôle, utilisez
        <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em> BYPASSRLS</code>
        comme un super-utilisateur.
       </p></dd><dt><span class="term">limite de connexion<a id="id-1.6.8.6.2.1.12.1.1" class="indexterm"></a></span></dt><dd><p>
        La limite de connexions peut indiquer combien de connexions concurrentes
        un même rôle peut réaliser. La valeur par défaut, -1, signifie qu'il n'y a
        aucune limite.  Indiquez une limite de connexion lors de la création d'un rôle
        avec
        <code class="literal">CREATE ROLE <em class="replaceable"><code>nom</code></em> CONNECTION LIMIT '<em class="replaceable"><code>integer</code></em>'</code>.
       </p></dd></dl></div><p>

    Les attributs d'un rôle peuvent être modifiés après sa
    création avec <code class="command">ALTER ROLE</code>.<a id="id-1.6.8.6.2.3" class="indexterm"></a>
    Regardez les pages de références de <a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a> et de
    <a class="xref" href="sql-alterrole.html" title="ALTER ROLE"><span class="refentrytitle">ALTER ROLE</span></a> pour plus de détails.
   </p><p>
   Un rôle peut aussi configurer ses options par défaut pour de
   nombreux paramètres de configuration décris dans le
   <a class="xref" href="runtime-config.html" title="Chapitre 19. Configuration du serveur">Chapitre 19</a>. Par exemple, si, pour une raison
   ou une autre, vous voulez désactiver les parcours d'index (conseil :
   ce n'est pas une bonne idée) à chaque fois que vous vous connectez, vous
   pouvez utiliser :
</p></div>

```sql
ALTER ROLE myname SET enable_indexscan TO off;
```

<div class="pgContent"><p>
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
   comme ce don automatique est donné par le superutilisateur de démarrage, il
   ne peut être ni
   supprimé ni modifié par l'utilisateur <code class="literal">CREATEROLE</code> ; néanmoins,
   tout superutilisateur peut le revoquer, le modifier ou donner des droits
   supplémentaires à d'autres utilisateurs <code class="literal">CREATEROLE</code>. Tout
   utilisateur <code class="literal">CREATEROLE</code> qui a <code class="literal">ADMIN
   OPTION</code> sur un rôle peut l'administrer à tout moment.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="database-roles.html" title="21.1. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.1. Rôles de la base de données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="user-manag.html" title="Chapitre 21. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/role-attributes.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="role-membership.html" title="21.3. Appartenance d&#x27;un rôle">21.3. Appartenance d&#x27;un rôle <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/role-attributes.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/user-manag.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
