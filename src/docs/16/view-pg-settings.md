<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>54.24. pg_settings</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="view-pg-sequences.html" title="54.23. pg_sequences" /><link rel="next" href="view-pg-shadow.html" title="54.25. pg_shadow" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="views.html">Vues système</a></span> » <span class="breadcrumb-node"><code class="structname">pg_settings</code></span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="view-pg-sequences.html" title="54.23. pg_sequences">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="views.html" title="Chapitre 54. Vues système">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="view-pg-shadow.html" title="54.25. pg_shadow">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">54.23. <code class="structname">pg_sequences</code> </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 54.25. <code class="structname">pg_shadow</code></td></tr></table></div><div class="sect1" id="VIEW-PG-SETTINGS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">54.24. <code class="structname">pg_settings</code> <a href="#VIEW-PG-SETTINGS" class="id_link">#</a></h2></div></div></div><a id="id-1.10.5.28.2" class="indexterm"></a><p>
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
  </p></div></div></body></html>