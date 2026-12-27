---
title: "F.11. dblink -- se connecter à d'autres bases de données PostgreSQL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="appendixes.html">Annexes</a></span> » <span class="breadcrumb-link"><a href="contrib.html">Modules et extensions supplémentaires fournis</a></span> » <span class="breadcrumb-node">dblink  --  se connecter à d'autres bases de données PostgreSQL</span><div class="supported-versions">Supported Versions: <a href="../18/dblink.html">18</a> / <strong>17</strong> / <a href="../16/dblink.html">16</a> / <a href="../15/dblink.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="cube.html" title="F.10. cube  --  un type de données cube multidimensionnel">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="contrib.html" title="Annexe F. Modules et extensions supplémentaires fournis">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="contrib-dblink-connect.html" title="dblink_connect">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">F.10. cube  --  un type de données cube multidimensionnel </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> dblink_connect</td></tr></table></div></div>

## F\.11\. dblink \-\- se connecter à d'autres bases de données PostgreSQL { id="DBLINK" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="refentrytitle"><a href="contrib-dblink-connect.html">dblink_connect</a></span><span class="refpurpose"> — ouvre une connexion persistante vers une base de données
    distante.</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-connect-u.html">dblink_connect_u</a></span><span class="refpurpose"> — ouvre une connexion distante à une base de données de
    façon non sécurisée.</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-disconnect.html">dblink_disconnect</a></span><span class="refpurpose"> — ferme une connexion persistante vers une base de données
    distante.</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-function.html">dblink</a></span><span class="refpurpose"> — exécute une requête sur une base de données
    distante</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-exec.html">dblink_exec</a></span><span class="refpurpose"> — exécute une commande sur une base de données
    distante</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-open.html">dblink_open</a></span><span class="refpurpose"> — ouvre un curseur sur une base de données distante</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-fetch.html">dblink_fetch</a></span><span class="refpurpose"> — renvoie des lignes à partir d'un curseur ouvert sur une
    base de données distante</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-close.html">dblink_close</a></span><span class="refpurpose"> — ferme un curseur sur une base de données distante</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-get-connections.html">dblink_get_connections</a></span><span class="refpurpose"> — renvoie les noms de toutes les connexions nommées
    ouvertes</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-error-message.html">dblink_error_message</a></span><span class="refpurpose"> — récupère le dernier message d'erreur sur la connexion
    nommée</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-send-query.html">dblink_send_query</a></span><span class="refpurpose"> — envoie une requête asynchrone à une base de données
    distante</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-is-busy.html">dblink_is_busy</a></span><span class="refpurpose"> — vérifie si la connexion est occupée par le traitement d'une requête
    asynchrone</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-get-notify.html">dblink_get_notify</a></span><span class="refpurpose"> — récupère les notifications asynchrones sur une
    connexion</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-get-result.html">dblink_get_result</a></span><span class="refpurpose"> — récupère le résultat d'une requête asynchrone</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-cancel-query.html">dblink_cancel_query</a></span><span class="refpurpose"> — annule toute requête en cours d'exécution sur la connexion
    nommée</span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-get-pkey.html">dblink_get_pkey</a></span><span class="refpurpose"> — renvoie la position et le nom des champs de clé primaire
    d'une relation
   </span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-build-sql-insert.html">dblink_build_sql_insert</a></span><span class="refpurpose"> — 
    construit une instruction d'insertion en utilisant un tuple local,
    remplaçant les valeurs des champs de la clé primaire
    avec les valeurs fournies
   </span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-build-sql-delete.html">dblink_build_sql_delete</a></span><span class="refpurpose"> — construit une instruction de suppression en utilisant
    les valeurs fournies pour les champs de la clé primaire
   </span></dt><dt><span class="refentrytitle"><a href="contrib-dblink-build-sql-update.html">dblink_build_sql_update</a></span><span class="refpurpose"> — construit une instruction de mise à jour à partir d'un tuple
    local, en remplaçant les valeurs des champs de la clé primaire par celles
    fournies
   </span></dt></dl></div><a id="id-1.11.7.22.2" class="indexterm"></a><p>
  <code class="filename">dblink</code> est un module qui permet de se connecter à
  d'autres bases de données <span class="productname">PostgreSQL</span> depuis
  une session de base de données.
 </p><p>
  <code class="filename">dblink</code> peut indiquer les attentes d'événements suivants
  sous le type <code class="literal">Extension</code>.
 </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">DblinkConnect</code></span></dt><dd><p>
     En attente de l'établissement d'une connexion au serveur distant.
    </p></dd><dt><span class="term"><code class="literal">DblinkGetConnect</code></span></dt><dd><p>
     En attente de l'établissement d'une connexion au serveur distant
     alors qu'il n'a pas pu être trouvé dans la liste des connexions
     déjà ouvertes.
    </p></dd><dt><span class="term"><code class="literal">DblinkGetResult</code></span></dt><dd><p>
     En attente de la réception des résultats d'une requête à partir du
     serveur distant.
    </p></dd></dl></div><p>
  Voir aussi <a class="xref" href="postgres-fdw.html" title="F.36. postgres_fdw -- accéder à des données enregistrées dans des serveurs PostgreSQL externes">postgres_fdw</a>, qui fournit à peu près les mêmes
  fonctionnalités en utilisant une infrastructure plus moderne et respectant
  les standards.
 </p></div>
