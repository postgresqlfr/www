---
title: "ALTER OPERATOR"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER OPERATOR</span><div class="supported-versions">Supported Versions: <a href="../18/sql-alteroperator.html">18</a> / <strong>17</strong> / <a href="../16/sql-alteroperator.html">16</a> / <a href="../15/sql-alteroperator.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-altermaterializedview.html" title="ALTER MATERIALIZED VIEW">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alteropclass.html" title="ALTER OPERATOR CLASS">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER MATERIALIZED VIEW </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER OPERATOR CLASS</td></tr></table></div><a id="SQL-ALTEROPERATOR"></a><div class="titlepage"></div><a id="id-1.9.3.20.1" class="indexterm"></a></div>

## <span class="refentrytitle" id="SQL-ALTEROPERATOR-TITLE">ALTER OPERATOR</span>

<div class="pgContent"><p>ALTER OPERATOR — Modifier la définition d'un opérateur</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">ALTER OPERATOR <em class="replaceable"><code>nom</code></em> ( { <em class="replaceable"><code>type_gauche</code></em> | NONE } , <em class="replaceable"><code>type_droit</code></em> )
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }

ALTER OPERATOR <em class="replaceable"><code>nom</code></em> ( { <em class="replaceable"><code>type_gauche</code></em> | NONE } , <em class="replaceable"><code>type_droit</code></em> )
    SET SCHEMA <em class="replaceable"><code>nouveau_schema</code></em>

ALTER OPERATOR <em class="replaceable"><code>nom</code></em> ( { <em class="replaceable"><code>type_gauche</code></em> | NONE } , <em class="replaceable"><code>type_droit</code></em> )
    SET ( {  RESTRICT = { <em class="replaceable"><code>proc_res</code></em> | NONE }
           | JOIN = { <em class="replaceable"><code>proc_join</code></em> | NONE }
           | COMMUTATOR = <em class="replaceable"><code>op_com</code></em>
           | NEGATOR = <em class="replaceable"><code>op_neg</code></em>
           | HASHES
           | MERGES
          } [, ... ] )</pre></div>

## Description { id="id-1.9.3.20.5" }

<div class="pgContent"><p>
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
  </p></div>

## Paramètres { id="id-1.9.3.20.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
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
     </p></dd><dt><span class="term"><em class="replaceable"><code>op_com</code></em></span></dt><dd><p>
      Le commutateur de cet opérateur. Peut seulement être modifié si
      l'opérateur n'a pas de commutateur existant.
     </p></dd><dt><span class="term"><em class="replaceable"><code>op_neg</code></em></span></dt><dd><p>
      La négation de l'opérateur. Peut seulement être modifié si l'opérateur
      n'a pas de naégation existante.
     </p></dd><dt><span class="term"><code class="literal">HASHES</code></span></dt><dd><p>
      Précise si cette opérateur peut supporter une jointure par hachage.
      Peut seulement être activé, mais pas désactivé.
     </p></dd><dt><span class="term"><code class="literal">MERGES</code></span></dt><dd><p>
      Précise si cette opérateur peut supporter une jointure par assemblage.
      Peut seulement être activé, mais pas désactivé.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.20.7" }

<div class="pgContent"><p>
   Référez-vous à <a class="xref" href="xoper.html" title="36.14. Opérateurs définis par l'utilisateur">Section 36.14</a> et
   <a class="xref" href="xoper-optimization.html" title="36.15. Informations sur l'optimisation d'un opérateur">Section 36.15</a> pour plus d'informations.
  </p><p>
   Comme les commutateurs arrivent par paires, chacun étant le commutateur de
   l'autre, <code class="literal">ALTER OPERATOR SET COMMUTATOR</code> va aussi
   configurer le commutateur de <em class="replaceable"><code>op_com</code></em> pour être le commutateur cible. De
   la même façon, <code class="literal">ALTER OPERATOR SET NEGATOR</code> configurera
   aussi le négatif de <em class="replaceable"><code>op_neg</code></em>
   comme opérateur cible. De ce fait, vous devez être le propriétaire de
   l'opérateur commutateur ou négateur, ainsi que de l'opérateur cible.
  </p></div>

## Exemples { id="id-1.9.3.20.8" }

<div class="pgContent"><p>
   Modifier le propriétaire d'un opérateur personnalisé <code class="literal">a @@
   b</code> pour le type <code class="type">text</code> :
   </p><pre class="programlisting">ALTER OPERATOR @@ (text, text) OWNER TO joe;</pre><p>
  </p><p>
   Modifier les fonctions de sélectivité de restriction et de jointure pour un
   opérateur personnalisé <code class="literal">a &amp;&amp; b</code> pour le type
   <code class="type">int[]</code> ::
   </p><pre class="programlisting">
ALTER OPERATOR &amp;&amp; (int[], int[]) SET (RESTRICT = _int_contsel, JOIN = _int_contjoinsel);
</pre><p>
  </p><p>
   Mark the <code class="literal">&amp;&amp;</code> operator as being its own
   commutator:
</p><pre class="programlisting">
ALTER OPERATOR &amp;&amp; (int[], int[]) SET (COMMUTATOR = &amp;&amp;);
</pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.20.9" }

<div class="pgContent"><p>
   Il n'existe pas d'instructions <code class="command">ALTER OPERATOR</code> dans le
   standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.20.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createoperator.html" title="CREATE OPERATOR"><span class="refentrytitle">CREATE OPERATOR</span></a>, <a class="xref" href="sql-dropoperator.html" title="DROP OPERATOR"><span class="refentrytitle">DROP OPERATOR</span></a></span></div>
