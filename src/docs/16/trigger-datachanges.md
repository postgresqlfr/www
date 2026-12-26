<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>39.2. Visibilité des modifications des données</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="trigger-definition.html" title="39.1. Aperçu du comportement des triggers" /><link rel="next" href="trigger-interface.html" title="39.3. Écrire des fonctions triggers en C" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="triggers.html">Triggers (triggers)</a></span> » <span class="breadcrumb-node">Visibilité des modifications des données</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="trigger-definition.html" title="39.1. Aperçu du comportement des triggers">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="triggers.html" title="Chapitre 39. Triggers (triggers)">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="trigger-interface.html" title="39.3. Écrire des fonctions triggers en C">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">39.1. Aperçu du comportement des triggers </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 39.3. Écrire des fonctions triggers en C</td></tr></table></div><div class="sect1" id="TRIGGER-DATACHANGES"><div class="titlepage"><div><div><h2 class="title" style="clear: both">39.2. Visibilité des modifications des données <a href="#TRIGGER-DATACHANGES" class="id_link">#</a></h2></div></div></div><p>
   Si vous exécutez des commandes SQL dans votre fonction SQL et que ces
   commandes accèdent à la table pour laquelle vous créez ce trigger,
   alors vous avez besoin de connaître les règles de visibilité des données
   car elles déterminent si les commandes SQL voient les modifications de données pour
   lesquelles est exécuté le trigger. En bref :

   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      Les triggers niveau instruction suivent des règles de visibilité
      simples : aucune des modifications réalisées par une instruction
      n'est visible aux triggers niveau instruction appelés avant
      l'instruction alors que toutes les modifications sont visibles aux
      triggers <code class="literal">AFTER</code> niveau instruction.
     </p></li><li class="listitem"><p>
      Les modifications de données (insertion, mise à jour ou suppression)
      lançant le trigger ne sont naturellement <span class="emphasis"><em>pas</em></span>
      visibles aux commandes SQL exécutées dans un trigger <code class="literal">BEFORE</code> en mode
      ligne parce qu'elles ne sont pas encore survenues.
     </p></li><li class="listitem"><p>
      Néanmoins, les commandes SQL exécutées par un trigger <code class="literal">BEFORE</code> en mode
      ligne <span class="emphasis"><em>verront</em></span> les effets des modifications de données
      pour les lignes précédemment traitées dans la même commande externe. Ceci
      requiert une grande attention car l'ordre des événements de modification
      n'est en général pas prévisible ; une commande SQL affectant
      plusieurs lignes pourrait visiter les lignes dans n'importe quel ordre.
     </p></li><li class="listitem"><p>
      De façon similaire, un trigger niveau ligne de type <code class="literal">INSTEAD
       OF</code> verra les effets des modifications de données réalisées
      par l'exécution des autres triggers <code class="literal">INSTEAD
       OF</code> dans la même commande.
     </p></li><li class="listitem"><p>
      Quand un trigger <code class="literal">AFTER</code> en mode ligne est exécuté, toutes les
      modifications de données réalisées par la commande externe sont déjà
      terminées et sont visibles par la fonction appelée par le trigger.
     </p></li></ul></div><p>
  </p><p>
   Si votre fonction trigger est écrite dans un des langages de procédures
   standard, alors les instructions ci-desus s'appliquent seulement si la
   fonction est déclarée <code class="literal">VOLATILE</code>. Les fonctions déclarées
   <code class="literal">STABLE</code> ou <code class="literal">IMMUTABLE</code> ne verront pas
   les modifications réalisées par la commande appelante dans tous les cas.
  </p><p>
   Il existe plus d'informations sur les règles de visibilité des données dans
   la <a class="xref" href="spi-visibility.html" title="47.5. Visibilité des modifications de données">Section 47.5</a>. L'exemple dans la <a class="xref" href="trigger-example.html" title="39.4. Un exemple complet de trigger">Section 39.4</a> contient une démonstration de ces règles.
  </p></div></div></body></html>