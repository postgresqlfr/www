<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>5.2. Valeurs par défaut</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ddl-basics.html" title="5.1. Notions fondamentales sur les tables" /><link rel="next" href="ddl-generated-columns.html" title="5.3. Colonnes générées" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Valeurs par défaut</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ddl-basics.html" title="5.1. Notions fondamentales sur les tables">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ddl.html" title="Chapitre 5. Définition des données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ddl-generated-columns.html" title="5.3. Colonnes générées">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">5.1. Notions fondamentales sur les tables </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 5.3. Colonnes générées</td></tr></table></div><div class="sect1" id="DDL-DEFAULT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">5.2. Valeurs par défaut <a href="#DDL-DEFAULT" class="id_link">#</a></h2></div></div></div><a id="id-1.5.4.4.2" class="indexterm"></a><p>
   Une valeur par défaut peut être attribuée à une colonne. Quand une nouvelle
   ligne est créée et qu'aucune valeur n'est indiquée pour certaines de ses
   colonnes, celles-ci sont remplies avec leurs valeurs par défaut
   respectives. Une commande de manipulation de données peut aussi demander
   explicitement que la valeur d'une colonne soit positionnée à la valeur par
   défaut, sans qu'il lui soit nécessaire de connaître cette valeur
   (les détails concernant les commandes de manipulation de données sont
   donnés dans le <a class="xref" href="dml.html" title="Chapitre 6. Manipulation de données">Chapitre 6</a>).
  </p><p>
   <a id="id-1.5.4.4.4.1" class="indexterm"></a>
   Si aucune valeur par défaut n'est déclarée explicitement, la valeur par
   défaut est la valeur NULL. Cela a un sens dans la mesure où l'on peut
   considérer que la valeur NULL représente des données inconnues.
  </p><p>
   Dans la définition d'une table, les valeurs par défaut sont listées après
   le type de données de la colonne. Par exemple :

   </p><pre class="programlisting">CREATE TABLE produits (
    no_produit integer,
    nom text,
    prix numeric <span class="emphasis"><strong>DEFAULT 9.99</strong></span>
);</pre><p>
  </p><p>

   La valeur par défaut peut être une expression, alors évaluée à l'insertion
   de cette valeur (<span class="emphasis"><em>pas</em></span> à la création de la table). Un
   exemple commun est la colonne de type <code class="type">timestamp</code> dont la
   valeur par défaut est <code class="literal">now()</code>. Elle se voit ainsi
   attribuer l'heure d'insertion. Un autre exemple est la génération d'un
   <span class="quote">« <span class="quote">numéro de série</span> »</span> pour chaque ligne. Dans
   <span class="productname">PostgreSQL</span>, cela s'obtient habituellement par
   quelque chose comme

   </p><pre class="programlisting">CREATE TABLE produits (
    no_produit integer <span class="emphasis"><strong>DEFAULT nextval('produits_no_produit_seq')</strong></span>,
    ...
);</pre><p>

   où la fonction <code class="literal">nextval()</code> fournit des valeurs successives
   à partir d'un <em class="firstterm">objet séquence</em> (voir la <a class="xref" href="functions-sequence.html" title="9.17. Fonctions de manipulation de séquence">Section 9.17</a>). Cet arrangement est suffisamment commun
   pour qu'il ait son propre raccourci :

   </p><pre class="programlisting">CREATE TABLE produits (
    no_produit <span class="emphasis"><strong>SERIAL</strong></span>,
    ...
);</pre><p>

   Le raccourci <code class="literal">SERIAL</code> est discuté plus tard dans la <a class="xref" href="datatype-numeric.html#DATATYPE-SERIAL" title="8.1.4. Types seriés">Section 8.1.4</a>.
  </p></div></div></body></html>