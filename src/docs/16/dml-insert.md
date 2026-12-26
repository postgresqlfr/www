<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>6.1. Insérer des données</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="dml.html" title="Chapitre 6. Manipulation de données" /><link rel="next" href="dml-update.html" title="6.2. Actualiser les données" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="dml.html">Manipulation de données</a></span> » <span class="breadcrumb-node">Insérer des données</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="dml.html" title="Chapitre 6. Manipulation de données">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="dml.html" title="Chapitre 6. Manipulation de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="dml-update.html" title="6.2. Actualiser les données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">Chapitre 6. Manipulation de données </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 6.2. Actualiser les données</td></tr></table></div><div class="sect1" id="DML-INSERT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">6.1. Insérer des données <a href="#DML-INSERT" class="id_link">#</a></h2></div></div></div><a id="id-1.5.5.3.2" class="indexterm"></a><a id="id-1.5.5.3.3" class="indexterm"></a><p>
   Quand une table est créée, elle ne contient aucune donnée. La première
   chose à faire, c'est d'y insérer des données. Sans quoi la base de données
   n'est pas d'une grande utilité. Les données sont insérées ligne par
   ligne. Vous pouvez aussi insérer plus d'une ligne en une seule commande,
   mais il n'est pas possible d'insérer une ligne partielle. Même lorsque
   seules les valeurs d'une partie des colonnes sont connues, une ligne
   complète doit être créée.
  </p><p>
   Pour créer une nouvelle ligne, la commande <a class="xref" href="sql-insert.html" title="INSERT"><span class="refentrytitle">INSERT</span></a> est utilisée.
   La commande a besoin du nom de la table et des valeurs des
   colonnes.
  </p><p>
   Soit la table des produits du <a class="xref" href="ddl.html" title="Chapitre 5. Définition des données">Chapitre 5</a> :
   </p><pre class="programlisting">CREATE TABLE produits (
    no_produit integer,
    nom text,
    prix numeric
);</pre><p>
  </p><p>
   Une commande d'insertion d'une ligne peut être :
</p><pre class="programlisting">INSERT INTO produits VALUES (1, 'Fromage', 9.99);</pre><p>
  </p><p>
   Les données sont listées dans l'ordre des colonnes
   de la table, séparées par des virgules. Souvent, les
   données sont des libellés (constantes), mais les expressions
   scalaires sont aussi acceptées.
  </p><p>
   La syntaxe précédente oblige à connaître l'ordre des colonnes.
   Pour éviter cela, les colonnes peuvent être explicitement listées.
   Les deux commandes suivantes ont, ainsi, le même effet que la
   précédente :
</p><pre class="programlisting">INSERT INTO produits (no_produit, nom, prix) VALUES (1, 'Fromage', 9.99);
INSERT INTO produits (nom, prix, no_produit) VALUES ('Fromage', 9.99, 1);</pre><p>
   Beaucoup d'utilisateurs recommandent de toujours lister les noms de colonnes.
  </p><p>
   Si les valeurs de certaines colonnes ne sont pas connues,
   elles peuvent être omises. Dans ce cas, elles sont remplies avec leur
   valeur par défaut. Par exemple :
</p><pre class="programlisting">INSERT INTO produits (no_produit, nom) VALUES (1, 'Fromage');
INSERT INTO produits VALUES (1, 'Fromage');</pre><p>
   La seconde instruction est une extension
   <span class="productname">PostgreSQL</span>. Elle remplit les colonnes de
   gauche à droite avec toutes les valeurs données, et les autres prennent
   leur valeur par défaut.
  </p><p>
   Il est possible, pour plus de clarté, d'appeler explicitement les valeurs
   par défaut pour des colonnes particulières ou pour la ligne complète.
</p><pre class="programlisting">INSERT INTO produits (no_produit, nom, prix) VALUES (1, 'Fromage', DEFAULT);
INSERT INTO produits DEFAULT VALUES;</pre><p>
  </p><p>
   Plusieurs lignes peuvent être insérées en une seule commande :
</p><pre class="programlisting">
INSERT INTO produits (no_produit, nom, prix) VALUES
    (1, 'Fromage', 9.99),
    (2, 'Pain', 1.99),
    (3, 'Lait', 2.99);
   </pre><p>
  </p><p>
   Il est aussi possible d'insérer le résultat d'une requête (qui pourrait
   renvoyer aucune ligne, une ligne ou plusieurs lignes) :
   </p><pre class="programlisting">
INSERT INTO produits (no_produit, nom, prix)
  SELECT no_produit, nom, prix FROM nouveaux_produits
    WHERE date_sortie = 'today';
   </pre><p>
   Ceci montre la grande puissance du mécanisme des requêtes SQL (<a class="xref" href="queries.html" title="Chapitre 7. Requêtes">Chapitre 7</a>) sur le traitement des lignes à insérer.
  </p><div class="tip"><h3 class="title">Astuce</h3><p>
    Lors de l'insertion d'une grande quantité de données en même temps,
    il est préférable d'utiliser la commande <a class="xref" href="sql-copy.html" title="COPY"><span class="refentrytitle">COPY</span></a>. Elle
    n'est pas aussi flexible que la commande <a class="xref" href="sql-insert.html" title="INSERT"><span class="refentrytitle">INSERT</span></a>, mais
    elle est plus
    efficace. Se référer à <a class="xref" href="populate.html" title="14.4. Remplir une base de données">Section 14.4</a> pour plus d'informations
    sur l'amélioration des performances lors de gros chargements de données.
   </p></div></div></div></body></html>