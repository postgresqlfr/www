<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER PROCEDURE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-alterpolicy.html" title="ALTER POLICY" /><link rel="next" href="sql-alterpublication.html" title="ALTER PUBLICATION" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER PROCEDURE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterpolicy.html" title="ALTER POLICY">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alterpublication.html" title="ALTER PUBLICATION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER POLICY </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER PUBLICATION</td></tr></table></div><div class="refentry" id="SQL-ALTERPROCEDURE"><div class="titlepage"></div><a id="id-1.9.3.24.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER PROCEDURE</span></h2><p>ALTER PROCEDURE — Modifier la définition d'une procédure</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
ALTER PROCEDURE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    <em class="replaceable"><code>action</code></em> [ ... ] [ RESTRICT ]

ALTER PROCEDURE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>

ALTER PROCEDURE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }

ALTER PROCEDURE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>

ALTER PROCEDURE <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_arg</code></em> ] [ <em class="replaceable"><code>nom_arg</code></em> ] <em class="replaceable"><code>type_arg</code></em> [, ...] ] ) ]
    [ NO ] DEPENDS ON EXTENSION <em class="replaceable"><code>nom_extension</code></em>

<span class="phrase">où <em class="replaceable"><code>action</code></em> fait partie
de :</span>

    [ EXTERNAL ] SECURITY INVOKER | [ EXTERNAL ] SECURITY DEFINER
    SET <em class="replaceable"><code>paramètre_de_configuration</code></em> { TO | = } { <em class="replaceable"><code>valeur</code></em> | DEFAULT }
    SET <em class="replaceable"><code>paramètre_de_configuration</code></em> FROM CURRENT
    RESET <em class="replaceable"><code>paramètre_de_configuration</code></em>
    RESET ALL
  </pre></div><div class="refsect1" id="id-1.9.3.24.5"><h2>Description</h2><p>
   <code class="command">ALTER PROCEDURE</code> modifie la définition d'une procédure.
  </p><p>
   Seul le propriétaire de la procédure peut utiliser <code class="command">ALTER
   PROCEDURE</code>.  Le droit <code class="literal">CREATE</code> sur le nouveau
   schéma est requis pour pouvoir changer le schéma de la procédure.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma de la procédure.
   Ces restrictions
   assurent que la modification du propriétaire n'a pas d'effets autres que ceux
   obtenus par la suppression et la re-création de la procédure ;
   toutefois, un superutilisateur peut modifier le propriétaire de n'importe
   quelle procédure.
  </p></div><div class="refsect1" id="id-1.9.3.24.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'une procédure existante (éventuellement qualifié par le schéma).
      Si aucune liste d'arguments n'est spécifiée, le nom doit être unique dans
      son schéma.
     </p></dd><dt><span class="term"><em class="replaceable"><code>mode_arg</code></em></span></dt><dd><p>
      Le mode d'un argument : <code class="literal">IN</code>,
      <code class="literal">OUT</code>, <code class="literal">INOUT</code> ou
      <code class="literal">VARIADIC</code>. Si non précisé, le défaut est
      <code class="literal">IN</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_arg</code></em></span></dt><dd><p>
      Le nom d'un argument. Notez que <code class="command">ALTER PROCEDURE</code> ne
      fait pas vraiment attention aux noms des arguments, puisqu'il n'a besoin
      que des types des arguments pour déterminer la procédure.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_arg</code></em></span></dt><dd><p>
      Les types de données des arguments de la procédure (éventuellement
      qualifiés par le schéma), s'il y en a. Voir <a class="xref" href="sql-dropprocedure.html" title="DROP PROCEDURE"><span class="refentrytitle">DROP PROCEDURE</span></a> pour les détails sur comment la procédure
      est recherchée en utilisant les types de données des arguments.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la procédure.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire de la procédure. Si cette procédure est marquée
      <code class="literal">SECURITY DEFINER</code>, elle s'exécute par la suite sous
      cette identité.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schema</code></em></span></dt><dd><p>
      Le nouveau schéma de la procédure.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_extension</code></em></span></dt><dd><p>
      Cette forme marque la procédure comme dépendante de l'extension, ou comme
      indépendante de l'extension si <code class="literal">NO</code> est ajoutée.  Une
      procédure marquée comme dépendante d'une extension est supprimée quand
      l'extension est supprimée même si la cascade n'est pas explicitement
      demandée. Une procédure peut dépendre de plusieurs extensions, et ne sera
      supprimée que quand une de ces extensions est supprimée.
     </p></dd><dt><span class="term"><code class="literal">[<span class="optional"> EXTERNAL </span>] SECURITY INVOKER</code><br /></span><span class="term"><code class="literal">[<span class="optional"> EXTERNAL </span>] SECURITY DEFINER</code></span></dt><dd><p>
      Précise si la procédure doit être appelée avec les droits de l'utilisateur
      qui l'a créée. Le mot clé <code class="literal">EXTERNAL</code>, ignoré, existe
      pour des raisons de compatibilité SQL. Voir <a class="xref" href="sql-createprocedure.html" title="CREATE PROCEDURE"><span class="refentrytitle">CREATE PROCEDURE</span></a> pour plus d'informations.
     </p></dd><dt><span class="term"><em class="replaceable"><code>paramètre_de_configuration</code></em><br /></span><span class="term"><em class="replaceable"><code>valeur</code></em></span></dt><dd><p>
      Ajoute ou modifie l'initialisation d'un paramètre de configuration lorsque
      la procédure est appelée. Si <em class="replaceable"><code>valeur</code></em> est
      <code class="literal">DEFAULT</code> ou, de façon équivalente, si
      <code class="literal">RESET</code> est utilisé, le paramètre local de la procédure
      est supprimé pour que la procédure s'exécute avec la valeur par défaut du
      paramètre. Utiliser <code class="literal">RESET ALL</code> supprime toutes les
      valeurs spécifiques des paramètres pour cette procédure. <code class="literal">SET
      FROM CURRENT</code> sauvegarde la valeur actuelle du paramètre quand
      <code class="command">ALTER PROCEDURE</code> est exécuté comme valeur à appliquer
      lors de l'exécution de la procédure.
     </p><p>
      Voir <a class="xref" href="sql-set.html" title="SET"><span class="refentrytitle">SET</span></a> et <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a> pour
      plus d'informations sur les noms des paramètres et les valeurs autorisés.
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Ignoré, présent pour des raisons de conformité avec le standard SQL.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.24.7"><h2>Exemples</h2><p>
   Renommer la procédure <code class="literal">insert_data</code> ayant deux arguments de
   type <code class="type">integer</code> vers <code class="literal">insert_record</code> :
   </p><pre class="programlisting">
