<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER EXTENSION</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-altereventtrigger.html" title="ALTER EVENT TRIGGER" /><link rel="next" href="sql-alterforeigndatawrapper.html" title="ALTER FOREIGN DATA WRAPPER" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER EXTENSION</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-altereventtrigger.html" title="ALTER EVENT TRIGGER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterforeigndatawrapper.html" title="ALTER FOREIGN DATA WRAPPER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER EVENT TRIGGER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER FOREIGN DATA WRAPPER</td></tr></table></div><div class="refentry" id="SQL-ALTEREXTENSION"><div class="titlepage"></div><a id="id-1.9.3.11.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER EXTENSION</span></h2><p>ALTER EXTENSION — 
   modifie la définition d'une extension
  </p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
ALTER EXTENSION <em class="replaceable"><code>nom</code></em> UPDATE [ TO <em class="replaceable"><code>nouvelle_version</code></em> ]
ALTER EXTENSION <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
ALTER EXTENSION <em class="replaceable"><code>nom</code></em> ADD <em class="replaceable"><code>objet_membre</code></em>
ALTER EXTENSION <em class="replaceable"><code>nom</code></em> DROP <em class="replaceable"><code>objet_membre</code></em>

<span class="phrase">où <em class="replaceable"><code>objet_membre</code></em> peut être :</span>

  ACCESS METHOD <em class="replaceable"><code>nom_objet</code></em> |
  AGGREGATE <em class="replaceable"><code>nom_agrégat</code></em> ( <em class="replaceable"><code>signature_agrégat</code></em> ) |
  CAST (<em class="replaceable"><code>type_source</code></em> AS <em class="replaceable"><code>type_cible</code></em>) |
  COLLATION <em class="replaceable"><code>nom_objet</code></em> |
  CONVERSION <em class="replaceable"><code>nom_objet</code></em> |
  DOMAIN <em class="replaceable"><code>nom_objet</code></em> |
  EVENT TRIGGER <em class="replaceable"><code>nom_objet</code></em> |
  FOREIGN DATA WRAPPER <em class="replaceable"><code>nom_objet</code></em> |
  FOREIGN TABLE <em class="replaceable"><code>nom_objet</code></em> |
  FUNCTION <em class="replaceable"><code>nom_fonction</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] |
  MATERIALIZED VIEW <em class="replaceable"><code>nom_objet</code></em> |
  OPERATOR <em class="replaceable"><code>nom_opérateur</code></em> (<em class="replaceable"><code>type_gauche</code></em>, <em class="replaceable"><code>type_droit</code></em>) |
  OPERATOR CLASS <em class="replaceable"><code>nom_objet</code></em> USING <em class="replaceable"><code>méthode_indexage</code></em> |
  OPERATOR FAMILY <em class="replaceable"><code>nom_objet</code></em> USING <em class="replaceable"><code>méthode_indexage</code></em> |
  [ PROCEDURAL ] LANGUAGE <em class="replaceable"><code>nom_objet</code></em> |
  PROCEDURE <em class="replaceable"><code>nom_procédure</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] |
  ROUTINE <em class="replaceable"><code>nom_routine</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] |
  SCHEMA <em class="replaceable"><code>nom_objet</code></em> |
  SEQUENCE <em class="replaceable"><code>nom_objet</code></em> |
  SERVER <em class="replaceable"><code>nom_objet</code></em> |
  TABLE <em class="replaceable"><code>nom_objet</code></em> |
  TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom_objet</code></em> |
  TEXT SEARCH DICTIONARY <em class="replaceable"><code>nom_objet</code></em> |
  TEXT SEARCH PARSER <em class="replaceable"><code>nom_objet</code></em> |
  TEXT SEARCH TEMPLATE <em class="replaceable"><code>nom_objet</code></em> |
  TRANSFORM FOR <em class="replaceable"><code>nom_type</code></em> LANGUAGE <em class="replaceable"><code>nom_langage</code></em> |
  TYPE <em class="replaceable"><code>nom_objet</code></em> |
  VIEW <em class="replaceable"><code>nom_objet</code></em>

<span class="phrase">et <em class="replaceable"><code>signature_agrégat</code></em> est :</span>

