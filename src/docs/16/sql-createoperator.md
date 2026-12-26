<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE OPERATOR</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-creatematerializedview.html" title="CREATE MATERIALIZED VIEW" /><link rel="next" href="sql-createopclass.html" title="CREATE OPERATOR CLASS" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE OPERATOR</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-creatematerializedview.html" title="CREATE MATERIALIZED VIEW">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createopclass.html" title="CREATE OPERATOR CLASS">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE MATERIALIZED VIEW </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE OPERATOR CLASS</td></tr></table></div><div class="refentry" id="SQL-CREATEOPERATOR"><div class="titlepage"></div><a id="id-1.9.3.72.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE OPERATOR</span></h2><p>CREATE OPERATOR — Définir un nouvel opérateur</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">CREATE OPERATOR <em class="replaceable"><code>nom</code></em> (
    {FUNCTION|PROCEDURE} = <em class="replaceable"><code>nom_fonction</code></em>
    [, LEFTARG = <em class="replaceable"><code>type_gauche</code></em> ]
    [, RIGHTARG = <em class="replaceable"><code>type_droit</code></em> ]
    [, COMMUTATOR = <em class="replaceable"><code>op_com</code></em> ]
    [, NEGATOR = <em class="replaceable"><code>op_neg</code></em> ]
    [, RESTRICT = <em class="replaceable"><code>proc_res</code></em> ]
    [, JOIN = <em class="replaceable"><code>proc_join</code></em> ]
    [, HASHES ] [, MERGES ]
)
  </pre></div><div class="refsect1" id="id-1.9.3.72.5"><h2>Description</h2><p>
   <code class="command">CREATE OPERATOR</code> définit un nouvel opérateur,
   <em class="replaceable"><code>nom</code></em>. L'utilisateur qui définit
   un opérateur en devient propriétaire. Si un nom de schéma est donné,
   l'opérateur est créé dans le schéma spécifié. Sinon, il est créé dans
   le schéma courant.
  </p><p>
   Le nom de l'opérateur est une séquence d'au plus <code class="symbol">NAMEDATALEN</code>-1
   (63 par défaut) caractères parmi la liste suivante :
   </p><div class="literallayout"><p>+ - * / &lt; &gt; = ~ ! @ # % ^ &amp; | ` ?<br />
   </p></div><p>

   Il existe quelques restrictions dans le choix du nom :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
      <code class="literal">--</code> et <code class="literal">/*</code> ne peuvent pas apparaître
      dans le nom d'un opérateur car ils sont pris pour le début
      d'un commentaire.
     </p></li><li class="listitem"><p>
      Un nom d'opérateur multicaractères ne peut pas finir avec
      <code class="literal">+</code> ou <code class="literal">-</code> sauf si le nom contient
      l'un, au moins, de ces caractères :
      </p><div class="literallayout"><p>~ ! @ # % ^ &amp; | ` ?<br />
      </p></div><p>
      Par exemple, <code class="literal">@-</code> est un nom d'opérateur autorisé mais
      <code class="literal">*-</code> n'en est pas un. Cette restriction permet à
      <span class="productname">PostgreSQL</span> d'analyser les commandes compatibles
      SQL sans nécessiter d'espaces entre les lexèmes.
     </p></li><li class="listitem"><p>
      Le symbole <code class="literal">=&gt;</code> est réservé par la grammaire SQL,
      donc il ne peut pas être utilisé comme nom d'opérateur.
     </p></li></ul></div><p>
  </p><p>
   L'opérateur <code class="literal">!=</code> est remplacé par
   <code class="literal">&lt;&gt;</code> à la saisie, ces deux noms sont donc toujours
   équivalents.
  </p><div class="note"><h3 class="title">Note</h3><p>
    Les opérateurs unaires droits, aussi appelés postfix, sont obsolètes et
    seront supprimés dans <span class="productname">PostgreSQL</span> version 14.
   </p></div><p>
   Pour les opérateurs binaires, <code class="literal">LEFTARG</code> et
   <code class="literal">RIGHTARG</code> doivent être définis.
   Pour les opérateurs préfixes, seul <code class="literal">RIGHTARG</code> devrait être
   défini.
   La fonction <em class="replaceable"><code>nom_fonction</code></em> doit avoir
   été précédemment définie par <code class="command">CREATE FUNCTION</code> et
   doit accepter le bon nombre d'arguments (un ou deux) des types indiqués.
  </p><p>
   Dans la syntaxe de <code class="literal">CREATE OPERATOR</code>, les mot-clés
   <code class="literal">FUNCTION</code> et <code class="literal">PROCEDURE</code> sont
   équivalents mais la fonction référencée doit dans tous les cas être une
   fonction et non pas une procédure. L'utilisation du mot clé
   <code class="literal">PROCEDURE</code> est ici historique et dépréciée.
  </p><p>
   Les autres clauses spécifient des clauses optionnelles d'optimisation
   d'opérateur. Leur signification est détaillée dans <a class="xref" href="xoper-optimization.html" title="38.15. Informations sur l'optimisation d'un opérateur">Section 38.15</a>.
  </p><p>
   Pour pouvoir créer un opérateur, vous devez avoir le droit <code class="literal">USAGE</code>
   sur le type des arguments et sur le type en retour. Vous devez aussi avoir le
   droit <code class="literal">EXECUTE</code> sur la fonction sous-jacente. Si un opérateur de
   commutation ou de négation est spécifié, vous devez être le propriétaire de ces
   opérateurs.
  </p></div><div class="refsect1" id="id-1.9.3.72.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de l'opérateur à définir. Voir ci-dessus pour les caractères
      autorisés. Le nom peut être qualifié du nom du schéma, par
      exemple <code class="literal">CREATE OPERATOR monschema.+ (...)</code>. Dans le cas contraire,
      il est créé dans le schéma courant. Deux opérateurs dans le
      même schéma peuvent avoir le même nom s'ils opérent sur des types de
      données différents. On parle alors de <em class="firstterm">surchargement</em>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_fonction</code></em></span></dt><dd><p>
      La fonction utilisée pour implanter cet opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_gauche</code></em></span></dt><dd><p>
      Le type de données de l'opérande gauche de l'opérateur, s'il existe.
      Cette option est omise pour un opérateur préfixe.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_droit</code></em></span></dt><dd><p>
      Le type de données de l'opérande droit de l'opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>op_com</code></em></span></dt><dd><p>
      Le commutateur de cet opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>op_neg</code></em></span></dt><dd><p>
      La négation de cet opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>proc_res</code></em></span></dt><dd><p>
      La fonction d'estimation de la sélectivité de restriction pour cet
      opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>proc_join</code></em></span></dt><dd><p>
      La fonction d'estimation de la sélectivité de jointure pour cet
      opérateur.
     </p></dd><dt><span class="term"><code class="literal">HASHES</code></span></dt><dd><p>
      L'opérateur peut supporter une jointure de hachage.
     </p></dd><dt><span class="term"><code class="literal">MERGES</code></span></dt><dd><p>
      L'opérateur peut supporter une jointure de fusion.
     </p></dd></dl></div><p>
   La syntaxe <code class="literal">OPERATOR()</code> est utilisée pour préciser un nom
   d'opérateur qualifié d'un schéma dans <em class="replaceable"><code>op_com</code></em>
   ou dans les autres arguments optionnels.
   Par exemple :
   </p><pre class="programlisting">COMMUTATOR = OPERATOR(mon_schema.===) ,
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.72.7"><h2>Notes</h2><p>
   <a class="xref" href="xoper.html" title="38.14. Opérateurs définis par l'utilisateur">Section 38.14</a> fournit de plus amples informations.
  </p><p>
   Il n'est pas possible de spécifier la précédence lexicale d'un opérateur
   dans <code class="command">CREATE OPERATOR</code> car le comportement de précédence
   de l'analyseur n'est pas modifiable. Voir <a class="xref" href="sql-syntax-lexical.html#SQL-PRECEDENCE" title="4.1.6. Précédence d'opérateurs">Section 4.1.6</a>
   pour des détails sur la gestion de la précédence.
  </p><p>
   Les options obsolètes, <code class="literal">SORT1</code>, <code class="literal">SORT2</code>,
   <code class="literal">LTCMP</code> et <code class="literal">GTCMP</code> étaient utilisées
   auparavant pour spécifier les noms des opérateurs de tris associés avec un
   opérateur joignable par fusion (<code class="literal">mergejoinable</code>). Ceci
   n'est plus nécessaire car l'information sur les opérateurs associés est
   disponible en cherchant les familles d'opérateur B-tree. Si une des ces
   options est fournie, elle est ignorée mais configure implicitement
   <code class="literal">MERGES</code> à true.
  </p><p>
   <a class="link" href="sql-dropoperator.html" title="DROP OPERATOR"><code class="command">DROP OPERATOR</code></a>
   est utilisé pour supprimer les opérateurs utilisateur,
   <a class="link" href="sql-alteroperator.html" title="ALTER OPERATOR"><code class="command">ALTER OPERATOR</code></a>
   pour les modifier.
  </p></div><div class="refsect1" id="id-1.9.3.72.8"><h2>Exemples</h2><p>
   La commande suivante définit un nouvel opérateur,
   <span class="quote">« <span class="quote">area-equality</span> »</span>, pour le type de données <code class="type">box</code> :
   </p><pre class="programlisting">CREATE OPERATOR === (
    LEFTARG = box,
    RIGHTARG = box,
    FUNCTION = area_equal_function,
    COMMUTATOR = ===,
    NEGATOR = !==,
    RESTRICT = area_restriction_function,
    JOIN = area_join_function,
    HASHES, MERGES
);
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.72.9"><h2>Compatibilité</h2><p>
   <code class="command">CREATE OPERATOR</code> est une extension
   <span class="productname">PostgreSQL</span>. Il n'existe pas d'opérateurs utilisateur dans le standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.72.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-alteroperator.html" title="ALTER OPERATOR"><span class="refentrytitle" id="SQL-ALTEROPERATOR-TITLE">ALTER OPERATOR</span></a>, <a class="xref" href="sql-createopclass.html" title="CREATE OPERATOR CLASS"><span class="refentrytitle">CREATE OPERATOR CLASS</span></a>, <a class="xref" href="sql-dropoperator.html" title="DROP OPERATOR"><span class="refentrytitle">DROP OPERATOR</span></a></span></div></div></div></body></html>