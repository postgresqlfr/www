---
title: "CREATE ROLE"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE ROLE</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-createrole.html">17</a> / <a href="../16/sql-createrole.html">16</a> / <a href="../15/sql-createrole.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE PUBLICATION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-createrole.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createrule.html" title="CREATE RULE">CREATE RULE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATEROLE"></a><div class="titlepage"></div><a id="id-1.9.3.78.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE ROLE</span>

<div class="pgContent"><p>CREATE ROLE — Définir un nouveau rôle de base de données</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE ROLE <em class="replaceable"><code>nom</code></em> [ [ WITH ] <em class="replaceable"><code>option</code></em> [ ... ] ]

<span class="phrase">où <em class="replaceable"><code>option</code></em> peut être :</span>

      SUPERUSER | NOSUPERUSER
    | CREATEDB | NOCREATEDB
    | CREATEROLE | NOCREATEROLE

    | INHERIT | NOINHERIT
    | LOGIN | NOLOGIN
    | REPLICATION | NOREPLICATION
    | BYPASSRLS | NOBYPASSRLS
    | CONNECTION LIMIT <em class="replaceable"><code>limite_connexion</code></em>
    | [ ENCRYPTED ] PASSWORD '<em class="replaceable"><code>motdepasse</code></em>' | PASSWORD NULL
    | VALID UNTIL '<em class="replaceable"><code>heuredate</code></em>'
    | IN ROLE <em class="replaceable"><code>nom_role</code></em> [, ...]
    | ROLE <em class="replaceable"><code>nom_role</code></em> [, ...]
    | ADMIN <em class="replaceable"><code>nom_role</code></em> [, ...]
    | SYSID <em class="replaceable"><code>uid</code></em>
  </pre></div>

## Description { id="id-1.9.3.78.5" }

<div class="pgContent"><p>
   <code class="command">CREATE ROLE</code> ajoute un nouveau rôle dans une instance
   <span class="productname">PostgreSQL</span>. Un rôle est une entité qui peut
   posséder des objets de la base de données et avoir des droits sur la base
   et ses objets. Il peut être considéré comme un <span class="quote">« <span class="quote">utilisateur</span> »</span>,
   un <span class="quote">« <span class="quote">groupe</span> »</span> ou les deux suivant la façon dont il est utilisé.
   <a class="xref" href="user-manag.html" title="Chapitre 21. Rôles de la base de données">Chapitre 21</a> et <a class="xref" href="client-authentication.html" title="Chapitre 20. Authentification du client">Chapitre 20</a>
   donnent de plus amples informations sur la gestion des utilisateurs et
   l'authentification. Il est nécessaire de posséder le droit
   <code class="literal">CREATEROLE</code> ou d'être superutilisateur pour utiliser
   cette commande.
  </p><p>
   Les rôles sont définis au niveau de l'instance, et sont donc disponibles
   dans toutes les bases de l'instance.
  </p><p>
   Lors de la création d'un rôle, il est possible d'affecter immédiatement
   le nouveau rôle à un rôle existant, et aussi d'affecter des rôles
   existants au nouveau rôle. Les règles pour lesquelles les options
   d'appartenance de rôle sont activées sont décrites ci-dessous dans les
   clauses <code class="literal">IN ROLE</code>, <code class="literal">ROLE</code> et
   <code class="literal">ADMIN</code>. La commande <a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle">GRANT</span></a> a
   un contrôle plus fin lors de l'ajout de membres et la possibilité de
   modifier ces options une fois le rôle créé.
  </p></div>

