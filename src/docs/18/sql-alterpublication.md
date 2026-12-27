---
title: "ALTER PUBLICATION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER PUBLICATION</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-alterpublication.html">17</a> / <a href="../16/sql-alterpublication.html">16</a> / <a href="../15/sql-alterpublication.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterprocedure.html" title="ALTER PROCEDURE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterrole.html" title="ALTER ROLE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER PROCEDURE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER ROLE</td></tr></table></div><a id="SQL-ALTERPUBLICATION"></a><div class="titlepage"></div><a id="id-1.9.3.25.1" class="indexterm"></a></div>

## <span class="refentrytitle">ALTER PUBLICATION</span>

<div class="pgContent"><p>ALTER PUBLICATION — change la définition d'une publication</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
ALTER PUBLICATION <em class="replaceable"><code>nom</code></em> ADD <em class="replaceable"><code>objet_publication</code></em> [, ...]
ALTER PUBLICATION <em class="replaceable"><code>nom</code></em> SET <em class="replaceable"><code>objet_publication</code></em> [, ...]
ALTER PUBLICATION <em class="replaceable"><code>nom</code></em> DROP <em class="replaceable"><code>objet_supprime_publication</code></em> [, ...]
ALTER PUBLICATION <em class="replaceable"><code>nom</code></em> SET ( <em class="replaceable"><code>paramètre_publication</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )
ALTER PUBLICATION <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER PUBLICATION <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>

<span class="phrase">où <em class="replaceable"><code>objet_publication</code></em> est
parmi :</span>

    TABLE <em class="replaceable"><code>table_et_colonnes</code></em> [, ... ]
    TABLES IN SCHEMA { <em class="replaceable"><code>nom_schéma</code></em> | CURRENT_SCHEMA } [, ... ]

<span class="phrase">et <em class="replaceable"><code>objet_supprime_publication</code></em> fait partie de :</span>

    TABLE [ ONLY ] <em class="replaceable"><code>nom_table</code></em> [ * ] [, ... ]
    TABLES IN SCHEMA { <em class="replaceable"><code>nom_schéma</code></em> | CURRENT_SCHEMA } [, ... ]

<span class="phrase">et <em class="replaceable"><code>table_et_colonnes</code></em> vaut :</span>

    [ ONLY ] <em class="replaceable"><code>nom_table</code></em> [ * ] [ ( <em class="replaceable"><code>nom_colonne</code></em> [, ... ] ) ] [ WHERE ( <em class="replaceable"><code>expression</code></em> ) ]
  </pre></div>

## Description { id="id-1.9.3.25.5" }

<div class="pgContent"><p>
   La commande <code class="command">ALTER PUBLICATION</code> peut modifier les attributs
   d'une publication.
  </p><p>
   Les trois premières variantes modifient les tables/schémas faisant partie de
   la publication. La clause <code class="literal">SET</code> remplacera la liste des
   tables/schémas de la publication avec celle indiquée ; les
   schémas/tables existant qui étaient présents dans la publication seront
   supprimés. Les clauses <code class="literal">ADD</code> et <code class="literal">DROP</code>,
   respectivement, ajouteront et supprimeront une ou plusieurs tables/schémas à
   la publication. Notez qu'ajouter des tables/schémas à une publication où des
   souscriptions ont déjà eu lieu nécessitera un <a class="link" href="sql-altersubscription.html#SQL-ALTERSUBSCRIPTION-PARAMS-REFRESH-PUBLICATION">
   <code class="literal">ALTER SUBSCRIPTION ... REFRESH PUBLICATION</code></a> du côté
   de l'abonné pour devenir réelle. Notez
   aussi que <code class="literal">DROP TABLES IN SCHEMA</code> ne supprimera aucune table
   du schéma qui a été ajoutée en utilisant <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-FOR-TABLE"><code class="literal">FOR TABLE</code></a> /
   <code class="literal">ADD TABLE</code>.
  </p><p>
   La quatrième variante de cette commande listée dans le synopsis peut changer
   toutes les propriétés de la publication spécifiées dans <a class="xref" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="refentrytitle">CREATE PUBLICATION</span></a>. Les propriétés qui ne sont pas mentionnées
   dans la commande restent à leurs anciennes valeurs.
  </p><p>
   Les variantes suivantes modifient le propriétaire et le nom de la
   publication.
  </p><p>
   Vous devez être le propriétaire de la publication pour utiliser
   <code class="command">ALTER PUBLICATION</code>. Ajouter une table à une publication
   requiert en plus d'être le propriétaire de cette table. Les clauses
   <code class="literal">ADD TABLES IN SCHEMA</code> et <code class="literal">SET TABLES IN
   SCHEMA</code> pour une publication requièrent que l'utilisateur exécutant
   la requête ait l'attribut <code class="literal">SUPERUSER</code>.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et que
   ce rôle possède le droit <code class="literal">CREATE</code> sur la base de données.
   De plus, le nouveau propriétaire d'une publication
   <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-FOR-ALL-TABLES"><code class="literal">FOR ALL TABLES</code></a>
   ou <a class="link" href="sql-createpublication.html#SQL-CREATEPUBLICATION-PARAMS-FOR-TABLES-IN-SCHEMA"><code class="literal">FOR TABLES IN SCHEMA</code></a>
   doit être un superutilisateur. Néanmoins, un superutilisateur peut modifier
   le propriétaire d'une publication sans ces restrictions.
  </p><p>
   Ajouter/configurer tout schéma quand la publication quand la publication
   publie aussi une table avec une liste de colonnes et vice-verse n'est pas
   supporté.
  </p></div>

