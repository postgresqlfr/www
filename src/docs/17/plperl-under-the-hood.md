---
title: "43.8. PL/Perl sous le capot"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plperl.html">PL/Perl  --  Langage de procédures Perl</a></span> » <span class="breadcrumb-node">PL/Perl sous le capot</span><div class="supported-versions">Supported Versions: <a href="../18/plperl-under-the-hood.html">18</a> / <strong>17</strong> / <a href="../16/plperl-under-the-hood.html">16</a> / <a href="../15/plperl-under-the-hood.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="plperl-event-triggers.html" title="43.7. Triggers sur événements avec PL/Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 43.7. Triggers sur événements avec PL/Perl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plperl.html" title="Chapitre 43. PL/Perl  --  Langage de procédures Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/plperl-under-the-hood.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpython.html" title="Chapitre 44. PL/Python  --  Langage de procédures Python">Chapitre 44. PL/Python  --  Langage de procédures Python <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 43\.8\. PL/Perl sous le capot { id="PLPERL-UNDER-THE-HOOD" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plperl-under-the-hood.html#PLPERL-CONFIG">43.8.1. Configuration</a></span></dt><dt><span class="sect2"><a href="plperl-under-the-hood.html#PLPERL-MISSING">43.8.2. Limitations et fonctionnalités absentes</a></span></dt></dl></div></div>

### 43\.8\.1\. Configuration { id="PLPERL-CONFIG" }

<div class="pgContent"><p>
    Cette section liste les paramètres de configuration de <span class="application">PL/Perl</span>.
   </p><div class="variablelist"><dl class="variablelist"><dt id="GUC-PLPERL-ON-INIT"><span class="term">
      <code class="varname">plperl.on_init</code> (<code class="type">string</code>)
      <a id="id-1.8.10.16.2.3.1.1.3" class="indexterm"></a>
     </span> <a href="#GUC-PLPERL-ON-INIT" class="id_link">#</a></dt><dd><p>
       Spécifie un code perl à exécuter lorsque l'interpréteur Perl est initialisé
       pour la première fois et avant qu'il soit spécialisé pour être utilisé par
       <code class="literal">plperl</code> ou <code class="literal">plperlu</code>.
       Les fonction SPI ne sont pas disponible lorsque ce code est exécuté.
       Si le code lève une erreur, il interrompra l'initialisation de
       l'interpréteur et la propagera à la requête originale, provoquant ainsi
       l'annulation de la transaction ou sous-transaction courante.
      </p><p>
       Le code Perl est limité à une seule ligne. Un code plus long peut
       être placé dans un module et chargé par <code class="literal">on_init</code>.
       Exemples:
       </p><pre class="programlisting">
plperl.on_init = 'require "plperlinit.pl"'
plperl.on_init = 'use lib "/my/app"; use MyApp::PgInit;'
       </pre><p>
      </p><p>
       Tous les modules chargés par <code class="literal">plperl.on_init</code>, directement
       ou indirectement, seront disponibles depuis <code class="literal">plperl</code>.
       Cela entraîne un problème de sécurité potentiel. Pour consulter
       la liste des modules chargés, vous pouvez utiliser :
       </p><pre class="programlisting">
DO 'elog(WARNING, join ", ", sort keys %INC)' LANGUAGE plperl;
       </pre><p>
      </p><p>
       L'initialisation aura lieu au sein du postmaster si la librairie <code class="literal">plperl</code>
       est incluse dans le paramètre <a class="xref" href="runtime-config-client.html#GUC-SHARED-PRELOAD-LIBRARIES">shared_preload_libraries</a>),
       auquel cas une plus grande attention doit être portée au risque de
       déstabiliser ce dernier. La raison principale d'utilisation de cette
       fonctionnalité est que les modules Perl chargés par
       <code class="literal">plperl.on_init</code> doivent être chargés seulement au
       démarrage de postmaster, et seront instantanément disponible sans
       surcoût dans chaque session individuelle. Néanmoins, gardez en tête
       que la surcharge est seulement évitée pour le premier interpréteur Perl
       utilisé par une session de base de données  --  soit PL/PerlU, soit
       PL/Perl pour le premier rôle SQL qui appelle une fonction PL/Perl. Tout
       interpréteur Perl supplémentaire créé dans une session de base aura à
       exécuter <code class="literal">plperl.on_init</code>. De plus, sur Windows, il n'y
       aura aucun gain avec le préchargement car l'interpréteur Perl créé par le
       processus postmaster ne se propage pas aux processus fils.
      </p><p>
       Ce paramètre ne peut être positionné que dans le fichier <code class="filename">postgresql.conf</code> ou
       depuis la ligne de commande de démarrage du serveur.
      </p></dd><dt id="GUC-PLPERL-ON-PLPERL-INIT"><span class="term">
      <code class="varname">plperl.on_plperl_init</code> (<code class="type">string</code>)
      <a id="id-1.8.10.16.2.3.2.1.3" class="indexterm"></a>
     <br /></span><span class="term">
      <code class="varname">plperl.on_plperlu_init</code> (<code class="type">string</code>)
      <a id="id-1.8.10.16.2.3.2.2.3" class="indexterm"></a>
     </span> <a href="#GUC-PLPERL-ON-PLPERL-INIT" class="id_link">#</a></dt><dd><p>
       Ces paramètres spécifient le code Perl à exécuter quand un interpréteur
       Perl est spécialisé respectivement pour <code class="literal">plperl</code> ou
       <code class="literal">plperlu</code>. Ceci n'arrivera que quand une fonction
       PL/Perl ou PL/PerlU est exécutée la première fois dans une session de
       base de données, ou quand un interpréteur supplémentaire doit être créé
       parce que l'autre langage a été appelé ou parce qu'une fonction PL/Perl
       a été appelée par un nouveau rôle SQL. Ceci suit toute initialisation
       réalisée par <code class="literal">plperl.on_init</code>. Les fonctions SPI ne
       sont pas disponibles quand ce code est exécuté. Le code Perl dans
       <code class="literal">plperl.on_plperl_init</code> est exécuté après le
       <span class="quote">« <span class="quote">verrouillage</span> »</span> de l'interpréteur, et donc il peut seulement
       réaliser des opérations de confiance.
      </p><p>
       Si le code lève une erreur, il interrompra l'initialisation et la
       propagera à la requête originale, provoquant ainsi l'annulation de la
       transaction ou sous-transaction courante. Toute action déjà réalisée
       dans Perl ne sera pas défaite ; néanmoins, cet interpréteur ne sera
       plus utilisé de nouveau. Si le langage est utilisé de nouveau,
       l'initialisation sera tentée de nouveau avec un nouvel interpréteur Perl.
      </p><p>
       Seuls les superutilisateurs peuvent modifier ces paramètres. Bien que
       ces paramètres peuvent être modifiés dans une session, de tels
       changements n'affecteront pas les interpréteurs Perl qui ont déjà été
       utilisés pour exécuter des fonctions.
      </p></dd><dt id="GUC-PLPERL-USE-STRICT"><span class="term">
      <code class="varname">plperl.use_strict</code> (<code class="type">boolean</code>)
      <a id="id-1.8.10.16.2.3.3.1.3" class="indexterm"></a>
     </span> <a href="#GUC-PLPERL-USE-STRICT" class="id_link">#</a></dt><dd><p>
       Lorsqu'il est positionné à « true », les compilations des fonction
       PL/Perl suivantes auront le pragma <code class="literal">strict</code> activé.
       Ce paramètre n'affecte pas les fonctions déjà compilées au sein de
       la session courante.
      </p></dd></dl></div></div>

