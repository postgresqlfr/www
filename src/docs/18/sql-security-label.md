---
title: "SECURITY LABEL"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">SECURITY LABEL</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/sql-security-label.html">17</a> / <a href="../16/sql-security-label.html">16</a> / <a href="../15/sql-security-label.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-savepoint.html" title="SAVEPOINT">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-select.html" title="SELECT">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">SAVEPOINT </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 18.6">Sommaire</a></td><td width="40%" align="right" valign="top"> SELECT</td></tr></table></div><a id="SQL-SECURITY-LABEL"></a><div class="titlepage"></div><a id="id-1.9.3.171.1" class="indexterm"></a></div>

## <span class="refentrytitle">SECURITY LABEL</span>

<div class="pgContent"><p>SECURITY LABEL — Définir ou modifier un label de sécurité appliqué à un objet</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">
SECURITY LABEL [ FOR <em class="replaceable"><code>fournisseur</code></em> ] ON
{
  TABLE <em class="replaceable"><code>nom_objet</code></em> |
  COLUMN <em class="replaceable"><code>nom_table</code></em>.<em class="replaceable"><code>nom_colonne</code></em> |
  AGGREGATE <em class="replaceable"><code>nom_agrégat</code></em> ( <em class="replaceable"><code>signature_agrégat</code></em> ) |
  DATABASE <em class="replaceable"><code>nom_objet</code></em> |
  DOMAIN <em class="replaceable"><code>nom_objet</code></em> |
  EVENT TRIGGER <em class="replaceable"><code>nom_objet</code></em> |
  FOREIGN TABLE <em class="replaceable"><code>nom_objet</code></em> |
  FUNCTION <em class="replaceable"><code>nom_fonction</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] |
  LARGE OBJECT <em class="replaceable"><code>oid_large_object</code></em> |
  MATERIALIZED VIEW <em class="replaceable"><code>nom_objet</code></em> |
  [ PROCEDURAL ] LANGUAGE <em class="replaceable"><code>nom_objet</code></em> |
  PROCEDURE <em class="replaceable"><code>nom_procédure</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] |
  PUBLICATION <em class="replaceable"><code>nom_objet</code></em> |
  ROLE <em class="replaceable"><code>nom_objet</code></em> |
  ROUTINE <em class="replaceable"><code>nom_routine</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ] |
  SCHEMA <em class="replaceable"><code>nom_objet</code></em> |
  SEQUENCE <em class="replaceable"><code>nom_objet</code></em> |
  SUBSCRIPTION <em class="replaceable"><code>nom_objet</code></em> |
  TABLESPACE <em class="replaceable"><code>nom_objet</code></em> |
  TYPE <em class="replaceable"><code>nom_objet</code></em> |
  VIEW <em class="replaceable"><code>nom_objet</code></em>
} IS { <em class="replaceable"><code>texte</code></em> | NULL }

<span class="phrase">où <em class="replaceable"><code>signature_agrégat</code></em> est :</span>

