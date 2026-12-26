<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER OPERATOR CLASS</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-alteroperator.html" title="ALTER OPERATOR" /><link rel="next" href="sql-alteropfamily.html" title="ALTER OPERATOR FAMILY" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER OPERATOR CLASS</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alteroperator.html" title="ALTER OPERATOR">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-alteropfamily.html" title="ALTER OPERATOR FAMILY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER OPERATOR </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER OPERATOR FAMILY</td></tr></table></div><div class="refentry" id="SQL-ALTEROPCLASS"><div class="titlepage"></div><a id="id-1.9.3.21.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER OPERATOR CLASS</span></h2><p>ALTER OPERATOR CLASS — Modifier la définition d'une classe d'opérateurs</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">ALTER OPERATOR CLASS <em class="replaceable"><code>nom</code></em> USING <em class="replaceable"><code>méthode_indexage</code></em>
    RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>

ALTER OPERATOR CLASS <em class="replaceable"><code>nom</code></em> USING <em class="replaceable"><code>méthode_indexage</code></em>
    OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }

ALTER OPERATOR CLASS <em class="replaceable"><code>nom</code></em> USING <em class="replaceable"><code>méthode_indexage</code></em>
    SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em></pre></div><div class="refsect1" id="id-1.9.3.21.5"><h2>Description</h2><p>
   <code class="command">ALTER OPERATOR CLASS</code> modifie la définition d'une classe
   d'opérateur.
  </p><p>
   Seul le propriétaire de la classe d'opérateurs peut utiliser <code class="command">ALTER
   OPERATOR CLASS</code>.
   Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma de la classe
   d'opérateur.
   Ces restrictions assurent que la modification du propriétaire
   produise le même effet que celui obtenu par la suppression et la re-création
   de la classe d'opérateurs ; néanmoins, un superutilisateur peut modifier
   le propriétaire de n'importe quelle classe d'opérateurs.
  </p></div><div class="refsect1" id="id-1.9.3.21.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom d'une classe d'opérateurs.
     </p></dd><dt><span class="term"><em class="replaceable"><code>méthode_indexage</code></em></span></dt><dd><p>
      Le nom de la méthode d'indexage à laquelle associer la classe d'opérateurs.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la classe d'opérateurs.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire de la classe d'opérateurs.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nouveau schéma de la classe d'opérateurs.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.21.7"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">ALTER OPERATOR CLASS</code> dans le
   standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.21.8"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createopclass.html" title="CREATE OPERATOR CLASS"><span class="refentrytitle">CREATE OPERATOR CLASS</span></a>, <a class="xref" href="sql-dropopclass.html" title="DROP OPERATOR CLASS"><span class="refentrytitle">DROP OPERATOR CLASS</span></a>, <a class="xref" href="sql-alteropfamily.html" title="ALTER OPERATOR FAMILY"><span class="refentrytitle">ALTER OPERATOR FAMILY</span></a></span></div></div></div></body></html>