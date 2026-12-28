---
title: "COMMENT"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">COMMENT</span><div class="supported-versions">Supported Versions: <a href="../18/sql-comment.html">18</a> / <a href="../17/sql-comment.html">17</a> / <strong>16</strong> / <a href="../15/sql-comment.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-cluster.html" title="CLUSTER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CLUSTER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-comment.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-commit.html" title="COMMIT">COMMIT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-COMMENT"></a><div class="titlepage"></div><a id="id-1.9.3.52.1" class="indexterm"></a></div>

## <span class="refentrytitle">COMMENT</span>

<div class="pgContent"><p>COMMENT — Définir ou modifier le commentaire associé à un objet</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">COMMENT ON
{
  ACCESS METHOD <em class="replaceable"><code>nom_objet</code></em> |
  AGGREGATE <em class="replaceable"><code>nom_agrégat</code></em> ( <em class="replaceable"><code>signature_agrégat</code></em> ) |
  CAST (<em class="replaceable"><code>type_source</code></em> AS <em class="replaceable"><code>type_cible</code></em>) |
  COLLATION <em class="replaceable"><code>nom_objet</code></em> |
  COLUMN <em class="replaceable"><code>nom_relation</code></em>.<em class="replaceable"><code>nom_colonne</code></em> |
  CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> ON <em class="replaceable"><code>nom_table</code></em> |
  CONSTRAINT <em class="replaceable"><code>nom_contrainte</code></em> ON DOMAIN <em class="replaceable"><code>nom_domaine</code></em> |
  CONVERSION <em class="replaceable"><code>nom_objet</code></em> |
  DATABASE <em class="replaceable"><code>nom_objet</code></em> |
  DOMAIN <em class="replaceable"><code>nom_objet</code></em> |
  EXTENSION <em class="replaceable"><code>nom_objet</code></em> |
  EVENT TRIGGER <em class="replaceable"><code>nom_objet</code></em> |
  FOREIGN DATA WRAPPER <em class="replaceable"><code>nom_objet</code></em> |
  FOREIGN TABLE <em class="replaceable"><code>nom_objet</code></em> |
  FUNCTION <em class="replaceable"><code>nom_fonction</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] |
  INDEX <em class="replaceable"><code>nom_objet</code></em> |
  LARGE OBJECT <em class="replaceable"><code>oid_large_objet</code></em> |
  MATERIALIZED VIEW <em class="replaceable"><code>nom_objet</code></em> |
  OPERATOR <em class="replaceable"><code>op</code></em> (<em class="replaceable"><code>type_opérande1</code></em>, <em class="replaceable"><code>type_opérande2</code></em>) |
  OPERATOR CLASS <em class="replaceable"><code>nom_objet</code></em> USING <em class="replaceable"><code>méthode_indexage</code></em> |
  OPERATOR FAMILY <em class="replaceable"><code>nom_objet</code></em> USING <em class="replaceable"><code>méthode_index</code></em> |
  POLICY <em class="replaceable"><code>nom_politique</code></em> ON <em class="replaceable"><code>nom_table</code></em> |
  PROCEDURE <em class="replaceable"><code>nom_procédure</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] |
  PUBLICATION <em class="replaceable"><code>nom_objet</code></em> |
  ROLE <em class="replaceable"><code>nom_objet</code></em> |
  ROUTINE <em class="replaceable"><code>nom_routine</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] |
  RULE <em class="replaceable"><code>nom_règle</code></em> ON <em class="replaceable"><code>nom_table</code></em> |
  SCHEMA <em class="replaceable"><code>nom_objet</code></em> |
  SEQUENCE <em class="replaceable"><code>nom_objet</code></em> |
  SERVER <em class="replaceable"><code>nom_objet</code></em> |
  STATISTICS <em class="replaceable"><code>nom_objet</code></em> |
  SUBSCRIPTION <em class="replaceable"><code>nom_objet</code></em> |
  TABLE <em class="replaceable"><code>nom_objet</code></em> |
  TABLESPACE <em class="replaceable"><code>nom_objet</code></em> |
  TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom_objet</code></em> |
  TEXT SEARCH DICTIONARY <em class="replaceable"><code>nom_objet</code></em> |
  TEXT SEARCH PARSER <em class="replaceable"><code>nom_objet</code></em> |
  TEXT SEARCH TEMPLATE <em class="replaceable"><code>nom_objet</code></em> |
  TRANSFORM FOR <em class="replaceable"><code>nom_type</code></em> LANGUAGE <em class="replaceable"><code>nom_langage</code></em> |
  TRIGGER <em class="replaceable"><code>nom_trigger</code></em> ON <em class="replaceable"><code>nom_table</code></em> |
  TYPE <em class="replaceable"><code>nom_objet</code></em> |
  VIEW <em class="replaceable"><code>nom_objet</code></em>
} IS { <em class="replaceable"><code>texte</code></em> | NULL }