* |
[ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ] |
[ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ] ] ORDER BY [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [ , ... ]
  </pre></div>

## Description { id="id-1.9.3.171.5" }

<div class="pgContent"><p>
   <code class="command">SECURITY LABEL</code> applique un label de sécurité à un objet de la
   base de données. Un nombre arbitraire de labels de sécurité, un par fournisseur d'labels,
   peut être associé à un objet donné de la base. Les fournisseurs de labels sont des modules dynamiques
   qui s'enregistrent eux-mêmes en utilisant la fonction <code class="function">register_label_provider</code>.
  </p><div class="note"><h3 class="title">Note</h3><p>
    <code class="function">register_label_provider</code> n'est pas une fonction SQL ; elle ne peut
    être appelée que depuis du code C chargé et exécuté au sein du serveur.
   </p></div><p>
   Le fournisseur de labels détermine si un label donné est valide,
   et dans quelle mesure il est permis de l'appliquer à un objet donné. Le sens
   des labels est également laissé à la discrétion du fournisseur d'labels.
   <span class="productname">PostgreSQL</span> n'impose aucune restriction
   quant à l'interprétation que peut faire un fournisseur d'un label donné,
   se contentant simplement d'offrir un mécanisme de stockage de ces labels.
   En pratique, il s'agit de permettre l'intégration de systèmes de contrôles d'accès
   obligatoires (en anglais, <span class="foreignphrase"><em class="foreignphrase">mandatory access control</em></span>
   ou <acronym class="acronym">MAC</acronym>) tels que <span class="productname">SELinux</span>.
   De tels systèmes fondent leurs autorisations d'accès sur des labels appliqués
   aux objets, contrairement aux systèmes traditionnels d'autorisations d'accès
   discrétionnaires (en anglais, <span class="foreignphrase"><em class="foreignphrase">discretionary access
    control</em></span> ou <acronym class="acronym">DAC</acronym>) généralement
   basés sur des concepts tels que les utilisateurs et les groupes.
  </p><p>
   Vous devez être le propriétaire de l'objet pour lequel vous voulez ajouter
   un <code class="command">SECURITY LABEL</code>.
  </p></div>

## Paramètres { id="id-1.9.3.171.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_objet</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_table.nom_colonne</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_agrégat</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_fonction</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_procédure</code></em><br /></span><span class="term"><em class="replaceable"><code>nom_routine</code></em></span></dt><dd><p>
      Le nom de l'objet à labelliser. Les noms d'objets résidant dans des schémas
      (tables, fonctions, etc.) peuvent être qualifiés du nom de schéma.
     </p></dd><dt><span class="term"><em class="replaceable"><code>fournisseur</code></em></span></dt><dd><p>
      Le nom du fournisseur auquel le label est associé. Le fournisseur
      désigné doit être chargé et accepter l'opération qui lui est proposée.
      Si un seul et unique fournisseur est chargé, le nom du fournisseur peut être omis
      par soucis de concision.
     </p></dd><dt><span class="term"><em class="replaceable"><code>mode_arg</code></em></span></dt><dd><p>
      Le mode d'un argument de fonction, de procédure ou d'agrégat :
      <code class="literal">IN</code>, <code class="literal">OUT</code>, <code class="literal">INOUT</code>
      ou <code class="literal">VARIADIC</code>. Si le mode est omis, le mode par défaut
      <code class="literal">IN</code> est alors appliqué. À noter que <code class="command">SECURITY
      LABEL</code> ne porte actuellement pas sur les arguments de mode
      <code class="literal">OUT</code> dans la mesure où seuls les arguments fournis en
      entrée sont nécessaires à l'identification d'une fonction. Il suffit
      donc de lister les arguments <code class="literal">IN</code>,
      <code class="literal">INOUT</code>, et <code class="literal">VARIADIC</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_arg</code></em></span></dt><dd><p>
      Le nom d'un argument de fonction, de procédure ou d'agrégat.
      À noter que <code class="command">SECURITY LABEL ON FUNCTION</code> ne porte
      actuellement pas sur les nom des arguments fournis aux fonctions dans la mesure
      où seul le type des arguments est nécessaire à l'identification d'une fonction.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_arg</code></em></span></dt><dd><p>
      Le type de données d'un argument de fonction, de procédure ou d'agrégat.
     </p></dd><dt><span class="term"><em class="replaceable"><code>oid_large_objet</code></em></span></dt><dd><p>
      L'OID de l'objet large.
     </p></dd><dt><span class="term"><code class="literal">PROCEDURAL</code></span></dt><dd><p>
      Qualificatif optionnel du langage, peut être omis.
     </p></dd><dt><span class="term"><em class="replaceable"><code>label</code></em></span></dt><dd><p>
      La nouvelle configuration du label de sécurité, fourni sous la forme d'une chaine littérale.
     </p></dd><dt><span class="term"><code class="literal">NULL</code></span></dt><dd><p>
      Écrire <code class="literal">NULL</code> pour supprimer le label de sécurité.
     </p></dd></dl></div></div>

## Exemples { id="id-1.9.3.171.7" }

<div class="pgContent"><p>
   L'exemple suivant montre comment le label de sécurité d'une table
   pourrait être configuré ou modifié.

   </p><pre class="programlisting">
SECURITY LABEL FOR selinux ON TABLE matable IS 'system_u:object_r:sepgsql_table_t:s0';
   </pre><p>

   Pour supprimer le label :

</p><pre class="programlisting">
SECURITY LABEL FOR selinux ON TABLE matable IS NULL;
</pre><p>
  </p></div>

## Compatibilité { id="id-1.9.3.171.8" }

<div class="pgContent"><p>
   La commande <code class="command">SECURITY LABEL</code> n'existe pas dans le standard <acronym class="acronym">SQL</acronym>.
  </p></div>

## Voir aussi { id="id-1.9.3.171.9" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sepgsql.html" title="F.40. sepgsql -- module de sécurité SELinux pour le contrôle d'accès basé sur les labels">sepgsql</a>, <code class="filename">src/test/modules/dummy_seclabel</code></span></div>