### 43\.8\.2\. Limitations et fonctionnalités absentes { id="PLPERL-MISSING" }

<div class="pgContent"><p>
    Les fonctionnalités suivantes ne sont actuellement pas implémentées dans
    PL/Perl, mais peuvent faire l'objet de contributions généreuses de votre part.

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Les fonctions PL/Perl ne peuvent pas s'appeler entre elles.
      </p></li><li class="listitem"><p>
       SPI n'est pas complètement implémenté.
      </p></li><li class="listitem"><p>
       Si vous récupérez des ensembles de données très importants en utilisant
       <code class="literal">spi_exec_query</code>, vous devez être conscient qu'ils
       iront tous en mémoire. Vous pouvez l'éviter en utilisant
       <code class="literal">spi_query</code>/<code class="literal">spi_fetchrow</code> comme
       montré précédemment.
      </p><p>
       Un problème similaire survient si une fonction renvoyant un ensemble
       passe un gros ensemble de lignes à PostgreSQL via
       <code class="literal">return</code>. Vous pouvez l'éviter aussi en utilisant à la
       place <code class="literal">return_next</code> pour chaque ligne renvoyée, comme
       indiqué précédemment.
      </p></li><li class="listitem"><p>
       Lorsqu'une session se termine normalement, et pas à cause d'une erreur fatale,
       tous les blocs <code class="literal">END</code> qui ont été définis sont exécutés.
       Actuellement, aucune autre action n'est réalisée.
       Spécifiquement, les descripteurs de fichiers ne sont pas vidés automatiquement
       et les objets ne sont pas détruits automatiquement.
      </p></li></ul></div><p>
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="plperl-event-triggers.html" title="43.7. Triggers sur événements avec PL/Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 43.7. Triggers sur événements avec PL/Perl</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="plperl.html" title="Chapitre 43. PL/Perl  --  Langage de procédures Perl"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/plperl-under-the-hood.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plpython.html" title="Chapitre 44. PL/Python  --  Langage de procédures Python">Chapitre 44. PL/Python  --  Langage de procédures Python <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/plperl-under-the-hood.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/plperl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
