---
title: "21.3. Appartenance d'un rôle"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="user-manag.html">Rôles de la base de données</a></span> » <span class="breadcrumb-node">Appartenance d'un rôle</span><div class="supported-versions">Supported Versions: <a href="../18/role-membership.html">18</a> / <strong>17</strong> / <a href="../16/role-membership.html">16</a> / <a href="../15/role-membership.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="role-attributes.html" title="21.2. Attributs des rôles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.2. Attributs des rôles</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="user-manag.html" title="Chapitre 21. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/role-membership.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="role-removal.html" title="21.4. Supprimer des rôles">21.4. Supprimer des rôles <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 21\.3\. Appartenance d'un rôle { id="ROLE-MEMBERSHIP" }

<div class="pgContent"><a id="id-1.6.8.7.2" class="indexterm"></a><p>
   Il est souvent intéressant de grouper les utilisateurs pour faciliter la
   gestion des droits : de cette façon, les droits peuvent être donnés ou
   supprimés pour tout un groupe. Dans <span class="productname">PostgreSQL</span>,
   ceci se fait en créant un rôle représentant le groupe, puis en ajoutant
   les rôles utilisateurs individuels <em class="firstterm">membres</em> de ce groupe.
  </p><p>
   Pour configurer un rôle en tant que groupe, créez tout d'abord le rôle :
</p><pre class="synopsis">CREATE ROLE <em class="replaceable"><code>nom</code></em>;</pre><p>
   Typiquement, un rôle utilisé en tant que groupe n'aura pas l'attribut
   <code class="literal">LOGIN</code> bien que vous puissiez le faire si vous le souhaitez.
  </p><p>
   Une fois que ce rôle existe, vous pouvez lui ajouter et lui supprimer des
   membres en utilisant les commandes <a class="link" href="sql-grant.html" title="GRANT"><code class="command">GRANT</code></a> et
   <a class="link" href="sql-revoke.html" title="REVOKE"><code class="command">REVOKE</code></a> :
</p><pre class="synopsis">GRANT <em class="replaceable"><code>role_groupe</code></em> TO <em class="replaceable"><code>role1</code></em>, ... ;
REVOKE <em class="replaceable"><code>role_groupe</code></em> FROM <em class="replaceable"><code>role1</code></em>, ... ;</pre><p>
   Vous pouvez aussi faire en sorte que d'autres rôles groupes appartiennent à
   ce groupe (car il n'y a pas réellement de distinction entre les rôles groupe
   et les rôles non groupe). La base de données ne vous laissera pas configurer
   des boucles circulaires d'appartenance. De plus, il est interdit de faire en
   sorte qu'un membre appartienne à <code class="literal">PUBLIC</code>.
  </p><p>
   Les membres d'un rôle groupe peuvent utiliser les droits du rôle de deux façons.
   Tout d'abord, les rôles membres qui se sont vus attribuer l'appartenance avec l'option
   <code class="literal">SET</code> peuvent exécuter
   <a class="link" href="sql-set-role.html" title="SET ROLE"><code class="command">SET ROLE</code></a> pour
   <span class="quote">« <span class="quote">devenir</span> »</span> temporairement le rôle groupe. Dans cet état, la session
   de la base de données a accès aux droits du rôle groupe plutôt qu'à ceux
   du rôle de connexion original et tous les objets créés sont considérés comme
   appartenant au rôle groupe, et non pas au rôle utilisé lors de la connexion.
   Deuxièmement, les rôles membres qui se sont vus attribuer l'appartenance avec
   l'option <code class="literal">INHERIT</code> peuvent automatiquement utiliser les droits
   des rôles dont ils sont membres directement ou indirectement, bien que la
   chaîne s'arrête aux rôles sans option d'héritage.
   Comme exemple, supposons que nous avons lancé les commandes
   suivantes :
</p></div>

```sql
CREATE ROLE joe LOGIN;
CREATE ROLE admin;
CREATE ROLE wheel;
CREATE ROLE island;
GRANT admin TO joe WITH INHERIT TRUE;
GRANT wheel TO admin WITH INHERIT FALSE;
GRANT island TO joe WITH INHERIT TRUE, SET FALSE;
```

