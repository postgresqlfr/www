<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>COMMENT</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-cluster.html" title="CLUSTER" /><link rel="next" href="sql-commit.html" title="COMMIT" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">COMMENT</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-cluster.html" title="CLUSTER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-commit.html" title="COMMIT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CLUSTER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> COMMIT</td></tr></table></div><div class="refentry" id="SQL-COMMENT"><div class="titlepage"></div><a id="id-1.9.3.52.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">COMMENT</span></h2><p>COMMENT — Définir ou modifier le commentaire associé à un objet</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">COMMENT ON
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
  </pre></div><div class="refsect1" id="id-1.9.3.52.5"><h2>Description</h2><p>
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
  </p></div><div class="refsect1" id="id-1.9.3.52.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_objet</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_relation.nom_colonne</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_agrégat</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_contrainte</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_fonction</code></em><br /></span><span class="term"><em class="replaceable"><code>op</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_opérateur</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_politique</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_procédure</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_routine</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_règle</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_trigger</code></em></span></dt><dd><p>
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
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.52.7"><h2>Notes</h2><p>
   Il n'existe pas de mécanisme de sécurité pour visualiser les
   commentaires : tout utilisateur connecté à une base de données peut voir
   les commentaires de tous les objets de la base. Pour les objets partagés
   comme les bases, les rôles et les tablespaces, les commentaires sont stockées
   globalement et tout utilisateur connecté à une base peut voir tous les
   commentaires pour les objets partagés. Du coup, ne placez pas d'informations
   critiques pour la sécurité dans vos commentaires.
  </p></div><div class="refsect1" id="id-1.9.3.52.8"><h2>Exemples</h2><p>
   Attacher un commentaire à la table <code class="literal">matable</code> :

   </p><pre class="programlisting">COMMENT ON TABLE matable IS 'Ceci est ma table.';
   </pre><p>

   Suppression du commentaire précédent :

   </p><pre class="programlisting">COMMENT ON TABLE matable IS NULL;
   </pre><p>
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
  </p></div><div class="refsect1" id="id-1.9.3.52.9"><h2>Compatibilité</h2><p>
   Il n'existe pas de commande <code class="command">COMMENT</code> dans le standard SQL.
  </p></div></div></div></body></html>