<span class="phrase">où <em class="replaceable"><code>signature_agrégat</code></em> est :</span>

* |
[ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ] |
[ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ] ] ORDER BY [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ]
  </pre></div>

## Description { id="id-1.9.3.52.5" }

<div class="pgContent"><p>
   <code class="command">COMMENT</code> enregistre, modifie ou supprime un commentaire
   sur un objet de la base de données.
  </p><p>
   Seule une chaîne de commentaire est stockée pour chaque objet. Exécuter une
   nouvelle fois <code class="command">COMMENT</code> pour le même objet remplace le
   commentaire existant. Indiquer <code class="literal">NULL</code> ou une chaîne vide
   (<code class="literal">''</code>) supprime le commentaire. Les commentaires sont
   automatiquement supprimés quand leur objet est supprimé.
  </p><p>
   Un verrou <code class="literal">SHARE UPDATE EXCLUSIVE</code> est acquis sur l'objet
   concerné par le commentaire.
  </p><p>
   Pour la plupart des types d'objet, seul le propriétaire de l'objet peut
   configurer le commentaire. Les rôles n'ont pas de propriétaires, donc la
   règle pour <code class="literal">COMMENT ON ROLE</code> est que vous devez être
   superutilisateur pour commenter un rôle superutilisateur ou avoir
   l'attribut <code class="literal">CREATEROLE</code> et disposer de l'option
   <code class="literal">ADMIN OPTION</code> sur le rôle cible.
   De la même façon, les méthodes d'accès n'ont pas encore de
   propriétaire ; vous devez être superutilisateur pour modifier le
   commentaire d'une méthode d'accès. Bien sûr, un superutilisateur peut
   ajouter un commentaire sur n'importe quel objet.
  </p><p>
   Les commentaires sont visibles avec la famille de commandes
   <code class="command">\d</code>, de <span class="application">psql</span>. D'autres
   interfaces utilisateur de récupération des commentaires peuvent être
   construites au-dessus des fonctions intégrées qu'utilise
   <span class="application">psql</span>, à savoir
   <code class="function">obj_description</code>, <code class="function">col_description</code> et
   <code class="function">shobj_description</code>.  (Voir <a class="xref" href="functions-info.html#FUNCTIONS-INFO-COMMENT-TABLE" title="Tableau 9.78. Fonctions d'informations sur les commentaires">Tableau 9.78</a>.)
  </p></div>

