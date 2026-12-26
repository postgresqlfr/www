<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>15.2. Quand la parallélisation des requêtes peut-elle être utilisée ?</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="how-parallel-query-works.html" title="15.1. Comment fonctionne la parallélisation des requêtes" /><link rel="next" href="parallel-plans.html" title="15.3. Plans parallélisés" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="parallel-query.html">Requêtes parallélisées</a></span> » <span class="breadcrumb-node">Quand la parallélisation des requêtes peut-elle être utilisée ?</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="how-parallel-query-works.html" title="15.1. Comment fonctionne la parallélisation des requêtes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="parallel-query.html" title="Chapitre 15. Requêtes parallélisées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="parallel-plans.html" title="15.3. Plans parallélisés">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">15.1. Comment fonctionne la parallélisation des requêtes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 15.3. Plans parallélisés</td></tr></table></div><div class="sect1" id="WHEN-CAN-PARALLEL-QUERY-BE-USED"><div class="titlepage"><div><div><h2 class="title" style="clear: both">15.2. Quand la parallélisation des requêtes peut-elle être utilisée ? <a href="#WHEN-CAN-PARALLEL-QUERY-BE-USED" class="id_link">#</a></h2></div></div></div><p>
   Il existe plusieurs paramètres pouvant empêcher le planificateur
   de la requête de générer un plan parallélisé quelles que soient les
   circonstances. Pour faire en sorte que des plans parallélisés puissent
   être générés, les paramètres suivants doivent être configurés ainsi :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     <a class="xref" href="runtime-config-resource.html#GUC-MAX-PARALLEL-WORKERS-PER-GATHER">max_parallel_workers_per_gather</a> doit être
     configuré à une valeur strictement positive. Ceci est un cas spécial
     du principe plus général qu'il n'y aura pas plus de
     <span class="foreignphrase"><em class="foreignphrase">workers</em></span> que le nombre configuré via
     <code class="varname">max_parallel_workers_per_gather</code>.
    </p></li></ul></div><p>
   De plus, le système ne doit pas fonctionner en mode mono-utilisateur.
   Comme le système de bases de données entier fonctionne alors avec un seul
   processus, aucun <span class="foreignphrase"><em class="foreignphrase">background
    worker</em></span> ne sera disponible.
  </p><p>
   Même quand il est possible, dans l'absolu, de générer des plans pour
   des requêtes parallélisées, le planificateur n'en générera pas
   pour une requête donnée si une des conditions suivantes se vérifie :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     La requête écrit des données ou verrouille des lignes de la base. Si une
     requête contient une opération de modification de données, soit au
     niveau supérieur, soit dans une CTE, aucun plan parallèle ne peut être
     généré pour cette requête. Il existe des exceptions : les commandes
     suivantes qui créent une nouvelle table et la remplissent. Un plan
     parallélisé peut être utilisé pour le <code class="literal">SELECT</code>
     sous-jacent de la requête :

     </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: circle; "><li class="listitem"><p><code class="command">CREATE TABLE ... AS</code></p></li><li class="listitem"><p><code class="command">SELECT INTO</code></p></li><li class="listitem"><p><code class="command">CREATE MATERIALIZED VIEW</code></p></li><li class="listitem"><p><code class="command">REFRESH MATERIALIZED VIEW</code></p></li></ul></div><p>
    </p></li><li class="listitem"><p>
     La requête est susceptible d'être suspendue durant l'exécution. Dans des
     situations où le système pense qu'une exécution pourrait être partielle ou
     incrémentale, aucun plan parallèle n'est généré.
     Par exemple, un curseur créé avec <a class="link" href="sql-declare.html" title="DECLARE">DECLARE CURSOR</a> n'utilisera jamais un plan
     parallélisé. De façon similaire, une boucle PL/pgSQL de la forme
     <code class="literal">FOR x IN query LOOP .. END LOOP</code> n'utilisera jamais
     un plan parallélisé, car le système est incapable de vérifier que le
     code dans la boucle peut s'exécuter en toute sécurité avec une requête
     parallélisée.
    </p></li><li class="listitem"><p>
     La requête utilise une fonction marquée
     <code class="literal">PARALLEL UNSAFE</code> (à parallélisation non sûre).
     La plupart des fonctions systèmes sont
     <code class="literal">PARALLEL SAFE</code> (à parallélisation sûre),
     mais les fonctions utilisateurs sont marquées
     <code class="literal">PARALLEL UNSAFE</code> par défaut. Voir la discussion
     de <a class="xref" href="parallel-safety.html" title="15.4. Sécurité de la parallélisation">Section 15.4</a>.
    </p></li><li class="listitem"><p>
     La requête est exécutée à l'intérieur d'une autre requête qui est déjà
     parallélisée. Par exemple, si une fonction appelée par une requête
     parallélisée exécute elle-même une requête SQL, celle-ci
     n'utilisera jamais un plan parallélisé. Ceci est une limitation de
     l'implémentation actuelle, mais il ne serait pas forcément souhaitable de la
     supprimer, car cela pourrait mener à ce qu'une seule requête
     utilise un très grand nombre de processus.
    </p></li></ul></div><p>
   Même quand un plan parallélisé est généré pour une requête donnée,
   certaines circonstances rendront impossible l'exécution en
   parallèle. Si cela arrive, le
   <span class="foreignphrase"><em class="foreignphrase">leader</em></span> exécutera tout seul la portion du
   plan sous le nœud <code class="literal">Gather</code>, pratiquement comme s'il
   n'était pas là. Ceci
   surviendra si une des conditions suivantes est vérifiée :
  </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
     Aucun <span class="foreignphrase"><em class="foreignphrase">background worker</em></span> ne peut être
     obtenu à cause de la limitation sur le nombre total de
     <span class="foreignphrase"><em class="foreignphrase">background workers</em></span>, due au paramètre
     <a class="xref" href="runtime-config-resource.html#GUC-MAX-WORKER-PROCESSES">max_worker_processes</a>.
    </p></li><li class="listitem"><p>
     Aucun background worker ne peut être obtenu à cause de la limitation
     sur le nombre total de <span class="foreignphrase"><em class="foreignphrase">background workers</em></span>,
     démarrés dans le cadre de requêtes parallèles,
     qui ne peut pas dépasser <a class="xref" href="runtime-config-resource.html#GUC-MAX-PARALLEL-WORKERS">max_parallel_workers</a>.
    </p></li><li class="listitem"><p>
     Le client envoie un message Execute avec un nombre de lignes à récupérer
     différent de zéro. Voir la discussion sur le <a class="link" href="protocol-flow.html#PROTOCOL-FLOW-EXT-QUERY" title="55.2.3. Requête étendue">protocole de requête étendu</a>.
     Comme la bibliothèque <a class="link" href="libpq.html" title="Chapitre 34. libpq -- Bibliothèque C">libpq</a> ne fournit
     actuellement aucun moyen pour envoyer ce type de message, cela ne peut
     survenir qu'en utilisant un client qui ne se base
     pas sur la libpq. Si cela arrive fréquemment, ce pourrait être une
     bonne idée de configurer <a class="xref" href="runtime-config-resource.html#GUC-MAX-PARALLEL-WORKERS-PER-GATHER">max_parallel_workers_per_gather</a> à zéro pour les
     sessions concernées, pour éviter de générer des plans
     de requêtes non optimaux s'ils sont exécutés de façon sérialisée.
    </p></li></ul></div></div></div></body></html>