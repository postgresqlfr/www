---
title: "54.24. pg_settings"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_settings</code></span><div class="supported-versions">Supported Versions: <a href="../18/view-pg-settings.html">18</a> / <a href="../17/view-pg-settings.html">17</a> / <a href="../16/view-pg-settings.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="view-pg-sequences.html" title="54.23. pg_sequences"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 54.23. pg_sequences</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 54. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/view-pg-settings.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-shadow.html" title="54.25. pg_shadow">54.25. pg_shadow <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 54\.24\. <code class="structname">pg\_settings</code> { id="VIEW-PG-SETTINGS" }

<div class="pgContent"><a id="id-1.10.5.28.2" class="indexterm"></a><p>
   La vue <code class="structname">pg_settings</code> fournit un accès aux paramètres
   d'exécution du serveur. C'est essentiellement une interface alternative aux
   commandes <a class="link" href="sql-show.html" title="SHOW"><code class="command">SHOW</code></a>
   et <a class="link" href="sql-set.html" title="SET"><code class="command">SET</code></a>. Elle fournit
   aussi un accès à certaines informations des paramètres qui ne sont pas directement
   accessibles avec <a class="link" href="sql-show.html" title="SHOW"><code class="command">SHOW</code></a>,
   telles que les valeurs minimales et maximales.
  </p><div class="table" id="id-1.10.5.28.4"><p class="title"><strong>Tableau 54.24. Colonnes de <code class="structname">pg_settings</code></strong></p><div class="table-contents"><table class="table" summary="Colonnes de pg_settings" border="1"><colgroup><col /></colgroup><thead><tr><th class="catalog_table_entry"><p class="column_definition">
        Type
       </p>
       <p>
        Description
       </p></th></tr></thead><tbody><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">name</code> <code class="type">text</code>
       </p>
       <p>
        Nom du paramètre d'exécution
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">setting</code> <code class="type">text</code>
       </p>
       <p>
        Valeur actuelle du paramètre
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">unit</code> <code class="type">text</code>
       </p>
       <p>
        Unité implicite du paramètre
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">category</code> <code class="type">text</code>
       </p>
       <p>
        Groupe logique du paramètre
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">short_desc</code> <code class="type">text</code>
       </p>
       <p>
        Description brève du paramètre
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">extra_desc</code> <code class="type">text</code>
       </p>
       <p>
        Information supplémentaire, plus détaillée, sur le paramètre
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">context</code> <code class="type">text</code>
       </p>
       <p>
        Contexte requis pour positionner la valeur du paramètre (voir
        ci-dessous)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">vartype</code> <code class="type">text</code>
       </p>
       <p>
        Type du paramètre (<code class="literal">bool</code>,
        <code class="literal">enum</code>,
        <code class="literal">integer</code>,
        <code class="literal">real</code> ou <code class="literal">string</code>)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">source</code> <code class="type">text</code>
       </p>
       <p>
        Source de la valeur du paramètre actuel
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">min_val</code> <code class="type">text</code>
       </p>
       <p>
        Valeur minimale autorisée du paramètre (NULL pour les valeurs non
        numériques)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">max_val</code> <code class="type">text</code>
       </p>
       <p>
        Valeur maximale autorisée du paramètre (NULL pour les valeurs non
        numériques)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">enumvals</code> <code class="type">text[]</code>
       </p>
       <p>
        Valeurs autorisées pour un paramètre enum (NULL pour les valeurs
        non enum)
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">boot_val</code> <code class="type">text</code>
       </p>
       <p>
        Valeur de paramètre prise au démarrage du serveur si le paramètre
        n'est pas positionné d'une autre façon
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">reset_val</code> <code class="type">text</code>
       </p>
       <p>
        Valeur à laquelle <a class="link" href="sql-reset.html" title="RESET"><code class="command">RESET</code></a>
        ramènerait le paramètre dans la session courante
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sourcefile</code> <code class="type">text</code>
       </p>
       <p>
        Fichier de configuration dans lequel ce fichier a été positionné
        (NULL pour les valeurs positionnées ailleurs que dans un fichier de
        configuration, examiné par un utilisateur qui n'est ni un
        superutilisateur ni un membre de
        <code class="literal">pg_read_all_settings</code>) ; utile lors de
        l'utilisation de directives <code class="literal">include</code> dans les
        fichiers de configuration
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">sourceline</code> <code class="type">int4</code>
       </p>
       <p>
        Numéro de ligne du fichier de configuration à laquelle cette
        valeur a été positionnée (NULL pour des valeurs positionnées ailleurs
        que dans un fichier de configuration, ou quand examiné par un
        utilisateur qui n'est ni superutilisateur ni un membre de
        <code class="literal">pg_read_all_settings</code>).
       </p></td></tr><tr><td class="catalog_table_entry"><p class="column_definition">
        <code class="structfield">pending_restart</code> <code class="type">bool</code>
       </p>
       <p>
        <code class="literal">true</code> si la valeur a été modifiée
        dans le fichier de configuration mais a besoin d'un redémarrage ;
        ou <code class="literal">false</code> autrement.
       </p></td></tr></tbody></table></div></div><br class="table-break" /><p>
   Il existe différentes valeurs de <code class="structfield">context</code>.
   Les voici, classées dans l'ordre de difficulté décroissante pour la
   modification d'un paramètre :
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">internal</code></span></dt><dd><p>
      Ces paramètres ne peuvent pas être modifiés directement ; ils
      reflètent des valeurs internes. Certaines sont modifiables en
      compilant le serveur avec des options différentes pour l'étape
      de configuration, ou en changeant des options lors de l'étape du
      <span class="application">initdb</span>.
     </p></dd><dt><span class="term"><code class="literal">postmaster</code></span></dt><dd><p>
      Ces paramètres sont seulement appliqués au démarrage du serveur,
      donc toute modification nécessite un redémarrage du serveur. Les
      valeurs sont typiquement conservées dans le fichier
      <code class="filename">postgresql.conf</code> ou passées sur la ligne de
      commande lors du lancement du serveur. Bien sûr, tout paramètre
      dont la colonne <code class="structfield">context</code> est inférieure
      peut aussi être configuré au démarrage du serveur.
     </p></dd><dt><span class="term"><code class="literal">sighup</code></span></dt><dd><p>
      Les modifications sur ces paramètres peuvent se faire dans le
      fichier <code class="filename">postgresql.conf</code> sans avoir à
      redémarrer le serveur. L'envoi d'un signal
      <span class="systemitem">SIGHUP</span> au processus père (historiquement
      appelé postmaster) le forcera à relire le fichier
      <code class="filename">postgresql.conf</code> et à appliquer les
      modifications. Ce processus enverra aussi le signal
      <span class="systemitem">SIGHUP</span> aux processus fils pour qu'ils
      tiennent compte des nouvelles valeurs.
     </p></dd><dt><span class="term"><code class="literal">superuser-backend</code></span></dt><dd><p>
      Les modifications de ces réglages peuvent être effectuées dans
      <code class="filename">postgresql.conf</code> sans redémarrer le serveur. Ils
      peuvent également être positionnés pour une session en particulier dans le
      paquet réseau de demande de connexion (par exemple, via la variable
      d'environnement <code class="literal">PGOPTIONS</code> de
      <span class="application">libpq</span>), mais seulement si l'utilisateur se
      connectant est superutilisateur ou s'est vu donné les droits
      <code class="literal">SET</code> appropriés. Cependant, ces réglages ne changent
      jamais dans une session une fois qu'elle a débutée. Si vous les modifiez
      dans <code class="filename">postgresql.conf</code>, envoyez un signal
      <span class="systemitem">SIGHUP</span> à postmaster pour le forcer à relire
      <code class="filename">postgresql.conf</code>. Les nouvelles valeurs n'affecteront
      que les sessions ouvertes après cette relecture.
     </p></dd><dt><span class="term"><code class="literal">backend</code></span></dt><dd><p>
      Les modifications sur ces paramètres peuvent se faire dans le
      fichier <code class="filename">postgresql.conf</code> sans avoir à
      redémarrer le serveur ; ils peuvent aussi être configurés
      pour une session particulière dans le paquet de demande de
      connexion (par exemple, via la variable d'environnement
      <code class="literal">PGOPTIONS</code> gérée par la bibliothèque
      <span class="application">libpq</span>) ; tous les utilisateurs peuvent
      faire de telles modifications pour leur session. Néanmoins,
      ces modifications ne changent jamais une fois
      que la session a démarré. Si vous les
      changez dans le fichier <code class="filename">postgresql.conf</code>,
      envoyez un signal <span class="systemitem">SIGHUP</span> à postmaster
      car ça le forcera à relire le fichier
      <code class="filename">postgresql.conf</code>. Les nouvelles valeurs
      affecteront seulement les sessions lancées après la relecture de
      la configuration.
     </p></dd><dt><span class="term"><code class="literal">superuser</code></span></dt><dd><p>
      Ces paramètres sont configurables partir du fichier
      <code class="filename">postgresql.conf</code> ou à l'intérieur d'une session via la
      commande <code class="command">SET</code> ; mais seuls les superutilisateurs
      et les utilisateurs qui ont les droits <code class="literal">SET</code> appropriés
      peuvent les modifier avec <code class="command">SET</code>. Les modifications
      apportées dans le fichier <code class="filename">postgresql.conf</code> affecteront
      aussi les sessions existantes si aucune valeur locale à la session n'a été
      établie avec une commande <code class="command">SET</code>.
     </p></dd><dt><span class="term"><code class="literal">user</code></span></dt><dd><p>
      Ces paramètres peuvent être configurés à partir du fichier
      <code class="filename">postgresql.conf</code> ou à l'intérieur d'une session
      via la commande <code class="command">SET</code>. Tout utilisateur est
      autorisé à modifier la valeur sur sa session. les modifi Any user is
      allowed to change his session-local value. Les modifications
      apportées dans le fichier <code class="filename">postgresql.conf</code>
      affecteront aussi les sessions existantes si aucune valeur locale
      à la session n'a été établie avec une commande
      <code class="command">SET</code>.
     </p></dd></dl></div><p>
   Voir <a class="xref" href="config-setting.html" title="20.1. Paramètres de configuration">Section 20.1</a> pour plus d'informations sur les
   différentes façons de modifier ces paramètres.
  </p><p>
   La vue <code class="structname">pg_settings</code> n'accepte ni insertion ni
   suppression mais peut être mise à jour. Une requête
   <code class="command">UPDATE</code> appliquée à une ligne de
   <code class="structname">pg_settings</code> est équivalente à exécuter la
   commande <code class="command">SET</code>
   sur ce paramètre. Le changement affecte uniquement la valeur utilisée
   par la session en cours. Si un <code class="command">UPDATE</code> est lancé à
   l'intérieur d'une transaction annulée par la suite, les effets de la
   commande <code class="command">UPDATE</code> disparaissent à l'annulation de la
   transaction. Lorsque la transaction est validée, les effets
   persistent jusqu'à la fin de la session, à moins qu'un autre
   <code class="command">UPDATE</code> ou <code class="command">SET</code> ne modifie la valeur.
  </p><p>
   Cette vue n'affiche pas les <a class="link" href="runtime-config-custom.html" title="20.16. Options personnalisées">options
   personnalisées</a> sauf si le module qui les définit a été chargé par le
   processus exécutant la requête (via une mention dans <a class="xref" href="runtime-config-client.html#GUC-SHARED-PRELOAD-LIBRARIES">shared_preload_libraries</a>, un appel à la fonction C dans
   l'extension, ou la commande <a class="link" href="sql-load.html" title="LOAD"><code class="command">LOAD</code></a>). Par exemple, comme les
   <a class="link" href="archive-modules.html" title="Chapitre 51. Modules d'archivage">modules d'archivage</a> sont normalement
   chargés seulement par le processus d'archivage et non pas par les sessions
   standards, cette vue n'affichera pas toute option personnalisée définie par
   ces modules sauf si une action spéciale est réalisée pour les charger dans le
   processus exécutant la requête.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="view-pg-sequences.html" title="54.23. pg_sequences"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 54.23. pg_sequences</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="views.html" title="Chapitre 54. Vues système"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/view-pg-settings.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="view-pg-shadow.html" title="54.25. pg_shadow">54.25. pg_shadow <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/view-pg-settings.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/system-views.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