## Paramètres { id="id-1.9.3.25.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>name</code></em></span></dt><dd><p>
      Le nom d'une publication existante dont la définition doit être modifiée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Nom d'une table existante. Si <code class="literal">ONLY</code> est spécifié avant
      le nom de la table, seule cette table est affectée. Si
      <code class="literal">ONLY</code> n'est pas spécifié, la table et toutes les tables
      descendantes (s'il y en a) sont affectées. <code class="literal">*</code> peut être
      spécifié de manière facultative après le nom de la table pour indiquer
      explicitement que les tables descendantes doivent être inclues.
     </p><p>
      En supplément, une liste de colonnes peut être indiquée. Voir <a class="xref" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="refentrytitle">CREATE PUBLICATION</span></a> pour les détails. Notez qu'une
      souscription ayant plusieurs publications pour lesquelles la même table a
      été publié avec des listes de colonnes différentes n'est pas supporté.
      Voir <a class="xref" href="logical-replication-col-lists.html#LOGICAL-REPLICATION-COL-LIST-COMBINING" title="Attention : Combiner des listes de plusieurs publications">Attention : Combiner des listes de plusieurs publications</a> pour des
      détails sur des problèmes potentiels lors de la modification des listes de
      colonnes.
     </p><p>
      Si la clause optionnelle <code class="literal">WHERE</code> est indiquée, les lignes
      pour lesquelles <em class="replaceable"><code>expression</code></em>
      est évaluée à false ou NULL ne seront pas publiées. Notez que des
      parenthèses sont requises autour de l'expression. <em class="replaceable"><code>expression</code></em> est évalué avec le rôle utilisé
      pour la connexion de réplication.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_schéma</code></em></span></dt><dd><p>
      Nom d'un schéma existant.
     </p></dd><dt><span class="term"><code class="literal">SET ( <em class="replaceable"><code>param_publication</code></em> [= <em class="replaceable"><code>valeur</code></em>] [, ... ] )</code></span></dt><dd><p>
      Cette clause change les paramètres de la publication positionnés à
      l'origine par <a class="xref" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="refentrytitle">CREATE PUBLICATION</span></a>. Consulter cette
      page pour plus d'information.
     </p><div class="caution"><h3 class="title">Attention</h3><p>
       Modifier le paramètre <code class="literal">publish_via_partition_root</code> peut
       amener à des pertes ou duplications de données sur l'abonné parce que
       cela change l'identité et le schéma des tables publiées. Note que ceci
       arrive seulement quand une partition racine est indiquée comme cible de
       réplication.
      </p><p>
       Ce problème peut être évité en évitant de modifier les partitions enfants
       après la commande <code class="command">ALTER PUBLICATION ... SET</code> jusqu'à
       l'exécution de la commande <a class="link" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION"><code class="command">ALTER SUBSCRIPTION ... REFRESH
       PUBLICATION</code></a> et seulement en rafraichissant avec l'option
       <code class="literal">copy_data = off</code>.
      </p></div></dd><dt><span class="term"><em class="replaceable"><code>nouveau_proprietaire</code></em></span></dt><dd><p>
      Le nom d'utilisateur du nouveau propriétaire de la publication.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la publication.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.25.7" }

<div class="pgContent"><p>
   Changer la publication pour ne publier que les suppressions et les mises à
   jour :
   </p><pre class="programlisting">
ALTER PUBLICATION noinsert SET (publish = 'update, delete');
   </pre><p>
  </p><p>
   Ajouter des tables à la publication :
   </p><pre class="programlisting">
ALTER PUBLICATION mypublication ADD TABLE users (user_id, firstname), departments;
</pre><p>
   Modifier l'ensemble de colonnes publiées pour une table :
</p><pre class="programlisting">
ALTER PUBLICATION mypublication SET TABLE users (user_id, firstname, lastname), TABLE departments;
</pre><p>
   Ajouter les schémas <code class="structname">marketing</code> et
   <code class="structname">sales</code> à la publication
   <code class="structname">sales_publication</code> :
</p><pre class="programlisting">
ALTER PUBLICATION sales_publication ADD TABLES IN SCHEMA marketing, sales;
</pre><p>
  </p><p>
   Ajouter les tables <code class="structname">users</code>,
   <code class="structname">departments</code> et le schéma
   <code class="structname">production</code> à la publication
   <code class="structname">production_publication</code> :
</p><pre class="programlisting">
ALTER PUBLICATION production_publication ADD TABLE users, departments, TABLES IN SCHEMA production;
   </pre><p>
  </p></div>

## Compatibilé { id="id-1.9.3.25.8" }

<div class="pgContent"><p>
   <code class="command">ALTER PUBLICATION</code> est une extension
   <span class="productname">PostgreSQL</span> au standard SQL.
  </p></div>

## Voir aussi { id="id-1.9.3.25.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-createpublication.html" title="CREATE PUBLICATION"><span class="refentrytitle">CREATE PUBLICATION</span></a>, <a class="xref" href="sql-droppublication.html" title="DROP PUBLICATION"><span class="refentrytitle">DROP PUBLICATION</span></a>, <a class="xref" href="sql-createsubscription.html" title="CREATE SUBSCRIPTION"><span class="refentrytitle">CREATE SUBSCRIPTION</span></a>, <a class="xref" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION"><span class="refentrytitle">ALTER SUBSCRIPTION</span></a></span></div>
