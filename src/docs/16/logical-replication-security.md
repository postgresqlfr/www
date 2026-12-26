<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>31.9. Sécurité</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="logical-replication-monitoring.html" title="31.8. Supervision" /><link rel="next" href="logical-replication-config.html" title="31.10. Paramètres de configuration" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Sécurité</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication-monitoring.html" title="31.8. Supervision">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 31. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication-config.html" title="31.10. Paramètres de configuration">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">31.8. Supervision </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 31.10. Paramètres de configuration</td></tr></table></div><div class="sect1" id="LOGICAL-REPLICATION-SECURITY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">31.9. Sécurité <a href="#LOGICAL-REPLICATION-SECURITY" class="id_link">#</a></h2></div></div></div><p>
   Le rôle utilisée pour la réplication doit avoir l'attribut
   <code class="literal">REPLICATION</code> (ou être un superutilisateur). Si le rôle ne
   dispose pas des attributs <code class="literal">SUPERUSER</code> et
   <code class="literal">BYPASSRLS</code>, les politiques de sécurité niveau ligne du
   publieur peuvent s'exécuter. Si le rôle n'a pas confiance en tous les
   propriétaires de tables, incluez
   <code class="literal">options=-crow_security=off</code> dans la chaîne de
   connexion ;: si un propriétaire de table ajoute ensuite une politique de
   sécurité de ligne, cette configuration imposera un arrêt de la réplication
   plutôt qu'une exécution de la politique. L'accès de ce rôle à l'instance doit
   avoir été déclaré dans <code class="filename">pg_hba.conf</code> et ce rôle doit avoir
   l'attribut <code class="literal">LOGIN</code>.
  </p><p>
   Le nom du plugin en sortie utilisé par la connexion de réplication doit être
   inclus dans le paramètre <a class="xref" href="runtime-config-replication.html#GUC-OUTPUT-PLUGIN-LIBRARIES">output_plugin_libraries</a> du
   serveur. (Pour les abonnés, le nom du plugin qui est utilisé est
   <code class="literal">pgoutput</code>.) Les super-utilisateurs peuvent modifier la
   liste de confiance par-connexion, en incluant
   <code class="literal">options=-coutput_plugin_libraries=...</code> dans la chaîne de
   connexion.
  </p><p>
   Pour être capable de copier les données originales de la table, le rôle
   utilisé pour la connexion de réplication doit avoir le droit
   <code class="literal">SELECT</code> sur une table publiée (ou être un
   superutilisateur).
  </p><p>
   Pour créer une publication, l'utilisateur doit avoir le droit
   <code class="literal">CREATE</code> pour la base de données.
  </p><p>
   Pour ajouter des tables à une publication, l'utilisateur doit être
   propriétaire de ces tables. Pour ajouter toutes les tables d'un schéma dans
   une publication, l'utilisateur doit avoir l'attribut
   <code class="literal">SUPERUSER</code>. Pour créer une publication qui publie toutes
   les tables ou toutes les tables d'un schéma automatiquement, l'utilisateur
   doit avoir l'attribut <code class="literal">SUPERUSER</code>.
  </p><p>
   Actuellement, il n'y a aucun droit sur les abonnements. Tout abonnement (qui
   est capable de se connecter) peut accéder à n'importe quelle publication. Ainsi,
   si vous avez l'intention de cacher certaines informations à certains abonnés, en utilisant
   le filtrage de ligne ou les listes de colonnes, ou en n'ajoutant pas la totalité de la table
   à la publication, soyez averti que les autres publications dans la même base de données
   pourront exposer les mêmes informations. Les droits de publication pourront être
   ajoutés à <span class="productname">PostgreSQL</span> dans le futur pour permettre un
   contrôle d'accès plus fin.
  </p><p>
   Pour créer un abonnement, l'utilisateur doit avoir les droits du
   rôle <code class="literal">pg_create_subscription</code> ainsi que le droit
   <code class="literal">CREATE</code> sur la base de données.
  </p><p>
   Le processus d'application de l'abonnement va, au niveau de la session, s'exécuter
   avec les droits du propriétaire de l'abonnement. Cependant, quand une opération
   d'insertion, de mise à jour, de suppression ou de troncation est effectuée sur
   un table donnée, le rôle sera interverti avec celui du propriétaire de la table
   et l'opération effectuée avec les droits du propriétaire de la table.
   Cela signifie que le propriétaire de l'abonnement doit pouvoir faire un
   <code class="literal">SET ROLE</code> sur chacun des rôles propriétaires des tables répliquées.
  </p><p>
   Si l'abonnement a été configuré avec <code class="literal">run_as_owner = true</code>,
   alors aucun changement d'utilisateur ne sera possible. À la place,
   les opérations seront effectuées avec les droits du propriétaire de l'abonnement.
   Dans ce cas, le propriétaire de l'abonnement nécessite seulement des droits
   pour <code class="literal">SELECT</code>, <code class="literal">INSERT</code>,
   <code class="literal">UPDATE</code> et <code class="literal">DELETE</code> sur les tables cibles,
   et n'a pas besoin de droits pour faire un <code class="literal">SET ROLE</code> sur
   les propriétaires des tables. Cependant, cela implique aussi que n'importe
   quel utilisateur propriétaire de table sur laquelle la réplication s'applique,
   pourra exécuter du code arbitrairement avec les droits du propriétaire de
   l'abonnement. Par exemple, ils pourront effectuer cela simplement en
   attachant un trigger à une des tables dont ils sont propriétaires.
   Parce qu'il est fortement indésirable de permettre à un rôle d'assumer librement
   les droits d'un autre, cette option devrait être évitée sauf si la sécurité
   de la base de données n'est pas un problème.
  </p><p>
   Sur le publieur, les droits sont vérifiés uniquement au démarrage de la
   connexion de réplication et ne sont pas vérifiés de nouveau à chaque fois
   qu'un enregistrement de changement est lu.
  </p><p>
   Sur l'abonné, les droits du propriétaire de la souscription sont vérifiés à
   chaque application d'une transaction. Si un processus worker est en cours de
   traitement pour appliquer une transaction au moment où le propriétaire de la
   souscription est changé dans une transaction concurrente, l'application de la
   transaction en cours continuera sous les droits de l'ancien propriétaire.
  </p></div></div></body></html>