## Paramètres { id="id-1.9.3.78.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du nouveau rôle.
     </p></dd><dt><span class="term"><code class="literal">SUPERUSER</code><br /></span><span class="term"><code class="literal">NOSUPERUSER</code></span></dt><dd><p>
      Ces clauses définissent si le nouveau rôle est un
      <span class="quote">« <span class="quote">superutilisateur</span> »</span> et peut ainsi outrepasser les droits
      d'accès à la base de données. Le statut de superutilisateur est
      dangereux et ne doit être utilisé qu'en cas d'absolue nécessité. Seul un
      superutilisateur peut créer un superutilisateur.
      <code class="literal">NOSUPERUSER</code> est la valeur par défaut.
     </p></dd><dt><span class="term"><code class="literal">CREATEDB</code><br /></span><span class="term"><code class="literal">NOCREATEDB</code></span></dt><dd><p>
      Ces clauses définissent la capacité d'un rôle à créer des bases de
      données. Si <code class="literal">CREATEDB</code> est indiqué, le rôle en cours
      de définition sera autorisé à créer de nouvelles bases de données.
      Indiquer <code class="literal">NOCREATEDB</code> empêchera un rôle de créer des
      bases de données. Si non spécifié, <code class="literal">NOCREATEDB</code> est la
      valeur par défaut. Seuls les rôles superutilisateur et les rôles avec
      <code class="literal">CREATEDB</code> peuvent spécifier <code class="literal">CREATEDB</code>.
     </p></dd><dt><span class="term"><code class="literal">CREATEROLE</code><br /></span><span class="term"><code class="literal">NOCREATEROLE</code></span></dt><dd><p>
      Ces clauses précisent le droit de création, modification, suppression,
      ajout de commentaire, et modification du label de sécurité.
      Voir <a class="xref" href="role-attributes.html#ROLE-CREATION">création de rôle</a> pour plus de détails sur les
      possibilités offertes par ce droit.
      <code class="literal">NOCREATEROLE</code> est la valeur
      par défaut.
     </p></dd><dt><span class="term"><code class="literal">INHERIT</code><br /></span><span class="term"><code class="literal">NOINHERIT</code></span></dt><dd><p>
      Ceci affecte le statut d'héritage des membres quand ce rôle est ajouté
      comme membre d'un autre rôle, à la fois dans cette commande et dans les
      commandes futures. En particulier, cela contrôle le statut d'héritage des
      membres ajoutés avec cette commande en utilisant la clause <code class="literal">IN
      ROLE</code>, et dans les commandes ultérieures en utilisant la clause
      <code class="literal">ROLE</code>. Cela peut aussi être utilisé en tant que statut
      d'héritage par défaut lors de l'ajout de ce rôle comme membre en utilisant
      la commande <code class="literal">GRANT</code>. Sans indication,
      <code class="literal">INHERIT</code> est le défaut.
     </p><p>
      Avant <span class="productname">PostgreSQL</span> 16, l'héritage était
      un attribut au niveau rôle, qui contrôlait toutes les vérifications
      d'appartenance à l'exécution pour ce rôle.
     </p></dd><dt><span class="term"><code class="literal">LOGIN</code><br /></span><span class="term"><code class="literal">NOLOGIN</code></span></dt><dd><p>
      Ces clauses précisent si un rôle est autorisé à se connecter,
      c'est-à-dire si le rôle peut être donné comme nom pour l'autorisation
      initiale de session à la connexion du client. Un rôle ayant l'attribut
      <code class="literal">LOGIN</code> peut être vu comme un utilisateur. Les rôles
      qui ne disposent pas de cet attribut sont utiles pour gérer les droits
      de la base de données mais ne sont pas des utilisateurs au sens habituel
      du mot. <code class="literal">NOLOGIN</code> est la valeur par défaut, sauf
      lorsque <code class="command">CREATE ROLE</code> est appelé à travers la commande
      <a class="link" href="sql-createuser.html" title="CREATE USER"><code class="command">CREATE USER</code></a>.
     </p></dd><dt><span class="term"><code class="literal">REPLICATION</code><br /></span><span class="term"><code class="literal">NOREPLICATION</code></span></dt><dd><p>
      Ces clauses déterminent si un rôle est un rôle de réplication. Un rôle
      doit avoir cet attribut (ou être un superutilisateur) pour être capable
      de se connecter à un serveur en mode réplication (physique ou logique)
      et pour être capable de créer ou supprimer des slots de réplication.
      Seuls les rôles superutilisateurs ou les rôles avec l'attribut
      <code class="literal">REPLICATION</code> peuvent spécifier
      <code class="literal">REPLICATION</code>.
     </p></dd><dt><span class="term"><code class="literal">BYPASSRLS</code><br /></span><span class="term"><code class="literal">NOBYPASSRLS</code></span></dt><dd><p>
      Ces clauses déterminent si un rôle contourne toute politique de sécurité
      au niveau ligne (RLS). <code class="literal">NOBYPASSRLS</code> est la valeur par
      défaut.
      Seuls les rôles superutilisateurs ou les rôles avec l'attribut
      <code class="literal">BYPASSRLS</code> peuvent spécifier
      <code class="literal">BYPASSRLS</code>.
     </p><p>
      Notez que l'outil <span class="application">pg_dump</span> configure
      <code class="literal">row_security</code> à <code class="literal">OFF</code> par défaut pour
      s'assurer que tout le contenu d'une table est sauvegardé. Si
      l'utilisateur exécutant <span class="application">pg_dump</span> n'a pas les
      droits appropriés, une erreur est renvoyée. Néanmoins, les
      superutilisateurs et le propriétaire de la table sauvegardée contournent
      toujours RLS.
     </p></dd><dt><span class="term"><code class="literal">CONNECTION LIMIT</code> <em class="replaceable"><code>limiteconnexion</code></em></span></dt><dd><p>
      Le nombre maximum de connexions concurrentes possibles pour le rôle,
      s'il possède le droit de connexion. -1 (valeur par défaut) signifie
      qu'il n'y a pas de limite. Il est à noter que seules les connexions
      normales sont soumises à cette limite. Les transactions préparées et
      les connexions des processus worker n'y sont pas soumis.
     </p></dd><dt><span class="term">[ <code class="literal">ENCRYPTED</code> ] <code class="literal">PASSWORD</code> <em class="replaceable"><code>motdepasse</code></em> | PASSWORD NULL</span></dt><dd><p>
      Le mot de passe du rôle. Il n'est utile que pour les rôles ayant
      l'attribut <code class="literal">LOGIN</code>, mais il est possible d'en définir
      un pour les rôles qui ne l'ont pas. Cette option peut être omise si
      l'authentification par mot de passe n'est pas envisagée. Si aucun mot de
      passe n'est spécifié, le mot de passe est NULL et l'authentification par
      mot de passe échouera toujours pour cet utilisateur. Un mot de passe
      NULL peut aussi être indiqué explicitement avec <code class="literal">PASSWORD
       NULL</code>.
     </p><div class="note"><h3 class="title">Note</h3><p>
       Indiquer un mot de passe vide configurera aussi le mot de passe à NULL,
       ce qui n'était pas le cas avant la version 10 de
       <span class="productname">PostgreSQL</span>. Dans les versions précédentes,
       une chaîne vide pouvait être utilisée ou non, suivant la méthode
       d'authentification et la version exacte, alors que libpq refuserait de
       l'utiliser dans tous les cas. Pour lever l'ambiguité, une chaîne vide
       doit être évité.
      </p></div><p>
      Le mot de passe est toujours stocké chiffré dans les catalogues système.
      Le mot clé <code class="literal">ENCRYPTED</code> n'a aucun effet, mais est accepté
      pour compatibilité descendante.  La méthode de chiffrement est déterminée
      par le paramètre de configuration <a class="xref" href="runtime-config-connection.html#GUC-PASSWORD-ENCRYPTION">password_encryption</a>.
      Si le texte du mot de passe présenté est chiffré avec un format MD5 ou
      SCRAM, alors il sera stocké tel quel sans prendre en compte
      <code class="varname">password_encryption</code> (puisque le système ne peut pas
      déchiffrer la chaîne du mot de passe spécifiée, pour le chiffrer dans un
      format différent).  Cela permet de recharger des mots de passe chiffrés
      durant une opération de sauvegarde / restauration.
     </p><div class="warning"><h3 class="title">Avertissement</h3><p>
       L'utilisation de mots de passe hachés avec MD5 est considérée comme
       obsolète et sera supprimée d'une version future de
       <span class="productname">PostgreSQL</span>. Référez-vous à <a class="xref" href="auth-password.html" title="20.5. Authentification par mot de passe">Section 20.5</a> pour les détails sur la migration vers un autre
       type de chiffrement de mot de passe.
      </p></div></dd><dt><span class="term"><code class="literal">VALID UNTIL</code> '<em class="replaceable"><code>dateheure</code></em>'</span></dt><dd><p>
      Cette clause configure la date et l'heure de fin de validité du mot de
      passe. Sans précision, le mot de passe est indéfiniment valide.
     </p></dd><dt><span class="term"><code class="literal">IN ROLE</code> <em class="replaceable"><code>nom_role</code></em></span></dt><dd><p>
      La clause <code class="literal">IN ROLE</code> fait que le nouveau rôle se voit
      ajouté automatiquement comme membre des rôles existants cités.
      La nouvelle appartenance aura l'option <code class="literal">SET</code>
      activée et l'option <code class="literal">ADMIN</code> désactivée. L'option
      <code class="literal">INHERIT</code> sera activée sauf si l'option
      <code class="literal">NOINHERIT</code> est indiquée.
     </p></dd><dt><span class="term"><code class="literal">ROLE</code> <em class="replaceable"><code>nom_role</code></em></span></dt><dd><p>
      La clause <code class="literal">ROLE</code> fait que les rôles existants cités sont
      ajoutés automatiquement comme membre du nouveau rôle, avec l'option
      <code class="literal">SET</code> activée. Dans les faits, ceci transforme le nouveau
      rôle en un <span class="quote">« <span class="quote">groupe</span> »</span>. Les rôles nommés dans cette clause avec
      l'attribut <code class="literal">INHERIT</code> aura l'option
      <code class="literal">INHERIT</code> activée dans la nouvelle appartenance. Les
      nouveaux membres auront l'option <code class="literal">ADMIN</code> désactivée.
     </p></dd><dt><span class="term"><code class="literal">ADMIN</code> <em class="replaceable"><code>nom_role</code></em></span></dt><dd><p>
      Cette clause a le même effet que la clause <code class="literal">ROLE</code>, à la
      différence que les rôles nommés sont ajoutés comme membres du nouveau rôle
      avec l'option <code class="literal">ADMIN</code> activée. Cela leur confère le droit
      de promouvoir à d'autres rôles l'appartenance à celui-ci.
     </p></dd><dt><span class="term"><code class="literal">SYSID</code> <em class="replaceable"><code>uid</code></em></span></dt><dd><p>
      La clause <code class="literal">SYSID</code> est ignorée, mais toujours acceptée
      pour des raisons de compatibilité.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.78.7" }

