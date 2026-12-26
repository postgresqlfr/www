<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>45.8. PL/Perl sous le capot</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="plperl-event-triggers.html" title="45.7. Triggers sur événements avec PL/Perl" /><link rel="next" href="plpython.html" title="Chapitre 46. PL/Python -- Langage de procédures Python" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="plperl.html">PL/Perl  --  Langage de procédures Perl</a></span> » <span class="breadcrumb-node">PL/Perl sous le capot</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="plperl-event-triggers.html" title="45.7. Triggers sur événements avec PL/Perl">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="plperl.html" title="Chapitre 45. PL/Perl  --  Langage de procédures Perl">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plpython.html" title="Chapitre 46. PL/Python  --  Langage de procédures Python">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">45.7. Triggers sur événements avec PL/Perl </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 46. PL/Python  --  Langage de procédures Python</td></tr></table></div><div class="sect1" id="PLPERL-UNDER-THE-HOOD"><div class="titlepage"><div><div><h2 class="title" style="clear: both">45.8. PL/Perl sous le capot <a href="#PLPERL-UNDER-THE-HOOD" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="plperl-under-the-hood.html#PLPERL-CONFIG">45.8.1. Configuration</a></span></dt><dt><span class="sect2"><a href="plperl-under-the-hood.html#PLPERL-MISSING">45.8.2. Limitations et fonctionnalités absentes</a></span></dt></dl></div><div class="sect2" id="PLPERL-CONFIG"><div class="titlepage"><div><div><h3 class="title">45.8.1. Configuration <a href="#PLPERL-CONFIG" class="id_link">#</a></h3></div></div></div><p>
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
      </p></dd></dl></div></div><div class="sect2" id="PLPERL-MISSING"><div class="titlepage"><div><div><h3 class="title">45.8.2. Limitations et fonctionnalités absentes <a href="#PLPERL-MISSING" class="id_link">#</a></h3></div></div></div><p>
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
   </p></div></div></div></body></html>