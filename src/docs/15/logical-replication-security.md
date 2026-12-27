---
title: "31.9. Sécurité"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Sécurité</span><div class="supported-versions">Supported Versions: <a href="../18/logical-replication-security.html">18</a> / <a href="../17/logical-replication-security.html">17</a> / <a href="../16/logical-replication-security.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="logical-replication-monitoring.html" title="31.8. Supervision">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="logical-replication.html" title="Chapitre 31. Réplication logique">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="logical-replication-config.html" title="31.10. Paramètres de configuration">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">31.8. Supervision </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> 31.10. Paramètres de configuration</td></tr></table></div></div>

## 31\.9\. Sécurité { id="LOGICAL-REPLICATION-SECURITY" }

<div class="pgContent"><p>
   Un utilisateur capable de modifier le schéma des tables côté souscription
   peut exécuter un code arbitraire en tant que le rôle propriétaire de la
   souscription qui modifie ces tables. Limitez le propriétaire et le droit
   <code class="literal">TRIGGER</code> sur ces tables aux rôles de confiance. Néanmoins,
   si des utilisateurs sans confiance peuvent créer des tables, utilisez
   seulement des publications qui listent explicitement les tables. Autrement
   dit, créez une souscription <code class="literal">FOR ALL TABLES</code> ou <code class="literal">FOR
   TABLES IN SCHEMA</code> uniquement quand les superutilisateurs ont
   confiance en tous les utilisateurs autorisés à créer une table non temporaire
   sur le publieur ou sur l'abonné.
  </p><p>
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
   Pour créer un abonnement, l'utilisateur doit avoir les droits de
   superutilisateur.
  </p><p>
   Le processus apply lié à un abonnement tournera sur la base de données locale
   avec les droits d'un propriétaire de l'abonnement.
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
  </p></div>
