---
title: "IMPORT FOREIGN SCHEMA"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">IMPORT FOREIGN SCHEMA</span><div class="supported-versions">Supported Versions: <a href="../18/sql-importforeignschema.html">18</a> / <a href="../17/sql-importforeignschema.html">17</a> / <strong>16</strong> / <a href="../15/sql-importforeignschema.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-grant.html" title="GRANT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-insert.html" title="INSERT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">GRANT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> INSERT</td></tr></table></div><a id="SQL-IMPORTFOREIGNSCHEMA"></a><div class="titlepage"></div><a id="id-1.9.3.151.1" class="indexterm"></a></div>

## <span class="refentrytitle">IMPORT FOREIGN SCHEMA</span>

<div class="pgContent"><p>IMPORT FOREIGN SCHEMA — importe les définitions d'une table d'une instance 
   différente</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
IMPORT FOREIGN SCHEMA <em class="replaceable"><code>schema_distant</code></em>
    [ { LIMIT TO | EXCEPT } ( <em class="replaceable"><code>nom_table</code></em> [, ...] ) ]
    FROM SERVER <em class="replaceable"><code>nom_serveur</code></em>
    INTO <em class="replaceable"><code>schema_local</code></em>
    [ OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [, ... ] ) ]
  </pre></div>

## Description { id="SQL-IMPORTFOREIGNSCHEMA-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">IMPORT FOREIGN SCHEMA</code> crée une table externe
   qui représente une table existant dans une autre instance.
   L'utilisateur qui lance la commande sera propriétaire de la nouvelle
   table externe. La table sera créée avec des définition de colonnes
   et options en cohérence avec ce qui est définit pour l'instance
   distante.
  </p><p>
   Par défaut, toutes les tables et vues, existantes dans un schéma 
   particulier de l'instance distante, sont importées.
   Il est possible de limiter la liste des tables à un sous ensemble,
   ou d'exclure des tables spécifiques.
   Les nouvelles tables externes sont toutes créées dans le schéma 
   cible, qui doit déjà exister.
  </p><p>
   Pour utiliser <code class="command">IMPORT FOREIGN SCHEMA</code>, l'utilisateur 
   doit avoir le droit <code class="literal">USAGE</code> sur l'instance
   distante, ainsi que le droit <code class="literal">CREATE</code> sur le 
   schéma cible.
  </p></div>

## Paramètres { id="id-1.9.3.151.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>schema_distant</code></em></span></dt><dd><p>
      C'est le schéma distant depuis lequel on réalise l'import. La 
      signification spécifique d'un schéma distant dépend du wrapper de 
      données distantes (foreign data wrapper) en cours d'utilisation.
     </p></dd><dt><span class="term"><code class="literal">LIMIT TO ( <em class="replaceable"><code>nom_table</code></em> [, ...] )</code></span></dt><dd><p>
      Importe seulement les tables distantes qui ont été spécifiées.
      Toutes les autres tables du schéma distant seront ignorées.
     </p></dd><dt><span class="term"><code class="literal">EXCEPT ( <em class="replaceable"><code>nom_table</code></em> [, ...] )</code></span></dt><dd><p>
      Exclut toutes les tables distantes qui ont été spécifiées.
      Toutes les tables du schéma distant seront importées sauf celles
      définies dans cette liste.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_serveur</code></em></span></dt><dd><p>
      Le serveur distant depuis lequel on importe.
     </p></dd><dt><span class="term"><em class="replaceable"><code>schéma_local</code></em></span></dt><dd><p>
      Le schéma dans lequel sont créées les tables externes pour y
      importer les données distantes.    
     </p></dd><dt><span class="term"><code class="literal">OPTIONS ( <em class="replaceable"><code>option</code></em> '<em class="replaceable"><code>valeur</code></em>' [, ...] )</code></span></dt><dd><p>
      Options à utiliser lors de l'import. 
      Les noms et valeurs autorisés d'options sont spécifiques à chaque 
      wrapper de données distantes.
     </p></dd></dl></div></div>

## Exemples { id="SQL-IMPORTFOREIGNSCHEMA-EXAMPLES" }

<div class="pgContent"><p>
   On importe la définition des tables depuis un schéma distant 
   <code class="structname">films_distants</code> du serveur <code class="structname">
    serveur_film</code>, en créant une table étrangère dans le 
   schéma local <code class="structname">films</code> :
   
   </p><pre class="programlisting">
IMPORT FOREIGN SCHEMA films_distants
    FROM SERVER serveur_film INTO films;
   </pre><p>
  </p><p>
   Comme précédemment mais en important seulement les deux tables 
   <code class="structname">acteurs</code> et
   <code class="literal">réalisateurs</code> (s'ils existent) :
   
   </p><pre class="programlisting">
IMPORT FOREIGN SCHEMA films_distants LIMIT TO (acteurs, réalisateurs)
    FROM SERVER serveur_film INTO films;
   </pre><p>
  </p></div>

## Compatibilité { id="SQL-IMPORTFOREIGNSCHEMA-COMPATIBILITY" }

<div class="pgContent"><p>
   La commande <code class="command">IMPORT FOREIGN SCHEMA</code> se conforme au
   standard <acronym class="acronym">SQL</acronym> standard, sauf sur la clause
   <code class="literal">OPTIONS</code> qui est une extension 
   <span class="productname">PostgreSQL</span>.
  </p></div>

## Voir aussi { id="id-1.9.3.151.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createforeigntable.html" title="CREATE FOREIGN TABLE"><span class="refentrytitle">CREATE FOREIGN TABLE</span></a>, <a class="xref" href="sql-createserver.html" title="CREATE SERVER"><span class="refentrytitle">CREATE SERVER</span></a></span></div>
