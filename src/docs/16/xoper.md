<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>38.14. Opérateurs définis par l'utilisateur</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="xtypes.html" title="38.13. Types utilisateur" /><link rel="next" href="xoper-optimization.html" title="38.15. Informations sur l'optimisation d'un opérateur" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="extend.html">Étendre <acronym class="acronym">SQL</acronym></a></span> » <span class="breadcrumb-node">Opérateurs définis par l'utilisateur</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="xtypes.html" title="38.13. Types utilisateur">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="extend.html" title="Chapitre 38. Étendre SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="xoper-optimization.html" title="38.15. Informations sur l'optimisation d'un opérateur">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">38.13. Types utilisateur </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 38.15. Informations sur l'optimisation d'un opérateur</td></tr></table></div><div class="sect1" id="XOPER"><div class="titlepage"><div><div><h2 class="title" style="clear: both">38.14. Opérateurs définis par l'utilisateur <a href="#XOPER" class="id_link">#</a></h2></div></div></div><p> chaque opérateur est un <span class="quote">« <span class="quote">sucre syntaxique</span> »</span> pour l'appel
  d'une fonction sous-jacente qui effectue le véritable travail ; aussi
  devez-vous en premier lieu créer cette fonction avant de pouvoir créer
  l'opérateur. Toutefois, un opérateur n'est pas <span class="emphasis"><em>simplement</em></span>
  un <span class="quote">« <span class="quote">sucre syntaxique</span> »</span> car il apporte des informations
  supplémentaires qui aident le planificateur de requête à optimiser les
  requêtes utilisées par l'opérateur. La prochaine section est consacrée à
  l'explication de ces informations additionnelles. </p><p>
  <span class="productname">postgresql</span> accepte les opérateurs préfixes
  et infixes. Les opérateurs peuvent être surchargés ;
  c'est-à-dire que le même nom d'opérateur peut être utilisé pour différents
  opérateurs à condition qu'ils aient des nombres et des types différents
  d'opérandes. Quand une requête est exécutée, le système détermine l'opérateur
  à appeler en fonction du nombre et des types d'opérandes fournis.
 </p><p>
  Voici un exemple de création d'opérateur pour l'addition de deux nombres
  complexes. Nous supposons avoir déjà créé la définition du type
  <code class="type">complex</code> (voir la <a class="xref" href="xtypes.html" title="38.13. Types utilisateur">Section 38.13</a>). premièrement, nous
  avons besoin d'une fonction qui fasse le travail, ensuite nous pouvons
  définir l'opérateur :

  </p><pre class="programlisting">CREATE FUNCTION complex_add(complex, complex)
    RETURNS complex
    AS '<em class="replaceable"><code>filename</code></em>', 'complex_add'
    LANGUAGE C;

 CREATE OPERATOR + (
     leftarg = complex,
     rightarg = complex,
     function = complex_add,
     commutator = +
 );
  </pre><p> </p><p>
  Maintenant nous pouvons exécuter la requête comme ceci :

  </p><pre class="screen">SELECT (a + b) AS c FROM test_complex;

        c
-----------------
 (5.2,6.05)
 (133.42,144.95)
  </pre><p>
 </p><p>
  Nous avons montré comment créer un opérateur binaire. Pour créer des
  opérateurs préfixes, il suffit d'omettre <code class="literal">leftarg</code>.
  La clause <code class="literal">function</code> et les clauses argument sont les
  seuls éléments requis dans la commande <code class="command">create operator</code>. la
  clause <code class="literal">commutator</code> montrée dans l'exemple est une indication
  optionnelle pour l'optimiseur de requête. Des détails supplémentaires sur la
  clause <code class="literal">commutator</code> et d'autres compléments d'optimisation sont
  donnés dans la prochaine section.
 </p></div></div></body></html>