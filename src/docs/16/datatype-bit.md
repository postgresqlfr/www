<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>8.10. Type chaîne de bits</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="datatype-net-types.html" title="8.9. Types adresses réseau" /><link rel="next" href="datatype-textsearch.html" title="8.11. Types de recherche plein texte" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Type chaîne de bits</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="datatype-net-types.html" title="8.9. Types adresses réseau">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datatype.html" title="Chapitre 8. Types de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datatype-textsearch.html" title="8.11. Types de recherche plein texte">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">8.9. Types adresses réseau </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 8.11. Types de recherche plein texte</td></tr></table></div><div class="sect1" id="DATATYPE-BIT"><div class="titlepage"><div><div><h2 class="title" style="clear: both">8.10. Type chaîne de bits <a href="#DATATYPE-BIT" class="id_link">#</a></h2></div></div></div><a id="id-1.5.7.18.2" class="indexterm"></a><p>
       Les chaînes de bits sont des chaînes de 0 et de 1. Elles peuvent être
       utilisées pour stocker ou visualiser des masques de bits.
       Il y a deux types bits en SQL :
       <code class="type">bit(<em class="replaceable"><code>n</code></em>)</code> et
       <code class="type">bit varying(<em class="replaceable"><code>n</code></em>)</code>, avec
       <em class="replaceable"><code>n</code></em> un entier positif.
      </p><p>
       Les données de type <code class="type">bit</code> doivent avoir une longueur de
       <em class="replaceable"><code>n</code></em> bits exactement. Essayer de lui affecter une
       chaîne de bits plus longue ou plus courte déclenche une erreur.
       Les données de type <code class="type">bit varying</code> ont une longueur variable,
       d'au maximum <em class="replaceable"><code>n</code></em> bits ;
       les chaînes plus longues sont rejetées.
       Écrire <code class="type">bit</code> sans longueur est équivalent à
       <code class="literal">bit(1)</code>, alors que <code class="type">bit varying</code> sans
       longueur indique une taille illimitée.
      </p><div class="note"><h3 class="title">Note</h3><p>
        Lors du transtypage explicite (cast) d'une chaîne de bits en
        champ de type <code class="type">bit(<em class="replaceable"><code>n</code></em>)</code>, la chaîne
        obtenue est complétée avec des zéros ou bien tronquée pour obtenir une
        taille de <em class="replaceable"><code>n</code></em> bits exactement, sans que cela
        ne produise une erreur. De la même façon, si une chaîne de bits est
        explicitement transtypée en un champ de type
        <code class="type">bit varying(<em class="replaceable"><code>n</code></em>)</code>, elle est tronquée
        si sa longueur dépasse <em class="replaceable"><code>n</code></em> bits.
       </p></div><p>
       Voir la <a class="xref" href="sql-syntax-lexical.html#SQL-SYNTAX-BIT-STRINGS" title="4.1.2.5. Constantes de chaînes de bits">Section 4.1.2.5</a> pour plus d'information sur
       la syntaxe des constantes en chaîne de bits.
       Les opérateurs logiques et les fonctions de manipulation de chaînes
       sont décrits dans la <a class="xref" href="functions-bitstring.html" title="9.6. Fonctions et opérateurs pour les chaînes de bit">Section 9.6</a>.
      </p><div class="example" id="id-1.5.7.18.7"><p class="title"><strong>Exemple 8.3. Utiliser les types de chaînes de bits</strong></p><div class="example-contents"><pre class="programlisting">CREATE TABLE test (a BIT(3), b BIT VARYING(5));
INSERT INTO test VALUES (B'101', B'00');
INSERT INTO test VALUES (B'10', B'101');
<code class="computeroutput">
ERROR:  bit string length 2 does not match type bit(3)
</code>
INSERT INTO test VALUES (B'10'::bit(3), B'101');
SELECT * FROM test;
<code class="computeroutput">
  a  |  b
-----+-----
 101 | 00
 100 | 101
</code></pre></div></div><br class="example-break" /><p>
    Une valeur pour une chaîne de bits nécessite un octet pour chaque groupe de
    huit bits, plus cinq ou huit octets d'en-tête suivant la longueur de la
    chaîne (les valeurs longues peuvent être compressées ou déplacées, comme
    expliqué dans <a class="xref" href="datatype-character.html" title="8.3. Types caractère">Section 8.3</a> pour les chaînes de
    caractères).
   </p></div></div></body></html>