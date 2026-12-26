<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>41.7. Règles contre triggers</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="rules-status.html" title="41.6. Règles et statut de commande" /><link rel="next" href="xplang.html" title="Chapitre 42. Langages de procédures" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="rules.html">Système de règles</a></span> » <span class="breadcrumb-node">Règles contre triggers</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="rules-status.html" title="41.6. Règles et statut de commande">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="rules.html" title="Chapitre 41. Système de règles">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="xplang.html" title="Chapitre 42. Langages de procédures">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">41.6. Règles et statut de commande </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 42. Langages de procédures</td></tr></table></div><div class="sect1" id="RULES-TRIGGERS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">41.7. Règles contre triggers <a href="#RULES-TRIGGERS" class="id_link">#</a></h2></div></div></div><a id="id-1.8.6.12.2" class="indexterm"></a><a id="id-1.8.6.12.3" class="indexterm"></a><p>
   Beaucoup de choses pouvant se faire avec des triggers peuvent aussi
   être implémentées en utilisant le système de règles de
   <span class="productname">PostgreSQL</span>. Un des points qui ne pourra pas être
   implémenté par les règles en certains types de contraintes, notamment les
   clés étrangères. Il est possible de placer une règle qualifiée qui réécrit
   une commande en <code class="literal">nothing</code> si la valeur d'une colonne n'apparaît
   pas dans l'autre table. Mais alors les données sont jetées et ce n'est pas
   une bonne idée. Si des vérifications de valeurs valides sont requises et
   dans le cas où il y a une erreur invalide, un message d'erreur devrait être
   généré et cela devra se faire avec un trigger.
  </p><p>
   Dans ce chapitre, nous avons ciblé l'utilisation des règles pour mettre à
   jour des vues. Tous les exemples de règles de mise à jour de ce chapitre
   peuvent aussi être implémentés en utilisant les triggers
   <code class="literal">INSTEAD OF</code> sur les vues. Écrire ce type de triggers
   est souvent plus facile qu'écrire des règles, tout particulièrement si
   une logique complexe est requise pour réaliser la mise à jour.
  </p><p>
   Pour les éléments qui peuvent être implémentés par les deux, ce qui sera le
   mieux dépend de l'utilisation de la base de données. Un trigger
   est exécuté une fois pour chaque ligne affectée. Une règle modifie la
   requête ou en génère une autre. Donc, si un grand nombre de lignes sont
   affectées pour une instruction, une règle lançant une commande supplémentaire
   sera certainement plus rapide qu'un trigger appelé pour chaque ligne et qui
   devra exécuter ces opérations autant de fois. Néanmoins, l'approche du
   trigger est conceptuellement plus simple que l'approche de la règle et est
   plus facile à utiliser pour les novices.
  </p><p>
   Ici, nous montrons un exemple où le choix d'une règle ou d'un trigger
   joue sur une situation. Voici les deux tables :

   </p><pre class="programlisting">CREATE TABLE ordinateur (
    nom_hote        text,    -- indexé
    constructeur    text     -- indexé
);