## Paramètres { id="id-1.9.3.52.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_objet</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_relation.nom_colonne</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_agrégat</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_contrainte</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_fonction</code></em><br /></span><span class="term"><em class="replaceable"><code>op</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_opérateur</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_politique</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_procédure</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_routine</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_règle</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_trigger</code></em></span></dt><dd><p>
      Le nom de l'objet à commenter. Les noms des objets qui résident dans des
      schémas (tables, fonctions, etc.) peuvent être qualifiés du nom du schéma.
      Lorsque le commentaire est placé sur une colonne, <em class="replaceable"><code>nom_relation</code></em> doit faire référence à une
      table, une vue, un type composite ou une table distante.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_domaine</code></em></span></dt><dd><p>
      Lors de l'ajout d'un commentaire sur une contrainte, un trigger, une règle
      ou une politique, ces paramètres spécifient le nom de la table ou du
      domaine sur lequel cet objet est défini.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_source</code></em></span></dt><dd><p>
      Le nom du type de donnée source du transtypage.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_cible</code></em></span></dt><dd><p>
      Le nom du type de données cible du transtypage.
     </p></dd><dt><span class="term"><em class="replaceable"><code>mode_arg</code></em></span></dt><dd><p>
      Le mode d'un argument de la fonction, de la procédure ou de
      l'agrégat : <code class="literal">IN</code>, <code class="literal">OUT</code>,
      <code class="literal">INOUT</code> ou <code class="literal">VARIADIC</code>. En cas
      d'omission, la valeur par défaut est <code class="literal">IN</code>.
      <code class="command">COMMENT</code> ne tient pas compte, à l'heure actuelle, des
      arguments <code class="literal">OUT</code> car seuls ceux en entrée sont nécessaires
      pour déterminer l'identité de la fonction. Lister les arguments
      <code class="literal">IN</code>, <code class="literal">INOUT</code> et
      <code class="literal">VARIADIC</code> est suffisant.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_arg</code></em></span></dt><dd><p>
      Le nom d'un argument de la fonction, de la procédure ou de l'agrégat.
      <code class="command">COMMENT ON FUNCTION</code> ne tient pas compte, à l'heure
      actuelle, des noms des arguments, seuls les types de données des arguments
      sont nécessaires pour déterminer l'identité de la fonction.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_arg</code></em></span></dt><dd><p>
      Le type de données d'un argument de la fonction, de la procédure ou de
      l'agrégat.
     </p></dd><dt><span class="term"><em class="replaceable"><code>oid_objet_large</code></em></span></dt><dd><p>
      L'OID de l'objet large.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_gauche</code></em><br /></span><span class="term"><em class="replaceable"><code>type_droit</code></em></span></dt><dd><p>
      Les types de données des arguments de l'opérateur (avec en option le nom
      du schéma). Écrire <code class="literal">NONE</code> pour l'argument manquant d'un
      opérateur préfixe.
     </p></dd><dt><span class="term"><code class="literal">PROCEDURAL</code></span></dt><dd><p>
      Inutilisé.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_type</code></em></span></dt><dd><p>
      Le nom du type de données de la transformation.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_langage</code></em></span></dt><dd><p>
      Le nom du langage de la transformation.
     </p></dd><dt><span class="term"><em class="replaceable"><code>texte</code></em></span></dt><dd><p>
      Le nouveau commentaire, rédigé sous la forme d'une chaîne littérale.
      Une chaîne vide (<code class="literal">''</code>) supprime le commentaire.
     </p></dd><dt><span class="term"><code class="literal">NULL</code></span></dt><dd><p>
      Écrire <code class="literal">NULL</code> pour supprimer le commentaire.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.52.7" }

<div class="pgContent"><p>
   Il n'existe pas de mécanisme de sécurité pour visualiser les
   commentaires : tout utilisateur connecté à une base de données peut voir
   les commentaires de tous les objets de la base. Pour les objets partagés
   comme les bases, les rôles et les tablespaces, les commentaires sont stockées
   globalement et tout utilisateur connecté à une base peut voir tous les
   commentaires pour les objets partagés. Du coup, ne placez pas d'informations
   critiques pour la sécurité dans vos commentaires.
  </p></div>

## Exemples { id="id-1.9.3.52.8" }

<div class="pgContent"><p>
   Attacher un commentaire à la table <code class="literal">matable</code> :

   </p></div>

```sql
COMMENT ON TABLE matable IS 'Ceci est ma table.';
   
```

<div class="pgContent"><p>

   Suppression du commentaire précédent :

   </p></div>

```sql
COMMENT ON TABLE matable IS NULL;
   
```

<div class="pgContent"><p>
  </p><p>
   Quelques exemples supplémentaires :

   </p><pre class="programlisting">+COMMENT ON ACCESS METHOD gin IS Méthode d''accès GIN';
