<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>20.12. Gestion des verrous</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="runtime-config-client.html" title="20.11. Valeurs par défaut des connexions client" /><link rel="next" href="runtime-config-compatible.html" title="20.13. Compatibilité de version et de plateforme" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="runtime-config.html">Configuration du serveur</a></span> » <span class="breadcrumb-node">Gestion des verrous</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="runtime-config-client.html" title="20.11. Valeurs par défaut des connexions client">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="runtime-config-compatible.html" title="20.13. Compatibilité de version et de plateforme">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">20.11. Valeurs par défaut des connexions client </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 20.13. Compatibilité de version et de plateforme</td></tr></table></div><div class="sect1" id="RUNTIME-CONFIG-LOCKS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">20.12. Gestion des verrous <a href="#RUNTIME-CONFIG-LOCKS" class="id_link">#</a></h2></div></div></div><div class="variablelist"><dl class="variablelist"><dt id="GUC-DEADLOCK-TIMEOUT"><span class="term"><code class="varname">deadlock_timeout</code> (<code class="type">integer</code>)</span> <a href="#GUC-DEADLOCK-TIMEOUT" class="id_link">#</a></dt><dd><a id="id-1.6.7.15.2.1.2.1" class="indexterm"></a><a id="id-1.6.7.15.2.1.2.2" class="indexterm"></a><a id="id-1.6.7.15.2.1.2.3" class="indexterm"></a><p>
        Durée totale d'attente d'un verrou avant de tester une condition de
        verrou mort (<span class="foreignphrase"><em class="foreignphrase">deadlock</em></span>). Le test de
        verrou mort est très coûteux, le serveur ne l'effectue donc pas à
        chaque fois qu'il attend un verrou. Les développeurs supposent (de
        façon optimiste ?) que les verrous morts sont rares dans les
        applications en production et attendent simplement un verrou pendant
        un certain temps avant de lancer une recherche de blocage. Augmenter
        cette valeur réduit le temps perdu en recherches inutiles de verrous
        morts mais retarde la détection de vraies erreurs de verrous morts. Si
        cette valeur est indiquée sans unité, elle est comprise comme un
        nombre de millisecondes. La valeur par défaut est une seconde
        (<code class="literal">1s</code>), ce qui est probablement la plus petite valeur
        pratique. Sur un serveur en pleine charge, elle peut être augmentée.
        Idéalement, ce paramétrage doit dépasser le temps typique d'une
        transaction de façon à augmenter la probabilité qu'un verrou soit
        relâché avant que le processus en attente ne décide de lancer une
        recherche de verrous morts. Seuls les superutilisateurs et les utilisateurs
        disposant des droits <code class="literal">SET</code> adéquats peuvent
        modifier cette configuration.
       </p><p>
        Quand <a class="xref" href="runtime-config-logging.html#GUC-LOG-LOCK-WAITS">log_lock_waits</a> est configuré, ce paramètre
        détermine aussi la durée d'attente avant qu'un message ne soit
        enregistré dans les journaux concernant cette attente. Pour comprendre
        ces délais de verrouillage, il peut être utile de configurer
        <code class="varname">deadlock_timeout</code> à une valeur extraordinairement
        basse.
       </p></dd><dt id="GUC-MAX-LOCKS-PER-TRANSACTION"><span class="term"><code class="varname">max_locks_per_transaction</code> (<code class="type">integer</code>)</span> <a href="#GUC-MAX-LOCKS-PER-TRANSACTION" class="id_link">#</a></dt><dd><a id="id-1.6.7.15.2.2.2.1" class="indexterm"></a><p>
        La table des verrous partagés dispose d'un espace pour
        <code class="varname">max_locks_per_transaction</code> objets (par exemple, des
        tables) par processus serveur ou transaction préparée.  Donc pas plus de
        ce nombre d'objets distincts peuvent être verrouillés à la fois.  Ce
        paramètre limite le nombre moyen de verrous d'objets utilisés par chaque
        transaction ; les transactions individuelles peuvent verrouiller
        plus d'objets tant que les verrous de toutes les transactions peuvent
        être contenus dans la table des verrous. Cette valeur est illimitée.  La
        valeur par défaut, 64, s'est avérée suffisante par le passé, mais vous
        devrez peut-être augmenter cette valeur si vous avez des requêtes qui
        utilisent de nombreuses tables différentes au cours d'une même
        transaction, par exemple une requête sur une table parent avec plusieurs
        enfants. Ce paramètre ne peut être défini qu'au démarrage du serveur.
       </p><p>
        Lors de l'exécution d'un serveur en attente, vous devez configurer ce
        paramètre à la même valeur ou à une valeur plus importante que sur le
        serveur primaire. Sinon, des requêtes pourraient ne pas être autorisées
        sur le serveur en attente.
       </p></dd><dt id="GUC-MAX-PRED-LOCKS-PER-TRANSACTION"><span class="term"><code class="varname">max_pred_locks_per_transaction</code> (<code class="type">integer</code>)</span> <a href="#GUC-MAX-PRED-LOCKS-PER-TRANSACTION" class="id_link">#</a></dt><dd><a id="id-1.6.7.15.2.3.2.1" class="indexterm"></a><p>
        La table partagée de verrouillage avec prédicat dispose d'un espace pour
        <code class="varname">max_pred_locks_per_transaction</code> objets
        (par exemple, des tables) par processus serveur ou transaction préparée ;
        Du coup, pas plus que ce nombre d'objets distincts
        peut être verrouillé à un instant. Ce paramètre limite le
        nombre moyen de verrous d'objet utilisés pour chaque
        transaction ; les transactions individuelles peuvent
        verrouiller plus d'objets à condition que les verrous de toutes
        les transactions tiennent dans la table des verrous. Ce n'est
        <span class="emphasis"><em>pas</em></span> le nombre de lignes qui peuvent être
        verrouillées, cette valeur étant illimitée. La valeur par défaut,
        64, a prouvé être suffisante dans les tests mais vous
        pouvez avoir besoin d'augmenter cette valeur si vous avez des
        clients qui touchent beaucoup de tables différentes dans une
        seule transaction sérialisable. Ce paramètre n'est configurable
        qu'au lancement du serveur.
       </p></dd><dt id="GUC-MAX-PRED-LOCKS-PER-RELATION"><span class="term"><code class="varname">max_pred_locks_per_relation</code> (<code class="type">integer</code>)
      <a id="id-1.6.7.15.2.4.1.3" class="indexterm"></a>
      </span> <a href="#GUC-MAX-PRED-LOCKS-PER-RELATION" class="id_link">#</a></dt><dd><p>
        Cela contrôle le nombre de pages ou de lignes d'une unique relation
        peut verrouiller au niveau du prédicat avant que le verrou soit promis
        pour couvrir l'intégralité de la relation.  Des valeurs supérieures ou
        égales à zéro signifient une limite absolue, alors que des valeur
        négatives signifient <a class="xref" href="runtime-config-locks.html#GUC-MAX-PRED-LOCKS-PER-TRANSACTION">max_pred_locks_per_transaction</a> par la valeur absolue de
        ce paramètre.  La valeur par défaut est -2, ce qui permet de conserver
        le comportement des anciennes version de
        <span class="productname">PostgreSQL</span>.
        Ce paramètre peut uniquement être modifié dans le fichier
        <code class="filename">postgresql.conf</code> ou indiqué sur la ligne de
        commande.
       </p></dd><dt id="GUC-MAX-PRED-LOCKS-PER-PAGE"><span class="term"><code class="varname">max_pred_locks_per_page</code> (<code class="type">integer</code>)
      <a id="id-1.6.7.15.2.5.1.3" class="indexterm"></a>
      </span> <a href="#GUC-MAX-PRED-LOCKS-PER-PAGE" class="id_link">#</a></dt><dd><p>
        Ceci contrôle combien de lignes sur une seule page peuvent être
        verrouillées avec prédicat avant que le verrou ne soit promu pour
        couvrir la page complète. La valeur par défaut est 2. Ce paramètre
        peut seulement être configuré dans le fichier
        <code class="filename">postgresql.conf</code> ou sur la ligne de commande du
        serveur.
       </p></dd></dl></div></div></div></body></html>