<div class="pgContent"><p>
   <a class="link" href="sql-alterrole.html" title="ALTER ROLE"><code class="command">ALTER ROLE</code></a>
   est utilisé pour modifier les attributs d'un rôle, et <a class="link" href="sql-droprole.html" title="DROP ROLE"><code class="command">DROP ROLE</code></a> pour supprimer
   un rôle. Tous
   les attributs positionnés par <code class="command">CREATE ROLE</code> peuvent être
   modifiés par la suite à l'aide de commandes <code class="command">ALTER ROLE</code>.
  </p><p>
   Il est préférable d'utiliser <a class="link" href="sql-grant.html" title="GRANT"><code class="command">GRANT</code></a>
   et <a class="link" href="sql-revoke.html" title="REVOKE"><code class="command">REVOKE</code></a>.
   pour ajouter et supprimer des membres de rôles utilisés
   comme groupe.
  </p><p>
   La clause <code class="literal">VALID UNTIL</code> définit les date et heure
   d'expiration du mot de passe uniquement, pas du rôle. En particulier, les
   date et heure d'expiration ne sont pas vérifiées lors de connexions à
   l'aide de méthodes d'authentification qui n'utilisent pas les mots de
   passe.
  </p><p>
   Les attributs de rôle définis ici ne sont pas héritables, autrement dit
   être membre d'un rôle. Par exemple, <code class="literal">CREATEDB</code> n'autorisera
   pas le membre à créer de nouvelles bases y compris si le membre a l'option
   <code class="literal">INHERIT</code>. Bien sûr, si l'appartenance a l'option
   <code class="literal">SET</code>, le rôle membre serait capable d'utiliser
   <a class="link" href="sql-set-role.html" title="SET ROLE"><code class="command">SET ROLE</code></a> vers le
   rôle qui a CREATEDB et pourrait ainsi créer une nouvelle base.
  </p><p>
   Les droits d'appartenance créés par les clauses
   <code class="literal">IN ROLE</code>, <code class="literal">ROLE</code> et <code class="literal">ADMIN</code>
   ont le rôle exécutant cette commande comme donneur.
  </p><p>
   L'attribut <code class="literal">INHERIT</code> est la valeur par défaut pour des
   raisons de compatibilité descendante : dans les précédentes versions
   de <span class="productname">PostgreSQL</span>, les utilisateurs avaient toujours
   accès à tous les droits des groupes dont ils étaient membres. Toutefois,
   <code class="literal">NOINHERIT</code> est plus respectueux de la sémantique
   spécifiée dans le standard SQL.
  </p><p>
   <span class="productname">PostgreSQL</span> inclut un programme, <a class="xref" href="app-createuser.html" title="createuser"><span class="refentrytitle"><span class="application">createuser</span></span></a>, qui possède les mêmes fonctionnalités que
   <code class="command">CREATE ROLE</code> (en fait, il appelle cette commande) et peut
   être lancé à partir du shell.
  </p><p>
   L'option <code class="literal">CONNECTION LIMIT</code> n'est vérifiée
   qu'approximativement. Si deux nouvelles sessions sont lancées à peu près
   simultanément alors qu'il ne reste qu'un seule possibilité de connexion
   pour le rôle, il est possible que les deux échouent. De plus, la limite
   n'est jamais vérifiée pour les superutilisateurs.
  </p><p>
   Faites attention lorsque vous donnez un mot de passe non chiffré avec cette
   commande. Le mot de passe sera transmis en clair au serveur. Ce dernier
   pourrait être tracé dans l'historique des commandes du client ou dans les
   traces du serveur. Néanmoins, la commande <a class="xref" href="app-createuser.html" title="createuser"><span class="refentrytitle"><span class="application">createuser</span></span></a>
   transmet le mot de passe chiffré. De plus, <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle"><span class="application">psql</span></span></a>
   contient une commande <code class="command">\password</code> que vous pouvez utiliser
   pour modifier en toute sécurité votre mot de passe.
  </p></div>

