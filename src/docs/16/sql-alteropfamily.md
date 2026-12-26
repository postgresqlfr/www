<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER OPERATOR FAMILY</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-alteropclass.html" title="ALTER OPERATOR CLASS" /><link rel="next" href="sql-alterpolicy.html" title="ALTER POLICY" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER OPERATOR FAMILY</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alteropclass.html" title="ALTER OPERATOR CLASS">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterpolicy.html" title="ALTER POLICY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER OPERATOR CLASS </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER POLICY</td></tr></table></div><div class="refentry" id="SQL-ALTEROPFAMILY"><div class="titlepage"></div><a id="id-1.9.3.22.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER OPERATOR FAMILY</span></h2><p>ALTER OPERATOR FAMILY — Modifier la définition d'une famille d'opérateur</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
ALTER OPERATOR FAMILY <em class="replaceable"><code>nom</code></em> USING <em class="replaceable"><code>methode_indexage</code></em> ADD
  {  OPERATOR <em class="replaceable"><code>numéro_stratégie</code></em> <em class="replaceable"><code>nom_opérateur</code></em> ( <em class="replaceable"><code>type_op</code></em>, <em class="replaceable"><code>type_op</code></em> )
              [ FOR SEARCH | FOR ORDER BY <em class="replaceable"><code>nom_famille_tri</code></em> ]
   | FUNCTION <em class="replaceable"><code>numéro_support</code></em> [ ( <em class="replaceable"><code>type_op</code></em> [ , <em class="replaceable"><code>type_op</code></em> ] ) ]
              <em class="replaceable"><code>nom_fonction</code></em> [ ( <em class="replaceable"><code>type_argument</code></em> [, ...] ) ]
  } [, ... ]
ALTER OPERATOR FAMILY <em class="replaceable"><code>nom</code></em> USING <em class="replaceable"><code>methode_indexage</code></em> DROP
  {  OPERATOR <em class="replaceable"><code>numero_strategie</code></em> ( <em class="replaceable"><code>type_op</code></em> [ , <em class="replaceable"><code>type_op</code></em> ] )
   | FUNCTION <em class="replaceable"><code>numero_support</code></em> ( <em class="replaceable"><code>type_op</code></em> [ , <em class="replaceable"><code>type_op</code></em> ] )
  } [, ... ]

ALTER OPERATOR FAMILY <em class="replaceable"><code>nom</code></em> USING <em class="replaceable"><code>methode_indexation</code></em>
    RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>

ALTER OPERATOR FAMILY <em class="replaceable"><code>nom</code></em> USING <em class="replaceable"><code>methode_indexation</code></em>
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }

ALTER OPERATOR FAMILY <em class="replaceable"><code>nom</code></em> USING <em class="replaceable"><code>methode_indexation</code></em>
    SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.22.5"><h2>Description</h2><p>
   <code class="command">ALTER OPERATOR FAMILY</code> modifie la définition d'une famille
   d'opérateur. Vous pouvez ajouter des opérateurs et des fonctions du support à
   la famille, les supprimer ou modifier le nom et le propriétaire de la
   famille.
  </p><p>
   Quand les opérateurs et fonctions de support sont ajoutés à une famille avec
   la commande <code class="command">ALTER OPERATOR FAMILY</code>, ils ne font partie
   d'aucune classe d'opérateurs spécifique à l'intérieur de la famille. Ils sont
   <span class="quote">« <span class="quote">lâches</span> »</span> dans la famille. Ceci indique que ces opérateurs et
   fonctions sont compatibles avec la sémantique de la famille mais qu'ils ne
   sont pas requis pour un fonctionnement correct d'un index spécifique.  (Les
   opérateurs et fonctions qui sont ainsi nécessaires doivent être déclarés
   comme faisant partie d'une classe d'opérateurs ; voir <a class="xref" href="sql-createopclass.html" title="CREATE OPERATOR CLASS"><span class="refentrytitle">CREATE OPERATOR CLASS</span></a>.) <span class="productname">PostgreSQL</span>
   autorise la suppression des membres lâches d'une famille à tout moment, mais
   les membres d'une classe d'opérateurs ne peuvent pas être supprimés sans
   supprimer toute la classe et les index qui en dépendent. Typiquement, les
   opérateurs et fonctions sur un seul type de données font partie des classes
   d'opérateurs car ils ont besoin de supporter un index sur ce type de données
   spécifique alors que les opérateurs et familles inter-types sont fait de
   membres lâches de la famille.
  </p><p>
   Vous devez être superutilisateur pour utiliser <code class="command">ALTER OPERATOR
   FAMILY</code>. (Cette restriction est faite parce qu'une définition
   erronée d'une famille d'opérateur pourrait gêner, voire même arrêter
   brutalement le serveur.)
  </p><p>
   <code class="command">ALTER OPERATOR FAMILY</code> ne vérifie pas encore si la
   définition de l'opérateur de famille inclut tous les opérateurs et fonctions
   requis par la méthode d'indexage, ni si les opérateurs et les fonctions
   forment un ensemble cohérent et suffisant. C'est de la responsabilité de
   l'utilisateur de définir une famille d'opérateur valide.
  </p><p>
   Voir <a class="xref" href="xindex.html" title="38.16. Interfacer des extensions d'index">Section 38.16</a> pour plus d'informations.
  </p></div><div class="refsect1" id="id-1.9.3.22.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'une famille d'opérateur (pouvant être qualifié du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>methode_indexage</code></em></span></dt><dd><p>
      Le nom de la méthode d'indexage.
     </p></dd><dt><span class="term"><em class="replaceable"><code>numero_strategie</code></em></span></dt><dd><p>
      Le numéro de stratégie de la méthode d'indexage pour un opérateur associé
      avec la famille.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_operateur</code></em></span></dt><dd><p>
      Le nom d'un opérateur (pouvant être qualifié du schéma) associé avec la
      famille d'opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_op</code></em></span></dt><dd><p>
      Dans une clause <code class="literal">OPERATOR</code>, les types de données en
      opérande de l'opérateur, ou <code class="literal">NONE</code> pour signifier un
      opérateur préfixe. Contrairement à la syntaxe comparable de
      <code class="command">CREATE OPERATOR CLASS</code>, les types de données en opérande
      doivent toujours être précisés.
     </p><p>
      Dans une clause <code class="literal">ADD FUNCTION</code>, les types de données des
      opérandes que la fonction est sensée supporter, si différent des types de
      données en entrée de la fonction. Pour les fonctions de comparaison des
      index B-tree et hash, il n'est pas strictement nécessaire de spécifier
      <em class="replaceable"><code>type_op</code></em> car les types de
      données en entrée de la fonction sont toujours les bons à utiliser. Pour
      les fonctions de tri des index B-tree, les fonctions d'égalité d'image
      B-Tree, ainsi que pour toutes les fonctions des classes d'opérateurs GIST,
      SP-GiST et GIN, il est nécessaire de spécifier le type de données en
      entrée qui sera utilisé par la fonction.
     </p><p>
      Dans une clause <code class="literal">DROP FUNCTION</code>, les types de données en
      opérande que la fonction est sensée supporter doivent être précisés. Pour
      les index GiST, SP-GiST et GIN, les types en question pourraient ne pas
      être identiques aux des arguments en entrée de la fonction.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_famille_tri</code></em></span></dt><dd><p>
      Le nom d'une famille d'opérateur <code class="literal">btree</code> (pouvant être
      qualifié du schéma) décrivant l'ordre de tri associé à l'opérateur de tri.
     </p><p>
      Si ni <code class="literal">FOR SEARCH</code> ni <code class="literal">FOR ORDER BY</code> ne
      sont indiqués, <code class="literal">FOR SEARCH</code> est la valeur par défaut.
     </p></dd><dt><span class="term"><em class="replaceable"><code>numero_support</code></em></span></dt><dd><p>
      Le numéro de la fonction de support de la méthode d'indexage associé avec
      la famille d'opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_fonction</code></em></span></dt><dd><p>
      Le nom (en option qualifié du schéma) d'une fonction qui est une fonction
      de support d'une méthode d'index pour la famille d'opérateur. Si aucune
      liste d'argument n'est spécifiée, le nom doit être unique dans son schéma.
     </p></dd><dt><span class="term"><em class="replaceable"><code>argument_types</code></em></span></dt><dd><p>
      Les types de données pour les arguments de la fonction.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la famille d'opérateur
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire de la famille d'opérateur
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nouveau schéma de la famille d'opérateur.
     </p></dd></dl></div><p>
   Les clauses <code class="literal">OPERATOR</code> et <code class="literal">FUNCTION</code>
   peuvent apparaître dans n'importe quel ordre.
  </p></div><div class="refsect1" id="id-1.9.3.22.7"><h2>Notes</h2><p>
   Notez que la syntaxe <code class="literal">DROP</code> spécifie uniquement le
   <span class="quote">« <span class="quote">slot</span> »</span> dans la famille d'opérateur, par stratégie ou numéro de
   support et types de données en entrée. Le nom de l'opérateur ou de la
   fonction occupant le slot n'est pas mentionné. De plus, pour <code class="literal">DROP
   FUNCTION</code>, les types à spécifier sont les types de données en entrée
   que la fonction doit supporter ; pour les index GIN et GiST, ceci
   pourrait ne rien avoir à faire avec les types d'argument en entrée de la
   fonction.
  </p><p>
   Comme le processus des index ne vérifie pas les droits sur les fonctions
   avant de les utiliser, inclure une fonction ou un opérateur dans une famille
   d'opérateur est équivalent à donner le droit d'exécution à public. Ceci n'est
   généralement pas un problème pour les tris de fonction qui sont utiles à une
   famille d'opérateur.
  </p><p>
   Les opérateurs ne doivent pas être définis par des fonctions SQL. Une
   fonction SQL risque d'être remplacée dans la requête appelante, ce qui
   empêchera l'optimiseur de savoir si la requête peut utiliser un index.
  </p><p>
   Avant <span class="productname">PostgreSQL</span> 8.4, la clause
   <code class="literal">OPERATOR</code> pouvait inclure une option
   <code class="literal">RECHECK</code>. Ce n'est plus supporté parce que le fait qu'un
   opérateur d'index soit <span class="quote">« <span class="quote">à perte</span> »</span> est maintenant déterminé à
   l'exécution. Cela permet une gestion plus efficace des cas où un opérateur
   pourrait ou non être à perte.
  </p></div><div class="refsect1" id="id-1.9.3.22.8"><h2>Exemples</h2><p>
   La commande exemple suivant ajoute des opérateurs inter-type de données et
   ajoute les fonctions de support pour une famille d'opérateur qui contient
   déjà les classes d'opérateurs Btree pour les types de données
   <code class="type">int4</code> et <code class="type">int2</code>.
  </p><pre class="programlisting">