* |
[ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ] |
[ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ] ] ORDER BY [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ]
  </pre></div><div class="refsect1" id="id-1.9.3.11.5"><h2>Description</h2><p>
   <code class="command">ALTER EXTENSION</code> modifie la définition d'une extension. Il
   existe plusieurs variantes :

   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">UPDATE</code></span></dt><dd><p>
       Met à jour l'extension avec une nouvelle version. L'extension doit
       fournir le script de mise à jour adéquat (voire un ensemble de scripts)
       qui peut modifier la version en cours vers la version demandée.
      </p></dd><dt><span class="term"><code class="literal">SET SCHEMA</code></span></dt><dd><p>
       Déplace les objets de l'extension vers un autre schéma. L'extension doit
       permettre que ses objets soient déplacés pour que cette commande
       fonctionne.
      </p></dd><dt><span class="term"><code class="literal">ADD <em class="replaceable"><code>objet_membre</code></em></code></span></dt><dd><p>
       Ajoute un objet existant à l'extension. Cette commande est utilisée
       principalement dans les scripts de mise à jour d'extensions. L'objet
       concerné sera alors considéré comme appartenant à l'extension. Cela
       signifie principalement que l'objet ne pourra être supprimé qu'en
       supprimant l'extension.
      </p></dd><dt><span class="term"><code class="literal">DROP <em class="replaceable"><code>objet_membre</code></em></code></span></dt><dd><p>
       Supprime un objet de l'extension. Cette commande est utilisée
       principalement dans les scripts de mise à jour d'extensions. L'objet
       n'est pas supprimé : il n'appartient simplement plus à l'extension.
      </p></dd></dl></div><p>

   Voir aussi <a class="xref" href="extend-extensions.html" title="38.17. Empaqueter des objets dans une extension">Section 38.17</a> pour des informations
   complémentaires sur les extensions.
  </p><p>
   Seul le propriétaire de l'extension peut utiliser la commande <code class="command">ALTER
   EXTENSION</code> pour supprimer l'extension. Les options
   <code class="literal">ADD</code> ou <code class="literal">DROP</code> nécessitent en complément
   d'être le propriétaire de l'objet concerné par l'ajout ou la suppression.
  </p></div><div class="refsect1" id="id-1.9.3.11.6"><h2>Paramètres</h2><p>
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
       Le nom de l'extension concernée.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouvelle_version</code></em></span></dt><dd><p>
       La nouvelle version de l'extension à installer. Il peut autant s'agir
       d'un identifiant que d'une chaîne de caractère. Si cette version n'est
       pas spécifiée, la commande <code class="command">ALTER EXTENSION UPDATE</code> va
       utiliser tous les éléments de la version par défaut mentionnés dans le
       fichier de contrôle de l'extension.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
       Le nouveau schéma vers lequel déplacer l'extension.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_objet</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_agregat</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_fonction</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_opérateur</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_procédure</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_routine</code></em></span></dt><dd><p>
       Le nom d'un objet qui sera ajouté ou retiré de l'extension. Les noms de
       tables, agrégats, domaines, tables distantes, fonctions, opérateurs,
       classes d'opérateurs, familles d'opérateurs, procédures, routines,
       séquences, objets de recherche de texte, types et vues peuvent être
       qualifiés du nom du schéma.
      </p></dd><dt><span class="term"><em class="replaceable"><code>type_source</code></em></span></dt><dd><p>
       Le nom d'un type de données source d'un transtypage.
      </p></dd><dt><span class="term"><em class="replaceable"><code>type_cible</code></em></span></dt><dd><p>
       Le nom du type de donnée cible d'un transtypage.
      </p></dd><dt><span class="term"><em class="replaceable"><code>mode_arg</code></em></span></dt><dd><p>
       Le mode du paramètre d'une fonction, d'une procédure ou d'un
       agrégat : <code class="literal">IN</code>, <code class="literal">OUT</code>,
       <code class="literal">INOUT</code> ou <code class="literal">VARIADIC</code>. La valeur par
       défaut est <code class="literal">IN</code>. Notez que la commande <code class="command">ALTER
       EXTENSION</code> ne tient en réalité pas compte des paramètres dont le
       mode est <code class="literal">OUT</code> car les paramètres en entrée sont
       suffisants pour déterminer la signature de la fonction. Il est ainsi
       possible de ne spécifier que les paramètres de mode
       <code class="literal">IN</code>, <code class="literal">INOUT</code> et
       <code class="literal">VARIADIC</code>.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_arg</code></em></span></dt><dd><p>
       Le nom du paramètre de la fonction, de la procédure, ou de l'agrégat
       concerné. Notez que la commande <code class="command">ALTER EXTENSION</code> ne
       tient pas compte en réalité des noms de paramètre, car les types de
       données sont suffisants pour déterminer la signature de la méthode.
      </p></dd><dt><span class="term"><em class="replaceable"><code>type_arg</code></em></span></dt><dd><p>
       Le(s) type(s) de donnée des paramètres de la fonction, de la procédure ou
       de l'agrégat concerné (éventuellement qualifié du nom du schéma).
      </p></dd><dt><span class="term"><em class="replaceable"><code>type_gauche</code></em><br /></span><span class="term"><em class="replaceable"><code>type_droit</code></em></span></dt><dd><p>
       Le type de données des arguments (éventuellement qualifié du nom du
       schéma) d'une fonction, d'une procédure ou d'un agrégat. Écrire
       <code class="literal">NONE</code> pour l'argument manquant d'un opérateur préfixé.
      </p></dd><dt><span class="term"><code class="literal">PROCEDURAL</code></span></dt><dd><p>
       Le mot clé <code class="literal">PROCEDURAL</code> n'est pas nécessaire. Il peut
       être omis.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_type</code></em></span></dt><dd><p>
       Le nom du type de données pour la transformation.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nom_language</code></em></span></dt><dd><p>
       Le nom du langage pour la transformation.
      </p></dd></dl></div><p>
  </p></div><div class="refsect1" id="id-1.9.3.11.7"><h2>Exemples</h2><p>
   Pour mettre à jour l'extension <code class="literal">hstore</code> à la version
   2.0 :
   </p><pre class="programlisting">
ALTER EXTENSION hstore UPDATE TO '2.0';
   </pre><p>
  </p><p>
   Pour modifier le schéma de l'extension <code class="literal">hstore</code> par
   <code class="literal">utils</code> :
   </p><pre class="programlisting">
ALTER EXTENSION hstore SET SCHEMA utils;
   </pre><p>
  </p><p>
   Pour ajouter une procédure stockée existante à l'extension
   <code class="literal">hstore</code> :
   </p><pre class="programlisting">
ALTER EXTENSION hstore ADD FUNCTION populate_record(anyelement, hstore);
   </pre></div><div class="refsect1" id="id-1.9.3.11.8"><h2>Compatibilité</h2><p>
   <code class="command">ALTER EXTENSION</code> est une extension de
   <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="SQL-ALTEREXTENSION-SEE-ALSO"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createextension.html" title="CREATE EXTENSION"><span class="refentrytitle">CREATE EXTENSION</span></a>, <a class="xref" href="sql-dropextension.html" title="DROP EXTENSION"><span class="refentrytitle">DROP EXTENSION</span></a></span></div></div></div></body></html>