COMMENT ON AGGREGATE mon_agregat (double precision) IS 'Calcul d''une variance type';
COMMENT ON CAST (text AS int4) IS 'Transtypage de text en int4';
COMMENT ON COLLATION "fr_CA" IS 'Canadian French';
COMMENT ON COLUMN ma_table.ma_colonne IS 'Numéro employé';
COMMENT ON CONVERSION ma_conv IS 'Conversion vers UTF8';
COMMENT ON CONSTRAINT bar_col_cons ON bar IS 'Contrainte sur la colonne col';
COMMENT ON CONSTRAINT dom_col_constr ON DOMAIN dom IS 'Contrainte sur la colonne du domaine';
COMMENT ON DATABASE ma_base IS 'Base de données de développement';
COMMENT ON DOMAIN mon_domaine IS 'Domaine des adresses de courriel';
COMMENT ON EVENT TRIGGER abort_ddl IS 'Annule toute commande DDL';
COMMENT ON EXTENSION hstore IS 'implémente le type de données hstore';
COMMENT ON FOREIGN DATA WRAPPER mon_wrapper IS 'mon wrapper de données distantes';
COMMENT ON FOREIGN TABLE ma_table_distante IS 'Information employés dans une autre base';
COMMENT ON FUNCTION ma_fonction (timestamp) IS 'Retourner des chiffres romains';
COMMENT ON INDEX mon_index IS 'S'assurer de l'unicité de l'ID de l'employé';
COMMENT ON LANGUAGE plpython IS 'Support de Python pour les procedures stockées';
COMMENT ON LARGE OBJECT 346344 IS 'Document de planification';
COMMENT ON MATERIALIZED VIEW ma_vuemat IS 'Résumé de l\'historique des ordres';
COMMENT ON OPERATOR ^ (text, text) IS 'L\'intersection de deux textes';
COMMENT ON OPERATOR - (NONE, integer) IS 'Moins unaire';
COMMENT ON OPERATOR CLASS int4ops USING btree IS 'Opérateurs d'entiers sur quatre octets pour les index btrees';
COMMENT ON OPERATOR FAMILY integer_ops USING btree IS 'Tous les opérateurs entiers pour les index btree';
COMMENT ON POLICY ma_politique ON ma_table IS 'Filtre des lignes par utilisateur';
COMMENT ON PROCEDURE ma_proc (integer, integer) IS 'Lance un rapport';
COMMENT ON PUBLICATION toutes_tables IS 'Publit toutes les opérations sur toutes les tables';
COMMENT ON ROLE mon_role IS 'Groupe d'administration pour les tables finance';
COMMENT ON ROUTINE ma_routine (integer, integer) IS 'Exécute une routine (qui est une fonction ou une procédure)';
COMMENT ON RULE ma_regle ON my_table IS 'Tracer les mises à jour des enregistrements d\'employé';
COMMENT ON SCHEMA mon_schema IS 'Données du département';
COMMENT ON SEQUENCE ma_sequence IS 'Utilisé pour engendrer des clés primaires';
COMMENT ON SERVER mon_serveur IS 'mon serveur distant';
COMMENT ON STATISTICS ma_statistique IS 'Améliore les estimations de ligne de l''optimiseur';
COMMENT ON SUBSCRIPTION toutes_tables IS 'Souscription pour toutes les opérations sur toutes les tables';
COMMENT ON TABLE mon_schema.ma_table IS 'Informations sur les employés';
COMMENT ON TABLESPACE mon_tablespace IS 'Tablespace pour les index';
COMMENT ON TEXT SEARCH CONFIGURATION my_config IS 'Filtre des mots spéciaux';
COMMENT ON TEXT SEARCH DICTIONARY swedish IS 'Stemmer Snowball pour le Suédois';
COMMENT ON TEXT SEARCH PARSER my_parser IS 'Divise le texte en mot';
COMMENT ON TEXT SEARCH TEMPLATE snowball IS 'Stemmer Snowball';
COMMENT ON TRANSFORM FOR hstore LANGUAGE plpython3u IS 'Transformation entre hstore et un dictionnaire Python';
COMMENT ON TRIGGER mon_trigger ON my_table IS 'Utilisé pour RI';
COMMENT ON TYPE complex IS 'Type de données pour les nombres complexes';
COMMENT ON VIEW ma_vue IS 'Vue des coûts départementaux';
COMMENT ON VIEW ma_vue IS NULL;
   </pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.52.9" }

<div class="pgContent"><p>
   Il n'existe pas de commande <code class="command">COMMENT</code> dans le standard SQL.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-cluster.html" title="CLUSTER"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CLUSTER</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-comment.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-commit.html" title="COMMIT">COMMIT <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-comment.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/comment.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
