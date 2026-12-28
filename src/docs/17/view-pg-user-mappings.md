---
title: "52.34. pg_user_mappings"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_user_mappings</code></span><div class="supported-versions">Supported Versions: <a href="../18/view-pg-user-mappings.html">18</a> / <strong>17</strong> / <a href="../16/view-pg-user-mappings.html">16</a> / <a href="../15/view-pg-user-mappings.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="view-pg-user.html" title="52.33. pg_user"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 52.33. pg_user</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 52. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/view-pg-user-mappings.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-views.html" title="52.35. pg_views">52.35. pg_views <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 52\.34\. <code class="structname">pg\_user\_mappings</code> { id="VIEW-PG-USER-MAPPINGS" }

<div class="pgContent"><a id="id-1.10.5.38.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_user_mappings</code> donne accès aux informations
   sur les correspondances d'utilisateurs. C'est essentiellement une vue
   accessible à tous sur
   <a class="link" href="catalog-pg-user-mapping.html" title="51.65. pg_user_mapping"><code class="structname">pg_user_mapping</code></a>
   qui cache le champ d'options si l'utilisateur n'a pas le droit de l'utiliser.
  </p><div class="table" id="id-1.10.5.38.4"><p class="title"><strong>Tableau 52.34. Colonnes de <code class="structname">pg_user_mappings</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_user_mappings" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">umid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-user-mapping.html" title="51.65. pg_user_mapping"><code class="structname">pg_user_mapping</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID de la correspondance d'utilisateur
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">srvid</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-foreign-server.html" title="51.24. pg_foreign_server"><code class="structname">pg_foreign_server</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du serveur distant qui contient cette correspondance
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">srvname</code> <code class="type">name</code>
        (référence <a class="link" href="catalog-pg-foreign-server.html" title="51.24. pg_foreign_server"><code class="structname">pg_foreign_server</code></a>.<code class="structfield">srvname</code>)
       </p>
       <p>
        Nom du serveur distant
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">umuser</code> <code class="type">oid</code>
        (référence <a class="link" href="catalog-pg-authid.html" title="51.8. pg_authid"><code class="structname">pg_authid</code></a>.<code class="structfield">oid</code>)
       </p>
       <p>
        OID du rôle local mis en correspondance, zéro si la correspondance
        d'utilisateur est public
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">usename</code> <code class="type">name</code>
       </p>
       <p>
        Nom de l'utilisateur local à mettre en correspondance
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">umoptions</code> <code class="type">text[]</code>
       </p>
       <p>
        Options spécifiques à la correspondance d'utilisateurs, sous la forme
        de chaînes <span class="quote">« <span class="quote">motclé=valeur</span> »</span>.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Pour protéger les mots de passe enregistrés comme option d'une
   correspondance d'utilisateur, la colonne
   <code class="structfield">umoptions</code> sera renvoyée NULL sauf dans les cas
   suivants :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      l'utilisateur courant est l'utilisateur concerné par la correspondance
      et est le propriétaire du serveur ou détient le droit
      <code class="literal">USAGE</code> sur ce serveur ;
     </p></li><li class="listitem"><p>
      l'utilisateur courant est le propriétaire du serveur et la correspondance
      est pour <code class="literal">PUBLIC</code> ;
     </p></li><li class="listitem"><p>
      l'utilisateur courant est un superutilisateur.
     </p></li></ul></div><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="view-pg-user.html" title="52.33. pg_user"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 52.33. pg_user</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 52. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/view-pg-user-mappings.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-views.html" title="52.35. pg_views">52.35. pg_views <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/view-pg-user-mappings.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/system-views.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
