<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>13.5. Gestion des échecs de sérialisation</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="applevel-consistency.html" title="13.4. Vérification de cohérence des données au niveau de l'application" /><link rel="next" href="mvcc-caveats.html" title="13.6. Avertissements" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="mvcc.html">Contrôle d'accès simultané</a></span> » <span class="breadcrumb-node">Gestion des échecs de sérialisation</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="applevel-consistency.html" title="13.4. Vérification de cohérence des données au niveau de l'application">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="mvcc.html" title="Chapitre 13. Contrôle d'accès simultané">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="mvcc-caveats.html" title="13.6. Avertissements">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">13.4. Vérification de cohérence des données au niveau de l'application </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 13.6. Avertissements</td></tr></table></div><div class="sect1" id="MVCC-SERIALIZATION-FAILURE-HANDLING"><div class="titlepage"><div><div><h2 class="title" style="clear: both">13.5. Gestion des échecs de sérialisation <a href="#MVCC-SERIALIZATION-FAILURE-HANDLING" class="id_link">#</a></h2></div></div></div><a id="id-1.5.12.8.2" class="indexterm"></a><a id="id-1.5.12.8.3" class="indexterm"></a><p>
   Les niveaux d'isolation Repeatable Read et Serializable peuvent produire des
   erreurs conçues pour empêcher des anomalies de sérialisation.  Comme indiqué
   précédemment, les applications utilisant ces niveaux doivent être préparées
   pour tenter de nouveau les transactions qui échouent suite à des erreurs de
   sérialisation. Ce type de message d'erreur variera suivant les circonstances
   précises, mais il y aura toujours le code SQLSTATE <code class="literal">40001</code>
   (<code class="literal">serialization_failure</code>).
  </p><p>
   Il pourrait aussi être conseillé de reprendre les échecs de deadlock. Ils
   ont le code SQLSTATE <code class="literal">40P01</code>
   (<code class="literal">deadlock_detected</code>).
  </p><p>
   Dans certains cas, il est aussi approprié de tenter de nouveau après des
   échecs d'unicité, qui ont le code SQLSTATE <code class="literal">23505</code>
   (<code class="literal">unique_violation</code>), et des échecs de contrainte
   d'exclusion qui ont le code SQLSTATE <code class="literal">23P01</code>
   (<code class="literal">exclusion_violation</code>). Par exemple, si l'application
   sélectionne une nouvelle valeur pour une clé primaire après l'inspection les
   clés stockées enregistrées, elle pourrait obtenir un échec d'unicité parce
   qu'une autre application a sélectionné la même nouvelle clé en même temps.
   Ceci est en réalité un échec de sérialisation mais le serveur ne le détectera
   pas ainsi parce qu'il ne peut pas <span class="quote">« <span class="quote">voir</span> »</span> la connexion entre la
   valeur insérée et les lectures précédentes. Il existe aussi quelques cas
   spécifiques pour lesquels le serveur renverra une erreur d'unicité ou de
   contrainte d'exclusion même si, en principe, il a suffisamment d'informations
   pour déterminer qu'un problème de sérialisation en est la cause sous-jacente.
   Alors qu'il est recommendable de seulement tester de nouveau les erreurs
   <code class="literal">serialization_failure</code> de façon inconditionnelle, plus
   d'attention est nécessaire lors de nouvelles tentatives avec ces autres codes
   d'erreur car ils pourraient représenter des conditions d'erreur persistentes
   plutôt que des échecs temporaires.
  </p><p>
   Il est important de ré-essayer la transaction complète, incluant toute la
   logique qui décide quel SQL envoyer et/ou quelles valeurs utiliser.  De ce
   fait, <span class="productname">PostgreSQL</span> n'offre pas une capacité de
   tentatives automatiques car il ne peut le faire sans garantie d'exactitude.
  </p><p>
   Une nouvelle tentative ne garantit pas que la transaction nouvellement
   essayée se termine ; plusieurs essais pourraient se révéler nécessaires.
   Dans les cas avec une contention très haute, il est possible que la fin d'une
   transaction demande de nombreuses tentatives. Dans les cas impliquant une
   transaction préparée en conflit, il pourrait être impossible de progresser
   jusqu'à ce que la transaction préparée soit validée ou annulée.
  </p></div></div></body></html>