ALTER PROCEDURE insert_data(integer, integer) RENAME TO insert_record;
   </pre><p>
  </p><p>
   Changer le propriétaire de la procédure <code class="literal">insert_data</code> ayant
   deux arguments de type <code class="type">integer</code> vers
   <code class="literal">joe</code> :
   </p><pre class="programlisting">
ALTER PROCEDURE insert_data(integer, integer) OWNER TO joe;
   </pre><p>
  </p><p>
   Changer le schéma de la procédure <code class="literal">insert_data</code> ayant deux
   arguments de type <code class="type">integer</code> par
   <code class="literal">accounting</code> :
   </p><pre class="programlisting">
ALTER PROCEDURE insert_data(integer, integer) SET SCHEMA accounting;
   </pre><p>
  </p><p>
   Marquer la procédure <code class="literal">insert_data(integer, integer)</code> comme
   dépendante de l'extension <code class="literal">myext</code> :
   </p><pre class="programlisting">
ALTER PROCEDURE insert_data(integer, integer) DEPENDS ON EXTENSION myext;
   </pre><p>
  </p><p>
   Pour ajuster automatiquement le chemin de recherche des schémas pour une
   procédure :
   </p><pre class="programlisting">
ALTER PROCEDURE check_password(text) SET search_path = admin, pg_temp;
   </pre><p>
  </p><p>
   Pour désactiver le paramètre <code class="varname">search_path</code> d'une
   procédure :
   </p><pre class="programlisting">
ALTER PROCEDURE check_password(text) RESET search_path;
   </pre><p>
   La procédure s'exécutera maintenant avec la valeur de la session pour cette
   variable.
  </p></div><div class="refsect1" id="id-1.9.3.24.8"><h2>Compatibilité</h2><p>
   La compatibilité de cette instruction avec l'instruction <code class="command">ALTER
   PROCEDURE</code> du standard SQL est partielle. Le standard autorise la
   modification d'un plus grand nombre de propriétés d'une procédure mais ne
   laisse pas la possibilité de renommer une procédure, de placer l'option
   <code class="literal">SECURITY DEFINER</code> sur la procédure, d'y attacher des
   valeurs de paramètres ou d'en modifier le propriétaire, le schéma ou la
   volatilité. Le standard requiert le mot clé
   <code class="literal">RESTRICT</code> ; il est optionnel avec
   <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.24.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createprocedure.html" title="CREATE PROCEDURE"><span class="refentrytitle">CREATE PROCEDURE</span></a>, <a class="xref" href="sql-dropprocedure.html" title="DROP PROCEDURE"><span class="refentrytitle">DROP PROCEDURE</span></a>, <a class="xref" href="sql-alterfunction.html" title="ALTER FUNCTION"><span class="refentrytitle">ALTER FUNCTION</span></a>, <a class="xref" href="sql-alterroutine.html" title="ALTER ROUTINE"><span class="refentrytitle">ALTER ROUTINE</span></a></span></div></div></div></body></html>