## Exemples { id="id-1.9.3.78.8" }

<div class="pgContent"><p>
   Créer un rôle qui peut se connecter mais sans lui donner de mot de
   passe :
   </p></div>

```sql
CREATE ROLE jonathan LOGIN;
```

<div class="pgContent"><p>
  </p><p>
   Créer un rôle avec un mot de passe :
   </p></div>

```sql
CREATE USER davide WITH PASSWORD 'jw8s0F4';
```

<div class="pgContent"><p>
   (<code class="command">CREATE USER</code> est identique à <code class="command">CREATE ROLE</code> mais
   implique l'attribut <code class="literal">LOGIN</code>.)
  </p><p>
   Créer un rôle avec un mot de passe valide jusqu'à fin 2006. Une seconde
   après le passage à 2007, le mot de passe n'est plus valide.
   </p></div>

```sql
CREATE ROLE miriam WITH LOGIN PASSWORD 'jw8s0F4' VALID UNTIL '2007-01-01';
```

<div class="pgContent"><p>
  </p><p>
   Créer un rôle qui peut créer des bases de données et gérer des rôles :
   </p></div>

```sql
CREATE ROLE admin WITH CREATEDB CREATEROLE;
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="id-1.9.3.78.9" }

<div class="pgContent"><p>
   L'instruction <code class="command">CREATE ROLE</code> est définie dans le standard
   SQL. Ce dernier n'impose que la syntaxe
   </p><pre class="synopsis">CREATE ROLE <em class="replaceable"><code>nom</code></em> [ WITH ADMIN <em class="replaceable"><code>nom_role</code></em> ]</pre><p>
   La possibilité d'avoir plusieurs superutilisateurs initiaux et toutes les
   autres options de <code class="command">CREATE ROLE</code> sont des extensions
   <span class="productname">PostgreSQL</span>.
  </p><p>
   Le standard SQL définit les concepts d'utilisateurs et de rôles mais les
   considère comme des concepts distincts et laisse la spécification des
   commandes de définition des utilisateurs à l'implémentation de chaque
   moteur de bases de données. <span class="productname">PostgreSQL</span> a pris le
   parti d'unifier les utilisateurs et les rôles au sein d'une même entité.
   Ainsi, les rôles ont plus d'attributs optionnels que dans le standard.
  </p><p>
   Le comportement spécifié par le standard SQL peut être approché en créant des
   utilisateurs du standard SQL comme des rôles
   <span class="productname">PostgreSQL</span> avec l'option
   <code class="literal">NOINHERIT</code>, et les rôles du standard SQL comme des rôles
   <span class="productname">PostgreSQL</span> avec l'option
   <code class="literal">INHERIT</code>.
  </p><p>
   La clause <code class="literal">USER</code> a le même comportement que
   <code class="literal">ROLE</code> mais est obsolète :
</p><pre class="synopsis">
USER <em class="replaceable"><code>nom_role</code></em> [, ...]
</pre><p>
  </p><p>
   La clause <code class="literal">IN GROUP</code> a le même comportement que
   <code class="literal">IN ROLE</code> mais est obsolète :
</p><pre class="synopsis">
IN GROUP <em class="replaceable"><code>nom_role</code></em> [, ...]
</pre><p>
  </p></div>

## Voir aussi { id="id-1.9.3.78.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-set-role.html" title="SET ROLE"><span class="refentrytitle">SET ROLE</span></a>, <a class="xref" href="sql-alterrole.html" title="ALTER ROLE"><span class="refentrytitle">ALTER ROLE</span></a>, <a class="xref" href="sql-droprole.html" title="DROP ROLE"><span class="refentrytitle">DROP ROLE</span></a>, <a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle">GRANT</span></a>, <a class="xref" href="sql-revoke.html" title="REVOKE"><span class="refentrytitle">REVOKE</span></a>, <a class="xref" href="app-createuser.html" title="createuser"><span class="refentrytitle"><span class="application">createuser</span></span></a>, <a class="xref" href="runtime-config-client.html#GUC-CREATEROLE-SELF-GRANT">createrole_self_grant</a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE PUBLICATION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/sql-createrole.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createrule.html" title="CREATE RULE">CREATE RULE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/sql-createrole.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_role.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
