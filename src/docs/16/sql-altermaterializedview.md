---
title: "ALTER MATERIALIZED VIEW"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER MATERIALIZED VIEW</span><div class="supported-versions">Supported Versions: <a href="../18/sql-altermaterializedview.html">18</a> / <a href="../17/sql-altermaterializedview.html">17</a> / <strong>16</strong> / <a href="../15/sql-altermaterializedview.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterlargeobject.html" title="ALTER LARGE OBJECT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alteroperator.html" title="ALTER OPERATOR">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER LARGE OBJECT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER OPERATOR</td></tr></table></div><a id="SQL-ALTERMATERIALIZEDVIEW"></a><div class="titlepage"></div><a id="id-1.9.3.19.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER MATERIALIZED VIEW</span>

<div class="pgContent"><p>ALTER MATERIALIZED VIEW — modifier la définition d'une vue matérialisée</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER MATERIALIZED VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    <em class="replaceable"><code>action</code></em> [, ... ]
ALTER MATERIALIZED VIEW <em class="replaceable"><code>nom</code></em>
    [ NO ] DEPENDS ON EXTENSION <em class="replaceable"><code>nom_extension</code></em>
ALTER MATERIALIZED VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    RENAME [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> TO <em class="replaceable"><code>nouveau_nom_colonne</code></em>
ALTER MATERIALIZED VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER MATERIALIZED VIEW [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
    SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
ALTER MATERIALIZED VIEW ALL IN TABLESPACE <em class="replaceable"><code>nom</code></em> [ OWNED BY <em class="replaceable"><code>nom_rôle</code></em> [, ... ] ]
    SET TABLESPACE <em class="replaceable"><code>nouveau_tablespace</code></em> [ NOWAIT ]

<span class="phrase">où <em class="replaceable"><code>action</code></em> fait partie
de :</span>

    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET STATISTICS <em class="replaceable"><code>integer</code></em>
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET ( <em class="replaceable"><code>option_colonne</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> RESET ( <em class="replaceable"><code>option_colonne</code></em> [, ... ] )
    ALTER [ COLUMN ] <em class="replaceable"><code>column_name</code></em> SET STORAGE { PLAIN | EXTERNAL | EXTENDED | MAIN | DEFAULT }
    ALTER [ COLUMN ] <em class="replaceable"><code>nom_colonne</code></em> SET COMPRESSION <em class="replaceable"><code>méthode_compression</code></em>
    CLUSTER ON <em class="replaceable"><code>nom_index</code></em>
    SET WITHOUT CLUSTER
    SET ACCESS METHOD <em class="replaceable"><code>nouvelle_méthode_accès</code></em>
    SET TABLESPACE <em class="replaceable"><code>nouveau_tablespace</code></em>
    SET ( <em class="replaceable"><code>paramètre_stockage</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] )
    RESET ( <em class="replaceable"><code>paramètre_stockage</code></em> [, ... ] )
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
  </pre></div>

## Description { id="id-1.9.3.19.5" }

<div class="pgContent"><p>
   <code class="command">ALTER MATERIALIZED VIEW</code> modifie les différentes propriétés
   d'une vue matérialisée existante.
  </p><p>
   Vous devez être le propriétaire d'une vue matérialisée pour utiliser
   <code class="command">ALTER MATERIALIZED VIEW</code>. Pour changer le schéma d'une vue
   matérialisée, vous devez aussi avoir le droit <code class="literal">CREATE</code> sur
   le nouveau schéma.
   Pour modifier le propriétaire, vous devez être capavle d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma de la vue
   matérialisée.
   (Ces restrictions assurent que la modification du propriétaire ne vous permet
   pas plus que ce que vous pourriez faire en supprimant puis récréant la vue
   matérialisée. Néanmoins, un superutilisateur peut modifier le propriétaire
   d'une vue.)
  </p><p>
   Les différentes formes et actions disponibles pour <code class="command">ALTER
   MATERIALIZED VIEW</code> sont un sous-ensemble de celles disponibles pour
   <code class="command">ALTER TABLE</code>, et ont la même signification quand elles sont
   utilisées pour les vues matérialisées. Pour plus de détails, voir les
   descriptions sur <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER
   TABLE</code></a>.
  </p></div>

## Paramètrs { id="id-1.9.3.19.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Nom, potentiellement qualifié du nom du schéma, d'une vue matérialisée
      existante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_colonne</code></em></span></dt><dd><p>
      Nom d'une colonne déjà existante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_extension</code></em></span></dt><dd><p>
      Nom de l'extension dont dépend la vue matérialisée (ou dont elle ne dépend
      plus si le mot-clé <code class="literal">NO</code> est ajouté). Une vue matérialisée
      dépendante d'une extension est automatiquement supprimée quand l'extension
      est supprimée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom_colonne</code></em></span></dt><dd><p>
      Nouveau nom d'une colonne existante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Nom utilisateur du nouveau propriétaire de la vue matérialisée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Nouveau nom de la vue matérialisée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Nouveau schéma de la vue matérialisée.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.19.7" }

<div class="pgContent"><p>
   Renommer la vue matérialisée <code class="literal">truc</code> en
   <code class="literal">chose</code> :
   </p><pre class="programlisting">
ALTER MATERIALIZED VIEW truc RENAME TO chose;
   </pre></div>

## Compatibilité { id="id-1.9.3.19.8" }

<div class="pgContent"><p>
   <code class="command">ALTER MATERIALIZED VIEW</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.19.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-creatematerializedview.html" title="CREATE MATERIALIZED VIEW"><span class="refentrytitle">CREATE MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-dropmaterializedview.html" title="DROP MATERIALIZED VIEW"><span class="refentrytitle">DROP MATERIALIZED VIEW</span></a>, <a class="xref" href="sql-refreshmaterializedview.html" title="REFRESH MATERIALIZED VIEW"><span class="refentrytitle">REFRESH MATERIALIZED VIEW</span></a></span></div>
