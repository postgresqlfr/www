<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>10.4. Stockage de valeurs</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="typeconv-func.html" title="10.3. Fonctions" /><link rel="next" href="typeconv-union-case.html" title="10.5. Constructions UNION, CASE et constructions relatives" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="typeconv.html">Conversion de types</a></span> » <span class="breadcrumb-node">Stockage de valeurs</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="typeconv-func.html" title="10.3. Fonctions">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="typeconv.html" title="Chapitre 10. Conversion de types">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="typeconv-union-case.html" title="10.5. Constructions UNION, CASE et&#10;constructions relatives">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">10.3. Fonctions </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 10.5. Constructions <code class="literal">UNION</code>, <code class="literal">CASE</code> et
constructions relatives</td></tr></table></div><div class="sect1" id="TYPECONV-QUERY"><div class="titlepage"><div><div><h2 class="title" style="clear: both">10.4. Stockage de valeurs <a href="#TYPECONV-QUERY" class="id_link">#</a></h2></div></div></div><p>
Les valeurs qui doivent être insérées dans une table sont converties
vers le type de données de la colonne de destination selon les
règles suivantes.
</p><div class="procedure" id="id-1.5.9.9.3"><p class="title"><strong>Conversion de types pour le stockage de valeurs</strong></p><ol class="procedure" type="1"><li class="step"><p>
  Vérifier qu'il y a une correspondance exacte avec la cible.
 </p></li><li class="step"><p>
  Dans le cas contraire, essayer de convertir l'expression vers le type
  cible.  Cela réussira s'il y a une conversion d'affectation (cast)
  enregistrée entre ces deux types dans le catalogue
  <code class="structname">pg_cast</code> (voir <a class="xref" href="sql-createcast.html" title="CREATE CAST"><span class="refentrytitle">CREATE CAST</span></a>).
  Si une expression est de type inconnu, le contenu de la chaîne littérale
  sera fourni à l'entrée de la routine de conversion pour le type cible.
 </p></li><li class="step"><p>
  Vérifier s'il y a une conversion de taille pour le type cible. Une conversion
  de taille est une conversion d'un type vers lui-même. Si elle est trouvée dans
  le catalogue <code class="structname">pg_cast</code>, l'appliquer à l'expression avant de la
  stocker dans la colonne de destination. La fonction d'implémentation pour une
  telle conversion prend toujours un paramètre supplémentaire de type
  <code class="type">integer</code>, qui reçoit la valeur <code class="structfield">atttypmod</code>
  de la colonne de destination (en fait, sa valeur déclarée ;
  l'interprétation de <code class="structfield">atttypmod</code> varie pour les
  différents types de données).
  La fonction de conversion est responsable de l'application de toute
  sémantique dépendante de la longueur comme la vérification de la taille ou une
  troncature.
 </p></li></ol></div><div class="example" id="id-1.5.9.9.4"><p class="title"><strong>Exemple 10.9. Conversion de types pour le stockage de <code class="type">character</code></strong></p><div class="example-contents"><p>
 Pour une colonne cible déclarée comme <code class="type">character(20)</code>, la
 déclaration suivante montre que la valeur stockée a la taille correcte :

 </p><pre class="screen">CREATE TABLE vv (v character(20));
INSERT INTO vv SELECT 'abc' || 'def';
SELECT v, octet_length(v) FROM vv;

          v           | octet_length
----------------------+--------------
 abcdef               |           20
(1 row)</pre><p>
</p><p>
Voici ce qui s'est réellement passé ici : les deux types inconnus
sont résolus en <code class="type">text</code> par défaut, permettant à l'opérateur
<code class="literal">||</code> de les résoudre comme une concaténation de
<code class="type">text</code>.  Ensuite, le résultat <code class="type">text</code> de
l'opérateur est converti en <code class="type">bpchar</code> (
<span class="quote">« <span class="quote">blank-padded char</span> »</span>, le nom interne du type de données
<code class="type">character</code> (caractère)) pour correspondre au type de la
colonne cible (comme la conversion de <code class="type">text</code> à
<code class="type">bpchar</code> est compatible binairement, cette conversion
n'insère aucun appel réel à une fonction). Enfin, la fonction de
taille <code class="literal">bpchar(bpchar, integer, boolean)</code> est trouvée dans le
catalogue système et appliquée au résultat de l'opérateur et à la
longueur de la colonne stockée. Cette fonction de type spécifique
effectue le contrôle de la longueur requise et ajoute des espaces pour
combler la chaîne.
</p></div></div><br class="example-break" /></div></div></body></html>