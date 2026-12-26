<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DROP PROCEDURE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-droppolicy.html" title="DROP POLICY" /><link rel="next" href="sql-droppublication.html" title="DROP PUBLICATION" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP PROCEDURE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droppolicy.html" title="DROP POLICY">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droppublication.html" title="DROP PUBLICATION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP POLICY </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP PUBLICATION</td></tr></table></div><div class="refentry" id="SQL-DROPPROCEDURE"><div class="titlepage"></div><a id="id-1.9.3.124.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DROP PROCEDURE</span></h2><p>DROP PROCEDURE — supprimer une procédure</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
DROP PROCEDURE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ ( [ [ <em class="replaceable"><code>mode_argument</code></em> ] [ <em class="replaceable"><code>nom_argument</code></em> ] <em class="replaceable"><code>type_argument</code></em> [, ...] ] ) ] [, ...]
    [ CASCADE | RESTRICT ]
  </pre></div><div class="refsect1" id="id-1.9.3.124.5"><h2>Description</h2><p>
   <code class="command">DROP PROCEDURE</code> supprime la définition d'une procédure
   existante ou de plusieurs. Pour exécuter cette commande, l'utilisateur doit être le
   propriétaire des procédures. Les types des arguments des procédures
   doivent être spécifiés, car plusieurs procédures différentes peuvent
   coexister avec le même nom et des listes d'arguments différentes.
  </p></div><div class="refsect1" id="id-1.9.3.124.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne génère pas d'erreur si la procédure n'existe pas. Une notification
      est fournie dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'une procédure existante (éventuellement qualifié par le schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>mode_argument</code></em></span></dt><dd><p>
      Le mode d'un argument : <code class="literal">IN</code>, <code class="literal">OUT</code>,
      <code class="literal">INOUT</code> ou <code class="literal">VARIADIC</code>.
      Si non précisé, le défaut est <code class="literal">IN</code> (mais voir ci-dessous).
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_arg</code></em></span></dt><dd><p>
      Le nom d'un argument.
      Notez que <code class="command">DROP PROCEDURE</code> ne fait pas vraiment
      attention aux noms des arguments, puisqu'il n'a besoin que des types
      des arguments pour déterminer la procédure.
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_argument</code></em></span></dt><dd><p>
      Les types de données des arguments de la procédure (éventuellement
      qualifiés par le schéma), s'il y en a.
      Voir ci-dessous pour les détails.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets qui dépendent de la
      procédure, puis à leur tour tous les objets qui dépendent de ces objets.
      (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse de supprimer une procédure si un objet en dépend.
      C'est le comportement par défaut.
     </p></dd></dl></div></div><div class="refsect1" id="SQL-DROPPROCEDURE-NOTES"><h2>Notes</h2><p>
   S'il n'existe qu'une seule procédure de ce nom, la liste d'arguments est
   omise. Omettez aussi les parenthèses dans ce cas.
  </p><p>
   Dans <span class="productname">PostgreSQL</span>, il est suffisant de lister les
   arguments enentrée(en incluant arguments <code class="literal">INOUT</code>) parce
   qu'il n'est pas autorisé que deux routines qui partagent le même nom aient
   la même liste d'arguments en entrée. De plus, la commande
   <code class="command">DROP</code> ne vérifiera pas que vous avez écrit les arguments
   <code class="literal">OUT</code> correctement ; donc tout argument
   explicitement marqué <code class="literal">OUT</code> n'est que du bruit. Les
   indiquer est recommandé par cohérence avec la commande
   <code class="command">CREATE</code>.
  </p><p>
   Par compatibilité avec le standard SQL, il est aussi autorisé d'écrire tous
   les types de données des arguments (en incluant les arguments
   <code class="literal">OUT</code>) sans marqueurs <em class="replaceable"><code>argmode</code></em>. Quand c'est fait, les types des
   arguments <code class="literal">OUT</code> de la procédure
   <span class="emphasis"><em>seront</em></span> vérifiés avec lacommande. Cette provision crée
   une ambiguité, dans le fait que, quand la liste d'arguments ne contient
   aucun marqueurs <em class="replaceable"><code>argmode</code></em>, il
   n'est pas clair de savoir quel règle suivre. La commande
   <code class="command">DROP</code> tentera une recherche dans les deux sens et
   renverra une erreur si deux procédures différentes sont trouvées. Pour
   éviter le risque d'une telle ambiguité, il est recommandé d'écrire des
   marqueurs <code class="literal">IN</code> explicitement plutôt que de les laisser
   par défaut, forçant l'utilisation de l'interprétation traditionnelle de
   <span class="productname">PostgreSQL</span>.
  </p><p>
   Les règles de recherche sont aussi utilisées par d'autres commandes qui
   agissent sur les procédures existantes, par exemple <code class="command">ALTER
   PROCEDURE</code> et <code class="command">COMMENT ON PROCEDURE</code>.
  </p></div><div class="refsect1" id="SQL-DROPPROCEDURE-EXAMPLES"><h2>Exemples</h2><p>
   S'il n'existe qu'une seule procédure <code class="literal">do_db_maintenance</code>,
   cette commande est suffisante pour la supprimer :
</p><pre class="programlisting">
DROP PROCEDURE do_db_maintenance;
</pre><p>
  </p><p>
   Étant donné cette définition de procédure :
</p><pre class="programlisting">
CREATE PROCEDURE do_db_maintenance(IN target_schema text, OUT results text) ...
</pre><p>
   n'importe laquelle de ces commandes pourrait la supprimer :
</p><pre class="programlisting">
DROP PROCEDURE do_db_maintenance();
DROP PROCEDURE do_db_maintenance(IN target_schema text, OUT results text);
DROP PROCEDURE do_db_maintenance(IN text, OUT text);
DROP PROCEDURE do_db_maintenance(IN text);
DROP PROCEDURE do_db_maintenance(text);
DROP PROCEDURE do_db_maintenance(text, text);  -- potentially ambiguous
</pre><p>
   Néanmoins, le dernier exemple serait ambigu s'il existait aussi, disons :
</p><pre class="programlisting">
CREATE PROCEDURE do_db_maintenance(IN target_schema text, IN options text) ...
</pre><p>
  </p></div><div class="refsect1" id="SQL-DROPPROCEDURE-COMPATIBILITY"><h2>Compatibilité</h2><p>
   Cette commande se conforme au standard SQL, avec les extensions
   <span class="productname">PostgreSQL</span> suivantes :
   </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>Le standard n'autorise qu'une seule procédure supprimée par commande.
     </p></li><li class="listitem"><p>L'option <code class="literal">IF EXISTS</code> est une extension.</p></li><li class="listitem"><p>
      La capacité de spécifier les modes et noms des arguments est une
      extension, et les règles de recherche diffèrent lorsque les modes sont
      fournis.
     </p></li></ul></div><p>
  </p></div><div class="refsect1" id="id-1.9.3.124.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createprocedure.html" title="CREATE PROCEDURE"><span class="refentrytitle">CREATE PROCEDURE</span></a>, <a class="xref" href="sql-alterprocedure.html" title="ALTER PROCEDURE"><span class="refentrytitle">ALTER PROCEDURE</span></a>, <a class="xref" href="sql-dropfunction.html" title="DROP FUNCTION"><span class="refentrytitle">DROP FUNCTION</span></a>, <a class="xref" href="sql-droproutine.html" title="DROP ROUTINE"><span class="refentrytitle">DROP ROUTINE</span></a></span></div></div></div></body></html>