ALTER OPERATOR FAMILY integer_ops USING btree ADD

  -- int4 vs int2
  OPERATOR 1 &lt; (int4, int2) ,
  OPERATOR 2 &lt;= (int4, int2) ,
  OPERATOR 3 = (int4, int2) ,
  OPERATOR 4 &gt;= (int4, int2) ,
  OPERATOR 5 &gt; (int4, int2) ,
  FUNCTION 1 btint42cmp(int4, int2) ,

  -- int2 vs int4
  OPERATOR 1 &lt; (int2, int4) ,
  OPERATOR 2 &lt;= (int2, int4) ,
  OPERATOR 3 = (int2, int4) ,
  OPERATOR 4 &gt;= (int2, int4) ,
  OPERATOR 5 &gt; (int2, int4) ,
  FUNCTION 1 btint24cmp(int2, int4) ;
  </pre><p>
   Pour supprimer de nouveau ces entrées :
  </p><pre class="programlisting">
ALTER OPERATOR FAMILY integer_ops USING btree DROP

  -- int4 vs int2
  OPERATOR 1 (int4, int2) ,
  OPERATOR 2 (int4, int2) ,
  OPERATOR 3 (int4, int2) ,
  OPERATOR 4 (int4, int2) ,
  OPERATOR 5 (int4, int2) ,
  FUNCTION 1 (int4, int2) ,

  -- int2 vs int4
  OPERATOR 1 (int2, int4) ,
  OPERATOR 2 (int2, int4) ,
  OPERATOR 3 (int2, int4) ,
  OPERATOR 4 (int2, int4) ,
  OPERATOR 5 (int2, int4) ,
  FUNCTION 1 (int2, int4) ;
  </pre></div><div class="refsect1" id="id-1.9.3.22.9"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">ALTER OPERATOR FAMILY</code> dans
   le standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.22.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createopfamily.html" title="CREATE OPERATOR FAMILY"><span class="refentrytitle">CREATE OPERATOR FAMILY</span></a>, <a class="xref" href="sql-dropopfamily.html" title="DROP OPERATOR FAMILY"><span class="refentrytitle">DROP OPERATOR FAMILY</span></a>, <a class="xref" href="sql-createopclass.html" title="CREATE OPERATOR CLASS"><span class="refentrytitle">CREATE OPERATOR CLASS</span></a>, <a class="xref" href="sql-alteropclass.html" title="ALTER OPERATOR CLASS"><span class="refentrytitle">ALTER OPERATOR CLASS</span></a>, <a class="xref" href="sql-dropopclass.html" title="DROP OPERATOR CLASS"><span class="refentrytitle">DROP OPERATOR CLASS</span></a></span></div></div></div></body></html>