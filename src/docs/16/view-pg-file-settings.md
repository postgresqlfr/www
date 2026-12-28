---
title: "54.7. pg_file_settings"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_file_settings</code></span><div class="supported-versions">Supported Versions: <a href="../18/view-pg-file-settings.html">18</a> / <a href="../17/view-pg-file-settings.html">17</a> / <strong>16</strong> / <a href="../15/view-pg-file-settings.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="view-pg-cursors.html" title="54.6. pg_cursors"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 54.6. pg_cursors</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 54. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/view-pg-file-settings.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-group.html" title="54.8. pg_group">54.8. pg_group <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 54\.7\. <code class="structname">pg\_file\_settings</code> { id="VIEW-PG-FILE-SETTINGS" }

<div class="pgContent"><a id="id-1.10.5.11.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_file_settings</code> fournit un
   résumé du contenu des fichiers de configuration du serveur. Une
   ligne apparaît dans cette vue pour chaque entrée <span class="quote">« <span class="quote">nom =
    valeur</span> »</span> apparaissant dans les fichiers, avec des annotations
   indiquant si la valeur peut être appliquée avec succès. Des lignes
   additionnelles peuvent apparaître pour des problèmes non liés aux
   entrées <span class="quote">« <span class="quote">nom = valeur</span> »</span>, comme des erreurs de syntaxe
   dans les fichiers.
  </p><p>
   Cette vue est utile pour vérifier que les changements envisagés
   dans les fichiers de configuration fonctionneront, ou pour
   diagnostiquer une erreur intervenue. Notez que cette vue rapporte
   sur le contenu <span class="emphasis"><em>courant</em></span> des fichiers, pas sur
   ce qui a été appliqué dernièrement par le serveur. (La vue <a class="link" href="view-pg-settings.html" title="54.24. pg_settings"><code class="structname">pg_settings</code></a>
   est généralement suffisante pour indiquer cela.)
  </p><p>
   Par défaut, la vue <code class="structname">pg_file_settings</code> peut être
   seulement lue par les superutilisateurs.
  </p><div class="table" id="id-1.10.5.11.6"><p class="title"><strong>Tableau 54.7. Colonnes de <code class="structname">pg_file_settings</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_file_settings" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sourcefile</code> <code class="type">text</code>
       </p>
       <p>
        Chemin complet du fichier de configuration
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sourceline</code> <code class="type">int4</code>
       </p>
       <p>
        Numéro de ligne dans le fichier de configuration où l'entrée apparaît
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">seqno</code> <code class="type">int4</code>
       </p>
       <p>
        L'ordre dans lequel les entrées sont traitées
        (1..<em class="replaceable"><code>n</code></em>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">name</code> <code class="type">text</code>
       </p>
       <p>
        Nom du paramètre de configuration
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">setting</code> <code class="type">text</code>
       </p>
       <p>
        Valeur à assigner au paramètre
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">applied</code> <code class="type">bool</code>
       </p>
       <p>
        Vrai si la valeur peut être appliquée avec succès
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">error</code> <code class="type">text</code>
       </p>
       <p>
        Si non NULL, un message d'erreur indiquant pourquoi cette
        entrée ne peut pas être appliquée
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Si le fichier de configuration contient des erreurs de syntaxe ou des
   noms de paramètres invalides, le serveur n'essaiera pas d'appliquer
   les réglages correspondants, et en conséquence tous les champs
   correspondants auront false pour valeur <code class="structfield">applied</code>.
   Dans de tels cas, il y aura une ou plusieurs lignes avec
   des champs <code class="structfield">error</code> non NULL indiquant
   le ou les problèmes. Dans le cas contraire, les réglages
   individuels seront appliquées si possible. Si un réglage
   individuel ne peut être appliqué (par exemple, une valeur
   invalide, ou le réglage ne peut être modifié qu'après le
   démarrage du serveur), il y aura un message approprié dans le
   champ <code class="structfield">error</code>. Une autre manière d'avoir
   une entrée avec un champ <code class="structfield">applied</code> à false
   est que le réglage est réécrit par une entrée ultérieure dans le
   fichier de configuration. Ce cas n'est pas considéré comme une erreur,
   aussi rien n'apparaît dans le champ <code class="structfield">error</code>.
  </p><p>
   Voir <a class="xref" href="config-setting.html" title="20.1. Paramètres de configuration">Section 20.1</a> pour plus d'informations
   concernant les diverses manières de modifier les paramètres
   d'exécution.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="view-pg-cursors.html" title="54.6. pg_cursors"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 54.6. pg_cursors</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 54. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/view-pg-file-settings.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-group.html" title="54.8. pg_group">54.8. pg_group <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/view-pg-file-settings.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/system-views.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
