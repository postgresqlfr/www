<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>6.3. Supprimer des données</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="dml-update.html" title="6.2. Actualiser les données" /><link rel="next" href="dml-returning.html" title="6.4. Renvoyer des données provenant de lignes modifiées" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="dml.html">Manipulation de données</a></span> » <span class="breadcrumb-node">Supprimer des données</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="dml-update.html" title="6.2. Actualiser les données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dml.html" title="Chapitre 6. Manipulation de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="dml-returning.html" title="6.4. Renvoyer des données provenant de lignes modifiées">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">6.2. Actualiser les données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 6.4. Renvoyer des données provenant de lignes modifiées</td></tr></table></div><div class="sect1" id="DML-DELETE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">6.3. Supprimer des données <a href="#DML-DELETE" class="id_link">#</a></h2></div></div></div><a id="id-1.5.5.5.2" class="indexterm"></a><a id="id-1.5.5.5.3" class="indexterm"></a><p>
   Les parties précédentes présentent l'ajout et la modification de données.
   Il reste à voir leur suppression quand elles ne sont plus nécessaires.
   Comme pour l'insertion, la suppression ne peut se faire que par ligne
   entière. Le SQL ne propose pas de moyen
   d'accéder à une ligne particulière. C'est pourquoi la suppression de
   lignes se fait en indiquant les conditions à remplir par les lignes à
   supprimer. S'il y a une clé primaire dans la table, alors il est
   possible d'indiquer précisément la ligne à supprimer.
   Mais on peut aussi supprimer un groupe de lignes qui remplissent une
   condition, ou même toutes les lignes d'une table en une fois.
  </p><p>
   Pour supprimer des lignes, on utilise la commande <a class="xref" href="sql-delete.html" title="DELETE"><span class="refentrytitle">DELETE</span></a> ; la syntaxe est très similaire à la
   commande <a class="xref" href="sql-update.html" title="UPDATE"><span class="refentrytitle">UPDATE</span></a>.
  </p><p>
   Par exemple, pour supprimer toutes les lignes de
   la table produits qui ont un prix de 10, on exécute :
</p><pre class="programlisting">DELETE FROM produits WHERE prix = 10;</pre><p>
  </p><p>
   En indiquant simplement :
</p><pre class="programlisting">DELETE FROM produits;</pre><p>
   on supprime toutes les lignes de la table. Attention aux mauvaises
   manipulations !
  </p></div></div></body></html>