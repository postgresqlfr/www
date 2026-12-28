---
title: "22.4. Supprimer des rôles"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="user-manag.html">Rôles de la base de données</a></span> » <span class="breadcrumb-node">Supprimer des rôles</span><div class="supported-versions">Supported Versions: <a href="../18/role-removal.html">18</a> / <a href="../17/role-removal.html">17</a> / <strong>16</strong> / <a href="../15/role-removal.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="role-membership.html" title="22.3. Appartenance d&#x27;un rôle"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 22.3. Appartenance d&#x27;un rôle</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="user-manag.html" title="Chapitre 22. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/role-removal.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="predefined-roles.html" title="22.5. Rôles prédéfinis">22.5. Rôles prédéfinis <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 22\.4\. Supprimer des rôles { id="ROLE-REMOVAL" }

<div class="pgContent"><p>
   Comme les rôles peuvent posséder des objets dans une base de données et
   peuvent détenir des droits pour accéder à d'autres objets, supprimer un
   rôle n'est généralement pas la seule exécution d'un
   <a class="link" href="sql-droprole.html" title="DROP ROLE"><code class="command">DROP ROLE</code></a>. Tout
   objet appartenant à un rôle doit d'abord être
   supprimé ou réaffecté à d'autres propriétaires ; et tout droit donné à
   un rôle doit être révoqué.
  </p><p>
   L'appartenance des objets doit être transférée, un à la fois, en utilisant
   des commandes <code class="command">ALTER</code>, par exemple :
</p></div>

```sql
ALTER TABLE table_de_bob OWNER TO alice;
   
```

<div class="pgContent"><p>
   Il est aussi possible d'utiliser la commande
   <a class="link" href="sql-reassign-owned.html" title="REASSIGN OWNED"><code class="command">REASSIGN OWNED</code></a>
   pour réaffecter tous les objets du rôle à
   supprimer à un autre rôle. Comme <code class="command">REASSIGN OWNED</code> ne peut
   pas accéder aux objets dans les autres bases, il est nécessaire de l'exécuter
   dans chaque base qui contient des objets possédés par le rôle. (Notez que la
   première exécution de <code class="command">REASSIGN OWNED</code> changera le
   propriétaire de tous les objets partagés entre bases de données, donc les
   bases et les tablespaces, qui appartiennent au rôle à supprimer.)
  </p><p>
   Une fois que tous les objets importants ont été transférés aux nouveaux
   propriétaires, tout objet restant possédé par le rôle à supprimer peut
   être supprimé avec la commande
   <a class="link" href="sql-drop-owned.html" title="DROP OWNED"><code class="command">DROP OWNED</code></a>. Encore
   une fois, cette commande ne peut pas accéder aux objets des autres bases
   de données, donc il est nécessaire de l'exécuter sur chaque base qui
   contient des objets dont le propriétaire correspond au rôle à supprimer.
   De plus, <code class="command">DROP OWNED</code> ne supprimera pas des bases ou
   tablespaces entiers, donc il est nécessaire de le faire manuellement si
   le rôle possède des bases et/ou des tablespaces qui n'auraient pas été
   transférés à d'autres rôles.
  </p><p>
   <code class="command">DROP OWNED</code> fait aussi attention à supprimer tout droit
   donné au rôle cible pour les objets qui ne lui appartiennent pas. Comme
   <code class="command">REASSIGN OWNED</code> ne touche pas à ces objets, il est
   souvent nécessaire d'exécuter à la fois <code class="command">REASSIGN OWNED</code>
   et <code class="command">DROP OWNED</code> (dans cet ordre !) pour supprimer
   complètement les dépendances d'un rôle à supprimer.
  </p><p>
   En bref, les actions de suppression d'un rôle propriétaire d'objets
   sont :
  </p></div>

```sql
REASSIGN OWNED BY role_a_supprimer TO role_remplacant;
DROP OWNED BY role_a_supprimer;
-- répétez les commandes ci-dessus pour chaque base de données de l'instance
DROP ROLE role_a_supprimer;
  
```

<div class="pgContent"><p>
   Lorsque les objets ne sont pas tous transférés au même rôle, il est
   préférable de gérer les exceptions manuellement, puis de réaliser les étapes
   ci-dessus pour le reste.
  </p><p>
   Si <code class="command">DROP ROLE</code> est tenté alors que des objets dépendants
   sont toujours présents, il enverra des messages identifiant les objets à
   réaffecter ou supprimer.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="role-membership.html" title="22.3. Appartenance d&#x27;un rôle"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 22.3. Appartenance d&#x27;un rôle</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="user-manag.html" title="Chapitre 22. Rôles de la base de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/role-removal.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="predefined-roles.html" title="22.5. Rôles prédéfinis">22.5. Rôles prédéfinis <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/role-removal.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/user-manag.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
