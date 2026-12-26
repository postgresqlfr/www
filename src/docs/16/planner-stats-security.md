<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>76.3. Statistiques de l'optimiseur et sécurité</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="multivariate-statistics-examples.html" title="76.2. Exemples de statistiques multivariées" /><link rel="next" href="backup-manifest-format.html" title="Chapitre 77. Format de manifeste de sauvegarde" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="planner-stats-details.html">Comment le planificateur utilise les statistiques</a></span> » <span class="breadcrumb-node">Statistiques de l'optimiseur et sécurité</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="multivariate-statistics-examples.html" title="76.2. Exemples de statistiques multivariées">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="planner-stats-details.html" title="Chapitre 76. Comment le planificateur utilise les statistiques">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="backup-manifest-format.html" title="Chapitre 77. Format de manifeste de sauvegarde">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">76.2. Exemples de statistiques multivariées </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 77. Format de manifeste de sauvegarde</td></tr></table></div><div class="sect1" id="PLANNER-STATS-SECURITY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">76.3. Statistiques de l'optimiseur et sécurité <a href="#PLANNER-STATS-SECURITY" class="id_link">#</a></h2></div></div></div><p>
   L'accès à la table <code class="structname">pg_statistic</code> est restreint aux
   superutilisateurs pour que les autres utilisateurs ne puissent apprendre le
   contenu des tables des autres utilisateurs. Certaines fonctions
   d'estimation de la sélectivité utiliseront un opérateur fourni par
   l'utilisateur (soit l'opérateur apparaissant dans la requête, soit un
   opérateur lié) pour analyser les statistiques enregistrées. Par exemple,
   pour déterminer si la valeur la plus commune est applicable, l'estimateur
   de sélectivité devra exécuter l'opérateur <code class="literal">=</code> approprié
   pour comparer la constante de la requête avec la valeur enregistrée. De ce
   fait, la donnée dans <code class="structname">pg_statistic</code> est
   potentielement fournie aux opérateurs définis par l'utilisateur. Un
   opérateur créé de façon approprié peut intentionnellement donner les
   opérandes fournis (par exemple en les enregistrant ou en les écrivant dans
   une table différente) ou en les exposant par erreur en affichant leur
   valeurs dans des messages d'erreur, auxquels cas il pourrait exposer les
   données provenant de <code class="structname">pg_statistic</code> à un utilisateur
   qui ne devrait pas être capable de les voir.
  </p><p>
   Pour empêcher cela, ce qui suit s'applique à toute fonction interne
   d'estimation de la sélectivité. Lors de la planification d'une requête,
   pour pouvoir utiliser les statistiques enregistrées, soit l'utilisateur
   actuel doit avoir le droit <code class="literal">SELECT</code> sur la table ou les
   colonnes impliquées, columns, soit l'opérateur utilisé doit être
   <code class="literal">LEAKPROOF</code> (plus exactement, la fonction utilisée par cet
   opérateur). Dans le cas contraire, l'estimateur de la sélectivité se
   comportera comme si aucune statistique n'était disponible, et le
   planificateur procédera avec les informations par défaut.
  </p><p>
   Si un utilisateur n'a pas le droit requis pour la table ou les colonnes,
   alors dans de nombreux cas, la requête renverra une erreur pour refus de
   droit, auquel cas ce mécanisme est invisible en pratique. Mais si
   l'utilisateur est en train de lire une vue avec une barrière de sécurité,
   alors le planificateur pourrait souhaiter de vérifier les statistiques de
   la table sous-jacente qui n'est normalement pas accessible par
   l'utilisateur. Dans ce cas, l'opérateur devra être sans fuite. Dans le cas
   contraire, les statistiques ne seront pas utilisées. Il n'y a pas de retour
   direct sur cela, en dehors du fait que le plan pourrait être non optimal.
   Si un utilisateur suspecte que cela lui arrive, il pourrait exécuter la
   requête avec un utilisateur disposant de plus de droits pour voir si cela
   cause la génération d'un autre plan.
  </p><p>
   Cette restriction s'applique seulement aux cas où le planificateur aurait
   besoin d'exécuter un opérateur défini par un utilisateur sur une ou
   plusieurs valeurs de <code class="structname">pg_statistic</code>. De ce fait, le
   planificateur a l'autorisation d'utiliser des informations statistiques
   génériques, telles que la fraction de valeurs nulles ou le nombre de
   valeurs distinctes dans une colonne, quelque soit les droits d'accès.
  </p><p>
   Les fonctions d'estimation de la sélectivité contenues dans des extensions
   de tierces parties qui opèrent potentiellement sur des statistiques avec
   des opérateurs définis par les utilisateurs devraient suivre les mêmes
   règles de sécurité. Consultez le code source de PostgreSQL pour des
   exemples.
  </p></div></div></body></html>