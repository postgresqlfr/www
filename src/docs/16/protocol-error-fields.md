<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>55.8. Champs des messages d'erreur et de notification</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="protocol-message-formats.html" title="55.7. Formats de message" /><link rel="next" href="protocol-logicalrep-message-formats.html" title="55.9. Formats des messages de la réplication logique" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="protocol.html">Protocole Frontend/Backend</a></span> » <span class="breadcrumb-node">Champs des messages d'erreur et de notification</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="protocol-message-formats.html" title="55.7. Formats de message">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="protocol.html" title="Chapitre 55. Protocole Frontend/Backend">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="protocol-logicalrep-message-formats.html" title="55.9. Formats des messages de la réplication logique">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">55.7. Formats de message </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 55.9. Formats des messages de la réplication logique</td></tr></table></div><div class="sect1" id="PROTOCOL-ERROR-FIELDS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">55.8. Champs des messages d'erreur et de notification <a href="#PROTOCOL-ERROR-FIELDS" class="id_link">#</a></h2></div></div></div><p>
   Cette section décrit les champs qui peuvent apparaître dans des messages
   ErrorResponse et NoticeResponse. Chaque type de champ a un jeton
   d'identification sur un seul octet. Notez que tout type de champ devrait
   apparaître au moins une fois par message.
  </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">S</code></span></dt><dd><p>
      Sévérité : le contenu du champ est <code class="literal">ERROR</code>,
      <code class="literal">FATAL</code>, ou <code class="literal">PANIC</code> (dans un message
      d'erreur), ou <code class="literal">WARNING</code>, <code class="literal">NOTICE</code>,
      <code class="literal">DEBUG</code>, <code class="literal">INFO</code> ou
      <code class="literal">LOG</code> (dans un message de notification), ou une
      traduction localisée d'un de ces messages. Toujours présent.
     </p></dd><dt><span class="term"><code class="literal">V</code></span></dt><dd><p>
      Sévérité : le contenu du champ est <code class="literal">ERROR</code>,
      <code class="literal">FATAL</code>, ou <code class="literal">PANIC</code> (dans un message
      d'erreur), ou <code class="literal">WARNING</code>, <code class="literal">NOTICE</code>,
      <code class="literal">DEBUG</code>, <code class="literal">INFO</code>, ou
      <code class="literal">LOG</code> (dans un message de notification). Ceci est
      identique au champ <code class="literal">S</code> sauf que son contenu n'est jamais
      localisé. Il est présent uniquement dans les messages générés par un
      serveur <span class="productname">PostgreSQL</span> en version 9.6 ou
      ultérieure.
     </p></dd><dt><span class="term"><code class="literal">C</code></span></dt><dd><p>
      Code : le code SQLSTATE pour l'erreur (voir <a class="xref" href="errcodes-appendix.html" title="Annexe A. Codes d'erreur de PostgreSQL">Annexe A</a>). Non localisable. Toujours présent.
     </p></dd><dt><span class="term"><code class="literal">M</code></span></dt><dd><p>
      Message : le message d'erreur principal, lisible par un humain. Il
      doit être précis mais court (typiquement une ligne). Toujours présent.
     </p></dd><dt><span class="term"><code class="literal">D</code></span></dt><dd><p>
      Détail : un message d'erreur secondaire et optionnel apportant plus
      d'informations sur le problème. Pourrait utiliser plusieurs lignes.
     </p></dd><dt><span class="term"><code class="literal">H</code></span></dt><dd><p>
      Astuce : une suggestion optionnelle pour corriger le problème.  Ceci
      doit différer du Détail parce qu'il offre un conseil (potentiellement
      inapproprié) plutôt que des faits certains. Pourrait utiliser plusieurs
      lignes.
     </p></dd><dt><span class="term"><code class="literal">P</code></span></dt><dd><p>
      Position : la valeur du champ est un entier décimal ASCII, indiquant
      la position du curseur sur l'erreur comme un index sur la chaîne requête
      originale. Le premier caractère est à l'index 1, et les positions sont
      mesurées en caractères, et non pas en octets.
     </p></dd><dt><span class="term"><code class="literal">p</code></span></dt><dd><p>
      Position interne : ceci est défini de la même façon que le champ
      <code class="literal">P</code>, mais est utilisé quand la position du curseur fait
      référence à une commande générée en interne plutôt qu'une commande
      exécutée par le client. Le champ <code class="literal">q</code> apparaîtra toujours
      quand ce champ apparaît.
     </p></dd><dt><span class="term"><code class="literal">q</code></span></dt><dd><p>
      Requête interne : le texte d'une commande générée en interne. Cela
      pourrait être une requête SQL exécutée par une fonction PL/pgSQL par
      exemple.
     </p></dd><dt><span class="term"><code class="literal">W</code></span></dt><dd><p>
      Où : une indication du contexte dans lequel l'erreur s'est produite.
      Actuellement, cela inclut la pile d'appels des fonctions en langage
      procédural et les requêtes générées en interne. La trace est composée
      d'une entrée par ligne, la plus récente en premier.
     </p></dd><dt><span class="term"><code class="literal">s</code></span></dt><dd><p>
      Nom du schéma : si l'erreur était associée à un objet particulier
      de la base, le nom du schéma contenant cet objet, s'il existe.
     </p></dd><dt><span class="term"><code class="literal">t</code></span></dt><dd><p>
      Nom de la table : si l'erreur était associée à une table
      particulière, le nom de la table. (Référez-vous au champ du nom de
      schéma pour le nom du schéma de la table.)
     </p></dd><dt><span class="term"><code class="literal">c</code></span></dt><dd><p>
      Nom de la colonne : si l'erreur était associée à une colonne
      particulière de la table, le nom de la colonne. (Référez-vous aux champs
      de nom de schéma et de table pour identifier la table.)
     </p></dd><dt><span class="term"><code class="literal">d</code></span></dt><dd><p>
      Nom du type de données : si l'erreur était associée à un type
      de données particulier, le nom du type de données. (Référez-vous au champ
      du nom de schéma pour le nom du schéma du type de données.)
     </p></dd><dt><span class="term"><code class="literal">n</code></span></dt><dd><p>
      Nom de contrainte : si l'erreur était associée à une contrainte
      particulière, le nom de la contrainte. Référez-vous aux champs listés
      ci-dessus pour la table ou le domaine associé. (Dans ce but, les index
      sont traités comme des contraintes, même si elles n'ont pas été créées
      avec une syntaxe de contrainte.)
     </p></dd><dt><span class="term"><code class="literal">F</code></span></dt><dd><p>
      Fichier : le nom du fichier source où l'erreur a été rapportée.
     </p></dd><dt><span class="term"><code class="literal">L</code></span></dt><dd><p>
      Ligne : le numéro de ligne dans le fichier source où l'erreur a été
      rapportée.
     </p></dd><dt><span class="term"><code class="literal">R</code></span></dt><dd><p>
      Routine : le nom de la routine ayant rapporté l'erreur.
     </p></dd></dl></div><div class="note"><h3 class="title">Note</h3><p>
    Les champs du nom du schéma, de la table, de la colonne, du type de données
    et de la contrainte sont fournis seulement pour un nombre limité de types
    d'erreur ; voir <a class="xref" href="errcodes-appendix.html" title="Annexe A. Codes d'erreur de PostgreSQL">Annexe A</a>. Les clients ne
    doivent pas supposer que la présence d'un de ces champs garantie la présence
    d'un autre champ. Les sources des erreurs observent les relations notées
    ci-dessus, mais les fonctions définies par les utilisateurs pourraient
    utiliser ces champs d'une autre façon. Dans la même veine, les clients ne
    devraient pas supposer que ces champs parlent d'objets actuels dans la base
    actuelle.
   </p></div><p>
   Le client est responsable du formatage des informations affichées ;
   en particulier, il doit diviser les lignes longues si nécessaires. Les
   caractères de retour chariot apparaissant dans les champs du message d'erreur
   doivent être traités comme des changements de paragraphes, pas comme des
   changements de lignes.
  </p></div></div></body></html>