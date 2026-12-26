<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>3.6. Héritage</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="tutorial-window.html" title="3.5. Fonctions de fenêtrage" /><link rel="next" href="tutorial-conclusion.html" title="3.7. Conclusion" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="tutorial.html">Tutoriel</a></span> » <span class="breadcrumb-link"><a href="tutorial-advanced.html">Fonctionnalités avancées</a></span> » <span class="breadcrumb-node">Héritage</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="tutorial-window.html" title="3.5. Fonctions de fenêtrage">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="tutorial-advanced.html" title="Chapitre 3. Fonctionnalités avancées">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="tutorial-conclusion.html" title="3.7. Conclusion">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">3.5. Fonctions de fenêtrage </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 3.7. Conclusion</td></tr></table></div><div class="sect1" id="TUTORIAL-INHERITANCE"><div class="titlepage"><div><div><h2 class="title" style="clear: both">3.6. Héritage <a href="#TUTORIAL-INHERITANCE" class="id_link">#</a></h2></div></div></div><a id="id-1.4.5.7.2" class="indexterm"></a><p>
   L'héritage est un concept issu des bases de données orientées objet. Il
   ouvre de nouvelles possibilités intéressantes en conception de bases de
   données.
  </p><p>
   Soit deux tables : une table <code class="classname">villes</code> et une
   table <code class="classname">capitales</code>. Les capitales étant également des
   villes, il est intéressant d'avoir la possibilité d'afficher implicitement
   les capitales lorsque les villes sont listées. Un utilisateur
   particulièrement brillant peut écrire ceci 

   </p><pre class="programlisting">CREATE TABLE capitales (
  nom        text,
  population real,
  elevation  int,    -- (en pieds)
  etat       char(2)
);

CREATE TABLE non_capitales (
  nom        text,
  population real,
  elevation   int     -- (en pieds)
);

CREATE VIEW villes AS
  SELECT nom, population, elevation FROM capitales
    UNION
  SELECT nom, population, elevation FROM non_capitales;</pre><p>

    Cela fonctionne bien pour les requêtes, mais la mise à jour d'une même
    donnée sur plusieurs lignes devient vite un horrible casse-tête.
   </p><p>
    Une meilleure solution peut être :

</p><pre class="programlisting">CREATE TABLE villes (
  nom        text,
  population real,
  elevation  int     -- (en pieds)
);

CREATE TABLE capitales (
  etat      char(2) UNIQUE NOT NULL
) INHERITS (villes);</pre><p>
   </p><p>
    Dans ce cas, une ligne de <code class="classname">capitales</code>
    <em class="firstterm">hérite</em> de toutes les colonnes
    (<code class="structfield">nom</code>, <code class="structfield">population</code> et
    <code class="structfield">elevation</code>) de son <em class="firstterm">parent</em>,
    <code class="classname">villes</code>. Le type de la colonne
    <code class="structfield">nom</code> est <code class="type">text</code>, un type natif de
    <span class="productname">PostgreSQL</span> pour les chaînes de caractères à
    longueur variable. La table <code class="classname">capitales</code> a une colonne
    supplémentaire, <code class="structfield">etat</code>, qui affiche l'abréviation
    de l'état. Sous <span class="productname">PostgreSQL</span>, une table peut
    hériter de zéro à plusieurs autres tables.
   </p><p>
    La requête qui suit fournit un exemple d'extraction des noms de toutes les
    villes, en incluant les capitales des états, situées à une elevation de plus
    de 500 pieds :

</p><pre class="programlisting">SELECT nom, elevation
  FROM villes
  WHERE elevation &gt; 500;</pre><p>

    ce qui renvoie :

</p><pre class="screen">   nom     | elevation
-----------+-----------
 Las Vegas |      2174
 Mariposa  |      1953
 Madison   |       845
(3 rows)</pre><p>
   </p><p>
    À l'inverse, la requête qui suit récupère toutes les villes qui ne sont pas
    des capitales et qui sont situées à une élévation d'au moins 500 pieds :

</p><pre class="programlisting">SELECT nom, elevation
    FROM ONLY villes
    WHERE elevation &gt; 500;</pre><p>

</p><pre class="screen">   nom     | elevation
-----------+-----------
 Las Vegas |      2174
 Mariposa  |      1953
(2 rows)</pre><p>
   </p><p>
    Ici, <code class="literal">ONLY</code> avant <code class="literal">villes</code> indique que la
    requête ne doit être exécutée que sur la table
    <code class="classname">villes</code>, et non pas sur les tables en dessous de
    <code class="classname">villes</code> dans la hiérarchie des héritages. La plupart
    des commandes déjà évoquées  --  <code class="command">SELECT</code>,
    <code class="command">UPDATE</code> et <code class="command">DELETE</code>  --  supportent
    cette notation (<code class="literal">ONLY</code>).
   </p><div class="note"><h3 class="title">Note</h3><p>
     Bien que l'héritage soit fréquemment utile, il n'a pas été intégré avec
     les contraintes d'unicité et les clés étrangères, ce qui limite son
     utilité. Voir la <a class="xref" href="ddl-inherit.html" title="5.10. L'héritage">Section 5.10</a> pour plus de détails.
    </p></div></div></div></body></html>