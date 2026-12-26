<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER LARGE OBJECT</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-alterlanguage.html" title="ALTER LANGUAGE" /><link rel="next" href="sql-altermaterializedview.html" title="ALTER MATERIALIZED VIEW" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER LARGE OBJECT</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterlanguage.html" title="ALTER LANGUAGE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altermaterializedview.html" title="ALTER MATERIALIZED VIEW">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER LANGUAGE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER MATERIALIZED VIEW</td></tr></table></div><div class="refentry" id="SQL-ALTERLARGEOBJECT"><div class="titlepage"></div><a id="id-1.9.3.18.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER LARGE OBJECT</span></h2><p>ALTER LARGE OBJECT — Modifier la définition d'un Large Object</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
ALTER LARGE OBJECT <em class="replaceable"><code>oid_large_object</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
  </pre></div><div class="refsect1" id="id-1.9.3.18.5"><h2>Description</h2><p>
   <code class="command">ALTER LARGE OBJECT</code> modifie la définition d'un Large
   Object.
  </p><p>
   Le Large Object doit vous appartenir pour utiliser <code class="command">ALTER LARGE
   OBJECT</code>.
   Pour modifier le propriétaire, vous devez aussi être capable d'utiliser
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire.
   (Néanmoins, un
   superutilisateur peut modifier tout Large Object.) Actuellement, la seule
   fonctionnalité de cette instruction est le changement du propriétaire, donc
   ces deux restrictions s'appliquent toujours.
  </p></div><div class="refsect1" id="id-1.9.3.18.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>oid_large_object</code></em></span></dt><dd><p>
      OID d'un Large Object à modifier
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_propriétaire</code></em></span></dt><dd><p>
      Le nouveau propriétaire du Large Object
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.18.7"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">ALTER LARGE OBJECT</code> dans le
   standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.18.8"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="largeobjects.html" title="Chapitre 35. Large Objects">Chapitre 35</a></span></div></div></div></body></html>