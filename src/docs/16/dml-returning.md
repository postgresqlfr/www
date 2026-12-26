<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>6.4. Renvoyer des données provenant de lignes modifiées</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="dml-delete.html" title="6.3. Supprimer des données" /><link rel="next" href="queries.html" title="Chapitre 7. Requêtes" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="dml.html">Manipulation de données</a></span> » <span class="breadcrumb-node">Renvoyer des données provenant de lignes modifiées</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="dml-delete.html" title="6.3. Supprimer des données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dml.html" title="Chapitre 6. Manipulation de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="queries.html" title="Chapitre 7. Requêtes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">6.3. Supprimer des données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 7. Requêtes</td></tr></table></div><div class="sect1" id="DML-RETURNING"><div class="titlepage"><div><div><h2 class="title" style="clear: both">6.4. Renvoyer des données provenant de lignes modifiées <a href="#DML-RETURNING" class="id_link">#</a></h2></div></div></div><a id="id-1.5.5.6.2" class="indexterm"></a><a id="id-1.5.5.6.3" class="indexterm"></a><a id="id-1.5.5.6.4" class="indexterm"></a><a id="id-1.5.5.6.5" class="indexterm"></a><p>
   Parfois, il est intéressant d'obtenir des données de lignes modifiées
   pendant qu'elles sont manipulées. Les commandes <code class="command">INSERT</code>,
   <code class="command">UPDATE</code> et <code class="command">DELETE</code> ont toutes une
   clause <code class="literal">RETURNING</code> optionnelle qui le permet.
   L'utilisation de la clause <code class="literal">RETURNING</code> évite l'exécution
   d'une requête supplémentaire pour coller les données, et est
   particulièrement intéressante quand il serait difficile d'identifier
   autrement les lignes modifiées.
  </p><p>
   Le contenu autorisé d'une clause <code class="literal">RETURNING</code> est identique
   à celui de la liste de sortie d'une commande <code class="command">SELECT</code>
   (voir <a class="xref" href="queries-select-lists.html" title="7.3. Listes de sélection">Section 7.3</a>). Elle peut contenir les noms
   des colonnes de la table cible ou des expressions utilisant ces colonnes.
   Un raccourci habituel est <code class="literal">RETURNING *</code>, qui sélectionne
   toutes les colonnes de la table cible, dans l'ordre de définition.
  </p><p>
   Avec un <code class="command">INSERT</code>, les données disponibles à
   <code class="literal">RETURNING</code> sont la ligne qui a été insérée. Ceci n'est pas
   utile pour les insertions simples, car cela ne fera que répéter les données
   fournies par le client, mais cela peut devenir très utile si la commande se
   base sur les valeurs calculées par défaut. Par exemple, lors de
   l'utilisation d'une colonne <a class="link" href="datatype-numeric.html#DATATYPE-SERIAL" title="8.1.4. Types seriés"><code class="type">serial</code></a> fournissant des
   identifiants uniques, <code class="literal">RETURNING</code> peut renvoyer
   l'identifiant affecté à une nouvelle ligne :
</p><pre class="programlisting">
CREATE TABLE utilisateurs (prenom text, nom text, id serial primary key);

INSERT INTO utilisateurs (prenom, nom) VALUES ('Joe', 'Cool') RETURNING id;
   </pre><p>
   La clause <code class="literal">RETURNING</code> est aussi très utile avec un
   <code class="literal">INSERT ... SELECT</code>
  </p><p>
   Dans un <code class="command">UPDATE</code>, les données disponibles pour la clause
   <code class="literal">RETURNING</code> correspondent au nouveau contenu de la ligne
   modifiée. Par exemple :
   </p><pre class="programlisting">
UPDATE produits SET prix = prix * 1.10
  WHERE prix &lt;= 99.99
  RETURNING nom, prix AS nouveau_prix;
   </pre><p>
  </p><p>
   Dans un <code class="command">DELETE</code>, les données disponibles pour la clause
   <code class="literal">RETURNING</code> correspondent au contenu de la ligne
   supprimée. Par exemple :
   </p><pre class="programlisting">
DELETE FROM produits
  WHERE date_perime = 'today'
  RETURNING *;
   </pre><p>
  </p><p>
   Si des triggers (<a class="xref" href="triggers.html" title="Chapitre 39. Triggers (triggers)">Chapitre 39</a>) sont définis sur la table
   cible, les données disponibles pour la clause <code class="literal">RETURNING</code>
   correspondent à la ligne modifiée par les triggers. De ce fait, une
   utilisation courante de la clause <code class="literal">RETURNING</code> est
   d'inspecter les colonnes calculées par les triggers.
  </p></div></div></body></html>