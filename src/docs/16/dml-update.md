<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>6.2. Actualiser les données</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="dml-insert.html" title="6.1. Insérer des données" /><link rel="next" href="dml-delete.html" title="6.3. Supprimer des données" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="dml.html">Manipulation de données</a></span> » <span class="breadcrumb-node">Actualiser les données</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="dml-insert.html" title="6.1. Insérer des données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dml.html" title="Chapitre 6. Manipulation de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="dml-delete.html" title="6.3. Supprimer des données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">6.1. Insérer des données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 6.3. Supprimer des données</td></tr></table></div><div class="sect1" id="DML-UPDATE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">6.2. Actualiser les données <a href="#DML-UPDATE" class="id_link">#</a></h2></div></div></div><a id="id-1.5.5.4.2" class="indexterm"></a><a id="id-1.5.5.4.3" class="indexterm"></a><a id="id-1.5.5.4.4" class="indexterm"></a><a id="id-1.5.5.4.5" class="indexterm"></a><p>
   La modification de données présentes en base est
   appelée mise à jour ou actualisation
   (<span class="foreignphrase"><em class="foreignphrase">update</em></span> en anglais).
   Il est possible de mettre à jour une ligne spécifique, toutes
   les lignes ou un sous-ensemble de lignes de la table. Chaque colonne peut
   être actualisée séparément ;
   les autres colonnes ne sont alors pas modifiées.
  </p><p>
   Pour mettre à jour les lignes existantes, utilisez la commande <a class="xref" href="sql-update.html" title="UPDATE"><span class="refentrytitle">UPDATE</span></a>. Trois informations sont
   nécessaires :
   </p><div class="orderedlist"><ol class="orderedlist compact" type="1"><li class="listitem"><p>le nom de la table et de la colonne à mettre à jour ;</p></li><li class="listitem"><p>la nouvelle valeur de la colonne ;</p></li><li class="listitem"><p>les lignes à mettre à jour.</p></li></ol></div><p>
  </p><p>
   Comme cela a été vu dans le <a class="xref" href="ddl.html" title="Chapitre 5. Définition des données">Chapitre 5</a>, le SQL ne donne pas,
   par défaut, d'identifiant unique pour les lignes. Il n'est, de ce fait,
   pas toujours possible d'indiquer directement la ligne à mettre à jour.
   On précise plutôt les conditions qu'une ligne doit remplir pour
   être mise à jour. Si la table possède une clé primaire
   (qu'elle soit déclarée ou non), une ligne unique peut être choisie en
   précisant une condition sur la clé primaire. Les outils graphiques
   d'accès aux bases de données utilisent ce principe pour permettre
   les modifications de lignes individuelles.
  </p><p>
   La commande suivante, par exemple, modifie tous les produits dont le prix
   est 5 en le passant à 10.
   </p><pre class="programlisting">UPDATE produits SET prix = 10 WHERE prix = 5;</pre><p>
    Cela peut mettre à jour zéro, une, ou plusieurs lignes.
    L'exécution d'une commande <code class="literal">UPDATE</code> qui ne met à jour
    aucune ligne ne représente pas une erreur.
  </p><p>
   Dans le détail de la commande, on trouve tout d'abord, le mot-clé
   <code class="literal">UPDATE</code> suivi du nom de la table.
   Le nom de la table peut toujours être préfixé par un nom de
   schéma ; dans le cas contraire, elle est recherchée dans le chemin.
   On trouve ensuite le mot-clé <code class="literal">SET</code> suivi du nom de la
   colonne, un signe égal et la nouvelle valeur de la colonne, qui peut être
   une constante ou une expression scalaire.
  </p><p>
   Par exemple, pour augmenter de 10% le prix de tous les
   produits, on peut exécuter :
</p><pre class="programlisting">UPDATE produits SET prix = prix * 1.10;</pre><p>
  </p><p>
   L'expression donnant la nouvelle valeur peut
   faire référence aux valeurs courantes de la ligne.
  </p><p>
   Il n'a pas été indiqué ici de clause <code class="literal">WHERE</code>.
   Si elle est omise, toutes les lignes de la table sont
   modifiées. Si elle est présente, seules les lignes qui remplissent la
   condition <code class="literal">WHERE</code> sont mises à jour.
   Le signe égal dans la clause <code class="literal">SET</code>
   réalise une affectation, alors que celui de la clause
   <code class="literal">WHERE</code> permet une comparaison. Pour autant, cela ne crée pas
   d'ambiguïté. La condition <code class="literal">WHERE</code> n'est pas
   nécessairement un test d'égalité ; de nombreux autres opérateurs existent
   (voir le <a class="xref" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Chapitre 9</a>). Mais le résultat de l'expression est
   booléen.
  </p><p>
   Il est possible d'actualiser plusieurs colonnes en
   une seule commande <code class="command">UPDATE</code> par l'indication de plusieurs
   colonnes dans la clause <code class="literal">SET</code>.
  </p><p>
   Par exemple :
</p><pre class="programlisting">UPDATE ma_table SET a = 5, b = 3, c = 1 WHERE a &gt; 0;</pre><p>
  </p></div></div></body></html>