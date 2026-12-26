<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER TABLESPACE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-altertable.html" title="ALTER TABLE" /><link rel="next" href="sql-altertsconfig.html" title="ALTER TEXT SEARCH CONFIGURATION" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER TABLESPACE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-altertable.html" title="ALTER TABLE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altertsconfig.html" title="ALTER TEXT SEARCH CONFIGURATION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER TABLE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER TEXT SEARCH CONFIGURATION</td></tr></table></div><div class="refentry" id="SQL-ALTERTABLESPACE"><div class="titlepage"></div><a id="id-1.9.3.36.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER TABLESPACE</span></h2><p>ALTER TABLESPACE — Modifier la définition d'un tablespace</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">ALTER TABLESPACE <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER TABLESPACE <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER TABLESPACE <em class="replaceable"><code>nom</code></em> SET ( <em class="replaceable"><code>option_tablespace</code></em> = <em class="replaceable"><code>valeur</code></em> [, ... ] )
ALTER TABLESPACE <em class="replaceable"><code>nom</code></em> RESET ( <em class="replaceable"><code>option_tablespace</code></em> [, ... ] )
  </pre></div><div class="refsect1" id="id-1.9.3.36.5"><h2>Description</h2><p>
   <code class="command">ALTER TABLESPACE</code> modifie la définition d'un tablespace.
  </p><p>
   Seul le propriétaire du tablespace peut changer la définition d'un
   tablespace. Pour modifier le propriétaire, vous devez être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire (les
   superutilisateurs ont automatiquement tous ces droits).
  </p></div><div class="refsect1" id="id-1.9.3.36.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du tablespace.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>

      Le nouveau nom du tablespace. Le nouveau nom ne peut pas débuter par
      <code class="literal">pg_</code> car ces noms sont réservés aux tablespaces
      système.

     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire du tablespace.
     </p></dd><dt><span class="term"><em class="replaceable"><code>option_tablespace</code></em></span></dt><dd><p>
      Un paramètre du tablespace à configurer ou réinitialiser. Actuellement,
      les seuls paramètres disponibles sont <code class="varname">seq_page_cost</code>
      <code class="varname">random_page_cost</code>,
      <code class="varname">effective_io_concurrency</code> et
      <code class="varname">maintenance_io_concurrency</code>. Configurer une valeur pour
      un tablespace particulier surchargera l'estimation habituelle du
      planificateur pour le coût de lecture de pages pour les tables du
      tablespace, et le comportement de lecture en avance de l'exécuteur, comme
      indiqué par les paramètres de configuration du même nom (voir <a class="xref" href="runtime-config-query.html#GUC-SEQ-PAGE-COST">seq_page_cost</a>, <a class="xref" href="runtime-config-query.html#GUC-RANDOM-PAGE-COST">random_page_cost</a>,
      <a class="xref" href="runtime-config-resource.html#GUC-EFFECTIVE-IO-CONCURRENCY">effective_io_concurrency</a>, <a class="xref" href="runtime-config-resource.html#GUC-MAINTENANCE-IO-CONCURRENCY">maintenance_io_concurrency</a>). Ceci peut être utile si un
      tablespace se trouve sur un disque qui est plus rapide ou plus lent du
      reste du système d'entrées/sorties.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.36.7"><h2>Exemples</h2><p>
   Renommer le tablespace <code class="literal">espace_index</code> en
   <code class="literal">raid_rapide</code> :
   </p><pre class="programlisting">ALTER TABLESPACE espace_index RENAME TO raid_rapide;
   </pre><p>
  </p><p>
   Modifier le propriétaire du tablespace
   <code class="literal">espace_index</code> :
   </p><pre class="programlisting">ALTER TABLESPACE espace_index OWNER TO mary;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.36.8"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">ALTER TABLESPACE</code> dans le
   standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.36.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createtablespace.html" title="CREATE TABLESPACE"><span class="refentrytitle">CREATE TABLESPACE</span></a>, <a class="xref" href="sql-droptablespace.html" title="DROP TABLESPACE"><span class="refentrytitle">DROP TABLESPACE</span></a></span></div></div></div></body></html>