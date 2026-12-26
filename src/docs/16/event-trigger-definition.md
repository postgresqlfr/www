<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>40.1. Aperçu du fonctionnement des triggers sur événement</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="event-triggers.html" title="Chapitre 40. Triggers sur événement" /><link rel="next" href="event-trigger-matrix.html" title="40.2. Matrice de déclenchement des triggers sur événement" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="event-triggers.html">Triggers sur événement</a></span> » <span class="breadcrumb-node">Aperçu du fonctionnement des triggers sur événement</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="event-triggers.html" title="Chapitre 40. Triggers sur événement">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="event-triggers.html" title="Chapitre 40. Triggers sur événement">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="event-trigger-matrix.html" title="40.2. Matrice de déclenchement des triggers sur événement">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 40. Triggers sur événement </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 40.2. Matrice de déclenchement des triggers sur événement</td></tr></table></div><div class="sect1" id="EVENT-TRIGGER-DEFINITION"><div class="titlepage"><div><div><h2 class="title" style="clear: both">40.1. Aperçu du fonctionnement des triggers sur événement <a href="#EVENT-TRIGGER-DEFINITION" class="id_link">#</a></h2></div></div></div><p>
   Un trigger sur événement se déclenche chaque fois que l'événement qui lui
   est associé se déclenche sur la base qui lui est définie. Pour le moment,
   les seuls événements supportés sont
   <code class="literal">ddl_command_start</code>,
   <code class="literal">ddl_command_end</code>,
   <code class="literal">table_rewrite</code>
   et <code class="literal">sql_drop</code>.
   Le support pour des événements additionnels pourrait être ajouté dans
   des versions ultérieures.
  </p><p>
   L'événement <code class="literal">ddl_command_start</code> se déclenche juste avant
   l'exécution d'une commande <code class="literal">CREATE</code>, <code class="literal">ALTER</code>,
   <code class="literal">DROP</code>, <code class="literal">SECURITY LABEL</code>,
   <code class="literal">COMMENT</code>, <code class="literal">GRANT</code> ou
   <code class="literal">REVOKE</code>. Aucune vérification n'est effectuée sur
   l'existence ou non de l'objet avant de déclencher le trigger sur événement.
   Attention, cet événement ne se déclenche pas
   pour les commandes DDL visant les objets partagés  --  bases de données, rôles,
   et tablespaces  --  ou pour les commandes visant les triggers sur événement
   eux-même. Le mécanisme de trigger sur événement ne supporte pas ces types
   d'objets.
   <code class="literal">ddl_command_start</code> se déclenche également juste avant
   l'exécution d'une commande <code class="literal">SELECT INTO</code>, celle-ci étant
   l'équivalent de <code class="literal">CREATE TABLE AS</code>.
  </p><p>
   L'événement <code class="literal">ddl_command_end</code> se déclenche juste après
   l'exécution de ces même ensembles de commandes. Pour obtenir
   plus de détails sur les opérations <acronym class="acronym">DDL</acronym> qui
   interviennent, utilisez la fonction renvoyant un ensemble de lignes
   <code class="literal">pg_event_trigger_ddl_commands()</code> à partir du code du
   trigger répondant à l'événement <code class="literal">ddl_command_end</code>
   (voir <a class="xref" href="functions-event-triggers.html" title="9.29. Fonctions de trigger d'événement">Section 9.29</a>). Notez que le trigger
   est exécuté après les actions qui sont intervenues (mais avant
   les validations de transactions), aussi les catalogues systèmes qui
   peuvent être lus ont déjà été modifiés.
  </p><p>
   L'événement <code class="literal">sql_drop</code> se déclenche juste avant le trigger
   sur événement <code class="literal">ddl_command_end</code> pour toute opération qui
   supprime des objets de la base. Pour lister les objets qui ont été supprimés,
   utilisez la fonction retournant des ensembles d'objets <code class="literal">pg_event_trigger_dropped_objects()</code>
   depuis le code du trigger sur événement <code class="literal">sql_drop</code>
   (voir <a class="xref" href="functions-event-triggers.html" title="9.29. Fonctions de trigger d'événement">Section 9.29</a>). Notez que le trigger est
   exécuté après que les objets aient été supprimés du catalogue système, il
   n'est donc plus possible de les examiner.
  </p><p>
   L'événement <code class="literal">table_rewrite</code> se déclenche juste
   avant qu'une table soit modifiée par certaines actions des commandes
   <code class="literal">ALTER TABLE</code> et <code class="literal">ALTER TYPE</code>. Il
   existe d'autres commandes qui permettent de modifier une table, tel
   que <code class="literal">CLUSTER</code> et <code class="literal">VACUUM</code>, mais
   l'événement <code class="literal">table_rewrite</code> n'est pas déclenché
   pour eux.
   Pour trouver l'OID de la table qui a été réécrite, utilisez la fonction
   <code class="literal">pg_event_trigger_table_rewrite_oid()</code> (voir
   <a class="xref" href="functions-event-triggers.html" title="9.29. Fonctions de trigger d'événement">Section 9.29</a>). Pour trouver la raison de la
   réécriture, utilisez la fonction
   <code class="literal">pg_event_trigger_table_rewrite_reason()</code>.
  </p><p>
   Les triggers sur événement (comme les autres fonctions) ne peuvent être
   exécutés dans une transaction annulée. Ainsi, si une commande DDL échoue
   avec une erreur, tout trigger <code class="literal">ddl_command_end</code> associé
   ne sera pas exécuté. Inversement, si un trigger <code class="literal">ddl_command_start</code>
   échoue avec une erreur, aucun autre trigger sur événement ne se déclenchera,
   et aucune tentative ne sera faite pour exécuter la commande elle-même. De
   la même façon, si une commande <code class="literal">ddl_command_end</code> échoue
   avec une erreur, les effets de la commande DDL seront annulés, comme elles
   l'auraient été dans n'importe quel autre cas où la transaction qui la contient
   est annulée.
  </p><p>
   Pour une liste complète des commandes supportées par le mécanisme des
   triggers sur événement, voir
   <a class="xref" href="event-trigger-matrix.html" title="40.2. Matrice de déclenchement des triggers sur événement">Section 40.2</a>.
  </p><p>
   Les triggers sur événement sont créés en utilisant la commande <a class="xref" href="sql-createeventtrigger.html" title="CREATE EVENT TRIGGER"><span class="refentrytitle">CREATE EVENT TRIGGER</span></a>.
   Afin de créer un trigger sur événement, vous devez d'abord créer une
   fonction avec le type de retour spécial <code class="literal">event_trigger</code>.
   Cette fonction n'a pas besoin (et ne devrait pas) retourner de valeur ; le
   type de retour sert uniquement comme signal pour que la fonction soit
   appelée comme un trigger sur événement.
  </p><p>
   Si plus d'un trigger sur événement est défini pour un événement particulier,
   ils seront déclenchés par ordre alphabétique de leur nom.
  </p><p>
   Une définition de trigger peut également spécifier une condition
   <code class="literal">WHEN</code> pour que, par exemple, un trigger
   <code class="literal">ddl_command_start</code> ne soit déclenché que pour des commandes
   particulières que l'utilisateur souhaite intercepter. Une utilisation typique
   de tels triggers serait de restreindre la portée des opérations DDL que les
   utilisateurs peuvent exécuter.
  </p></div></div></body></html>