<div class="pgContent"><p>
   Immédiatement après connexion en tant que <code class="literal">joe</code>, la session de la
   base de données peut utiliser les droits donnés directement à
   <code class="literal">joe</code> ainsi que ceux donnés à <code class="literal">admin</code> et
   <code class="literal">island</code> parce que
   <code class="literal">joe</code> <span class="quote">« <span class="quote">hérite</span> »</span> des droits de <code class="literal">admin</code>. Néanmoins,
   les droits donnés à <code class="literal">wheel</code> ne sont pas disponibles parce que,
   même si <code class="literal">joe</code> est un membre indirect de <code class="literal">wheel</code>,
   l'appartenance se fait via <code class="literal">admin</code> qui a été donné en utilisant
   <code class="literal">WITH INHERIT FALSE</code>. Après :
</p></div>

```sql
SET ROLE admin;
```

<div class="pgContent"><p>
   la session aura la possibilité d'utiliser les droits donnés à
   <code class="literal">admin</code> mais n'aura plus accès à ceux de <code class="literal">joe</code> or
   <code class="literal">island</code>. Après :
</p></div>

```sql
SET ROLE wheel;
```

<div class="pgContent"><p>
   la session pourra utiliser uniquement ceux de <code class="literal">wheel</code>, mais ni
   ceux de <code class="literal">joe</code> ni ceux de <code class="literal">admin</code>. L'état du droit initial
   peut être restauré avec une des instructions suivantes :
</p></div>

```sql
SET ROLE joe;
SET ROLE NONE;
RESET ROLE;
```

<div class="pgContent"><p>
  </p><div class="note"><h3 class="title">Note</h3><p>
    La commande <code class="command">SET ROLE</code> autorisera toujours la sélection de tout
    rôle dont le rôle de connexion est membre directement ou indirectement,
    à condition qu'il y ait une chaîne d'appartenances, chacune ayant l'option
    <code class="literal">SET TRUE</code> (ce qui est le cas par défaut).
    Du coup, dans l'exemple précédent, il n'est pas nécessaire de devenir
    <code class="literal">admin</code> pour devenir <code class="literal">wheel</code>.
    D'un autre côté, il n'est pas du tout possible de devenir
    <code class="literal">island</code> ; <code class="literal">joe</code> peut seulement
    accéder aux droits via l'héritage.
   </p></div><div class="note"><h3 class="title">Note</h3><p>
    Dans le standard SQL, il existe une distinction claire entre les
    utilisateurs et les rôles. Les utilisateurs ne peuvent pas hériter
    automatiquement alors que les rôles le peuvent. Ce comportement est obtenu
    dans <span class="productname">PostgreSQL</span> en donnant aux rôles utilisés
    comme des rôles SQL l'attribut <code class="literal">INHERIT</code>, mais en donnant aux
    rôles utilisés en tant qu'utilisateurs SQL l'attribut
    <code class="literal">NOINHERIT</code>. Néanmoins, par défaut,
    <span class="productname">PostgreSQL</span> donne à tous les rôles l'attribut
    <code class="literal">INHERIT</code> pour des raisons de compatibilité avec les versions
    précédant la 8.1 dans lesquelles les utilisateurs avaient toujours les
    droits des groupes dont ils étaient membres.
   </p></div><p>
   Les attributs <code class="literal">LOGIN</code>, <code class="literal">SUPERUSER</code>, <code class="literal">CREATEDB</code>
   et <code class="literal">CREATEROLE</code> peuvent être vus comme des droits spéciaux qui ne
   sont jamais hérités contrairement aux droits ordinaires sur les objets de la
   base. Vous devez réellement utiliser <code class="command">SET ROLE</code> vers un rôle
   spécifique pour avoir un de ces attributs et l'utiliser. Pour continuer avec
   l'exemple précédent, nous pourrions très bien choisir de donner les droits
   <code class="literal">CREATEDB</code> et <code class="literal">CREATEROLE</code> au rôle <code class="literal">admin</code>.
   Puis, une session connectée en tant que le rôle <code class="literal">joe</code> n'aurait pas
   ces droits immédiatement, seulement après avoir exécuté <code class="command">SET ROLE
   admin</code>.
  </p><p>
  </p><p>
   Pour détruire un rôle groupe, utilisez <a class="link" href="sql-droprole.html" title="DROP ROLE"><code class="command">DROP ROLE</code></a> :
</p><pre class="synopsis">DROP ROLE <em class="replaceable"><code>nom</code></em>;</pre><p>
   Toute appartenance à ce rôle est automatiquement supprimée (mais les rôles
   membres ne sont pas autrement affectés).
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="role-attributes.html" title="21.2. Attributs des rôles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 21.2. Attributs des rôles</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="user-manag.html" title="Chapitre 21. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/role-membership.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="role-removal.html" title="21.4. Supprimer des rôles">21.4. Supprimer des rôles <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/role-membership.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/user-manag.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
