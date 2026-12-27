---
title: "CREATE ACCESS METHOD"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE ACCESS METHOD</span><div class="supported-versions">Supported Versions: <a href="../18/sql-create-access-method.html">18</a> / <a href="../17/sql-create-access-method.html">17</a> / <a href="../16/sql-create-access-method.html">16</a> / <strong>15</strong></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-copy.html" title="COPY">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createaggregate.html" title="CREATE AGGREGATE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">COPY </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 15.19">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE AGGREGATE</td></tr></table></div><a id="SQL-CREATE-ACCESS-METHOD"></a><div class="titlepage"></div><a id="id-1.9.3.56.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE ACCESS METHOD</span>

<div class="pgContent"><p>CREATE ACCESS METHOD — Définir une nouvelle méthode d'accès</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
CREATE ACCESS METHOD <em class="replaceable"><code>nom</code></em>
    TYPE <em class="replaceable"><code>type_methode_access</code></em>
    HANDLER <em class="replaceable"><code>fonction_handler</code></em>
  </pre></div>

## Description { id="id-1.9.3.56.5" }

<div class="pgContent"><p>
   <code class="command">CREATE ACCESS METHOD</code> crée une nouvelle méthode d'accès.
  </p><p>
   Le nom de la méthode d'accès doit être unique au sein de la base de données.
  </p><p>
   Seuls les superutilisateurs peuvent définir de nouvelles méthodes d'accès.
  </p></div>

## Paramètres { id="id-1.9.3.56.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la méthode d'accès à créer.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_methode_access</code></em></span></dt><dd><p>
      Cette clause spécifie le type de méthode d'accès à définir.
      Les types <code class="literal">TABLE</code> et <code class="literal">INDEX</code> sont les
      seuls possibles pour l'instant.
     </p></dd><dt><span class="term"><em class="replaceable"><code>fonction_handler</code></em></span></dt><dd><p>
      <em class="replaceable"><code>fonction_handler</code></em> est le nom
      d'une fonction existante (potentiellement qualité par le nom du schéma)
      représentant la méthode d'accès. La fonction gestionnaire doit être
      déclarée comme prenant un seul argument de type <code class="type">internal</code>,
      et son type de données en retour dépend du type de la méthode
      d'accès ; pour les méthodes d'accès <code class="literal">TABLE</code>, cela
      doit être <code class="type">table_am_handler</code> et pour les méthodes d'accès
      <code class="literal">INDEX</code>, cela doit être <code class="type">index_am_handler</code>.
      L'API niveau C que la fonction gestionnaire doit implémenter varie
      suivant le type de méthode d'accès. L'API de la méthode d'accès pour les
      tables est décrite dans <a class="xref" href="tableam.html" title="Chapitre 63. Définition de l'interface des méthodes d'accès aux tables">Chapitre 63</a> et l'API de la méthode
      d'accès pour les index est décrite dans <a class="xref" href="indexam.html" title="Chapitre 64. Définition de l'interface des méthodes d'accès aux index">Chapitre 64</a>.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.56.7" }

<div class="pgContent"><p>
   Créer une méthode d'accès d'index <code class="literal">heptree</code> avec
   une fonction handler <code class="literal">heptree_handler</code> :
   </p><pre class="programlisting">
CREATE ACCESS METHOD heptree TYPE INDEX HANDLER heptree_handler;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.56.8" }

<div class="pgContent"><p>
   <code class="command">CREATE ACCESS METHOD</code> est une
   extension <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.56.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-drop-access-method.html" title="DROP ACCESS METHOD"><span class="refentrytitle">DROP ACCESS METHOD</span></a>, <a class="xref" href="sql-createopclass.html" title="CREATE OPERATOR CLASS"><span class="refentrytitle">CREATE OPERATOR CLASS</span></a>, <a class="xref" href="sql-createopfamily.html" title="CREATE OPERATOR FAMILY"><span class="refentrytitle">CREATE OPERATOR FAMILY</span></a></span></div>
