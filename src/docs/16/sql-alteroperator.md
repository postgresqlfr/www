<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER OPERATOR</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-altermaterializedview.html" title="ALTER MATERIALIZED VIEW" /><link rel="next" href="sql-alteropclass.html" title="ALTER OPERATOR CLASS" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER OPERATOR</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-altermaterializedview.html" title="ALTER MATERIALIZED VIEW">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alteropclass.html" title="ALTER OPERATOR CLASS">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER MATERIALIZED VIEW </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER OPERATOR CLASS</td></tr></table></div><div class="refentry" id="SQL-ALTEROPERATOR"><div class="titlepage"></div><a id="id-1.9.3.20.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle" id="SQL-ALTEROPERATOR-TITLE">ALTER OPERATOR</span></h2><p>ALTER OPERATOR — Modifier la définition d'un opérateur</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">ALTER OPERATOR <em class="replaceable"><code>nom</code></em> ( { <em class="replaceable"><code>type_gauche</code></em> | NONE } , <em class="replaceable"><code>type_droit</code></em> )
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }

ALTER OPERATOR <em class="replaceable"><code>nom</code></em> ( { <em class="replaceable"><code>type_gauche</code></em> | NONE } , <em class="replaceable"><code>type_droit</code></em> )
    SET SCHEMA <em class="replaceable"><code>nouveau_schema</code></em>

ALTER OPERATOR <em class="replaceable"><code>nom</code></em> ( { <em class="replaceable"><code>type_gauche</code></em> | NONE } , <em class="replaceable"><code>type_droit</code></em> )
    SET ( {  RESTRICT = { <em class="replaceable"><code>proc_res</code></em> | NONE }
           | JOIN = { <em class="replaceable"><code>proc_join</code></em> | NONE }
         } [, ... ] )</pre></div><div class="refsect1" id="id-1.9.3.20.5"><h2>Description</h2><p>
   <code class="command">ALTER OPERATOR</code> modifie la définition d'un opérateur.
  </p><p>
   Seul le propriétaire de l'opérateur peut utiliser <code class="command">ALTER
   OPERATOR</code>.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma de l'opérateur.
   Ces
   restrictions assurent que la modification du propriétaire produise le même
   résultat que la suppression et la re-création de l'opérateur ;
   néanmoins, un superutilisateur peut modifier le propriétaire de n'importe
   quel opérateur.
  </p></div><div class="refsect1" id="id-1.9.3.20.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de l'opérateur (éventuellement qualifié du nom du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_gauche</code></em></span></dt><dd><p>
      Le type de données de l'opérande gauche de l'opérateur ;
      <code class="literal">NONE</code> si l'opérateur n'a pas d'opérande gauche.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_droit</code></em></span></dt><dd><p>
      Le type de données de l'opérande droit de l'opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire de l'opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nouveau schéma de l'opérateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>proc_res</code></em></span></dt><dd><p>
      La fonction d'estimation de la sélectivité de restriction pour cet
      opérateur ; écrire NONE pour supprimer cet estimateur.
     </p></dd><dt><span class="term"><em class="replaceable"><code>join_proc</code></em></span></dt><dd><p>
      La fonction d'estimation de la sélectivité de jointure pour cet
      opérateur ; écrire NONE pour supprimer cet estimateur.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.20.7"><h2>Exemples</h2><p>
   Modifier le propriétaire d'un opérateur personnalisé <code class="literal">a @@
   b</code> pour le type <code class="type">text</code> :
   </p><pre class="programlisting">ALTER OPERATOR @@ (text, text) OWNER TO joe;</pre><p>
  </p><p>
   Modifier les fonctions de sélectivité de restriction et de jointure pour un
   opérateur personnalisé <code class="literal">a &amp;&amp; b</code> pour le type
   <code class="type">int[]</code> ::
   </p><pre class="programlisting">
ALTER OPERATOR &amp;&amp; (_int4, _int4) SET (RESTRICT = _int_contsel, JOIN = _int_contjoinsel);
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.20.8"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instructions <code class="command">ALTER OPERATOR</code> dans le
   standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.20.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createoperator.html" title="CREATE OPERATOR"><span class="refentrytitle">CREATE OPERATOR</span></a>, <a class="xref" href="sql-dropoperator.html" title="DROP OPERATOR"><span class="refentrytitle">DROP OPERATOR</span></a></span></div></div></div></body></html>