CREATE TABLE logiciel (
    logiciel        text,    -- indexé
    nom_hote        text     -- indexé
);
   </pre><p>

   Les deux tables ont plusieurs milliers de lignes et les index sur
   <code class="structfield">nom_hote</code> sont uniques. La règle ou le trigger devrait
   implémenter une contrainte qui supprime les lignes de <code class="literal">logiciel</code>
   référençant un ordinateur supprimé. Le trigger utiliserait cette
   commande :

   </p><pre class="programlisting">DELETE FROM logiciel WHERE nom_hote = $1;
   </pre><p>

   Comme le trigger est appelé pour chaque ligne individuelle supprimée à
   partir de <code class="literal">ordinateur</code>, il peut préparer et sauvegarder le plan pour
   cette commande et passer la valeur <code class="structfield">nom_hote</code> dans le paramètre.
   La règle devra être réécrite ainsi :

   </p><pre class="programlisting">CREATE RULE ordinateur_del AS ON DELETE TO ordinateur
    DO DELETE FROM logiciel WHERE nom_hote = OLD.nom_hote;
   </pre><p>
  </p><p>
   Maintenant, nous apercevons différents types de suppressions. Dans le cas
   d'un :

   </p><pre class="programlisting">DELETE FROM ordinateur WHERE nom_hote = 'mypc.local.net';
   </pre><p>

   la table <code class="literal">ordinateur</code> est parcourue par l'index (rapide), et la
   commande lancée par le trigger pourrait aussi utiliser un parcours
   d'index (aussi rapide). La commande supplémentaire provenant de la règle
   serait :

   </p><pre class="programlisting">DELETE FROM logiciel WHERE ordinateur.nom_hote = 'mypc.local.net'
                       AND logiciel.nom_hote = ordinateur.nom_hote;
   </pre><p>

   Comme il y a une configuration appropriée des index, le planificateur
   créera un plan :

   </p><pre class="literallayout">Nestloop
    -&gt;  Index Scan using comp_hostidx on ordinateur
    -&gt;  Index Scan using soft_hostidx on logiciel
   </pre><p>

   Donc, il n'y aurait pas trop de différence de performance entre le
   trigger et l'implémentation de la règle.
  </p><p>
   Avec la prochaine suppression, nous voulons nous débarrasser des 2000
   ordinateurs où <code class="structfield">nom_hote</code> commence avec <code class="literal">old</code>. Il
   existe deux commandes possibles pour ce faire. Voici l'une d'elle :

   </p><pre class="programlisting">DELETE FROM ordinateur WHERE nom_hote &gt;= 'old'
                       AND nom_hote &lt;  'ole'
   </pre><p>

   La commande ajoutée par la règle sera :

   </p><pre class="programlisting">DELETE FROM logiciel WHERE ordinateur.nom_hote &gt;= 'old'
                       AND ordinateur.nom_hote &lt; 'ole'
                       AND logiciel.nom_hote = ordinateur.nom_hote;
   </pre><p>

   avec le plan :

   </p><pre class="literallayout">Hash Join
    -&gt;  Seq Scan on logiciel
    -&gt;  Hash
    -&gt;  Index Scan using comp_hostidx on ordinateur
   </pre><p>

   L'autre commande possible est :

   </p><pre class="programlisting">DELETE FROM ordinateur WHERE nom_hote ~ '^old';
   </pre><p>

   ce qui finira dans le plan d'exécution suivant pour la commande ajoutée
   par la règle :

   </p><pre class="literallayout">Nestloop
    -&gt;  Index Scan using comp_hostidx on ordinateur
    -&gt;  Index Scan using soft_hostidx on logiciel
   </pre><p>

   Ceci monte que le planificateur ne réalise pas que la qualification pour
   <code class="structfield">nom_hote</code> dans <code class="literal">ordinateur</code> pourrait aussi être
   utilisée pour un parcours d'index sur <code class="literal">logiciel</code> quand il existe
   plusieurs expressions de qualifications combinées avec <code class="literal">and</code>, ce
   qui correspond à ce qu'il fait dans la version expression rationnelle de la
   commande. Le trigger sera appelé une fois pour chacun des 2000 anciens
   ordinateurs qui doivent être supprimées, et ceci résultera en un parcours
   d'index sur <code class="literal">ordinateur</code> et 2000 parcours d'index sur
   <code class="literal">logiciel</code>. L'implémentation de la règle le fera en deux commandes
   qui utilisent les index. Et cela dépend de la taille globale de la table
   <code class="literal">logiciel</code>, si la règle sera toujours aussi rapide dans la
   situation du parcours séquentiel. 2000 exécutions de commandes à partir du
   trigger sur le gestionnaire SPI prend un peu de temps, même si tous les
   blocs d'index seront rapidement dans le cache.
  </p><p>
   La dernière commande que nous regardons est :

   </p><pre class="programlisting">DELETE FROM ordinateur WHERE constructeur = 'bim';
   </pre><p>

   De nouveau, ceci pourrait résulter en de nombreuses lignes à supprimer dans
   <code class="literal">ordinateur</code>. Donc, le trigger lancera de nouveau de nombreuses
   commandes via l'exécuteur. La commande générée par la règle sera :

   </p><pre class="programlisting">DELETE FROM logiciel WHERE ordinateur.constructeur = 'bim'
                       AND logiciel.nom_hote = ordinateur.nom_hote;
   </pre><p>

   Le plan pour cette commande sera encore la boucle imbriquée sur les deux
   parcours d'index, en utilisant seulement un index différent sur
   <code class="literal">ordinateur</code> :

   </p><pre class="programlisting">Nestloop
  -&gt;  Index Scan using comp_manufidx on ordinateur
  -&gt;  Index Scan using soft_hostidx on logiciel
   </pre><p>

   Dans chacun de ces cas, les commandes supplémentaires provenant du
   système de règles seront plus ou moins indépendantes du nombre de lignes
   affectées en une commande.
  </p><p>
   Voici le résumé, les règles seront seulement significativement plus lentes
   que les triggers si leur actions résultent en des jointures larges et
   mal qualifiées, une situation où le planificateur échoue.
  </p></div></div></body></html>