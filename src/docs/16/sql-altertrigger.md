<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER TRIGGER</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-altertstemplate.html" title="ALTER TEXT SEARCH TEMPLATE" /><link rel="next" href="sql-altertype.html" title="ALTER TYPE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER TRIGGER</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-altertstemplate.html" title="ALTER TEXT SEARCH TEMPLATE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altertype.html" title="ALTER TYPE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER TEXT SEARCH TEMPLATE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER TYPE</td></tr></table></div><div class="refentry" id="SQL-ALTERTRIGGER"><div class="titlepage"></div><a id="id-1.9.3.41.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER TRIGGER</span></h2><p>ALTER TRIGGER — Modifier la définition d'un trigger</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">ALTER TRIGGER <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>nom_table</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER TRIGGER <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>nom_table</code></em> [ NO ] DEPENDS ON EXTENSION <em class="replaceable"><code>nom_extension</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.41.5"><h2>Description</h2><p>
   <code class="command">ALTER TRIGGER</code> modifie les propriétés d'un trigger.
  </p><p>
   La clause <code class="literal">RENAME</code> renomme le trigger sans en changer la
   définition. Si la table du trigger est une table partitionnée, alors les
   triggers clones correspondants dans les partitions sont aussi renommés.
  </p><p>
   La clause <code class="literal">DEPENDS ON EXTENSION</code> marque le trigger comme
   dépendance de l'extension, pour qu'en cas de suppression de l'extension, le
   trigger soit lui-aussi supprimé automatiquement.
  </p><p>
   Seul le propriétaire de la table sur laquelle le trigger agit peut modifier
   ses propriétés.
  </p></div><div class="refsect1" id="id-1.9.3.41.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du trigger à modifier.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      La table sur laquelle le trigger agit.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom du trigger.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_extension</code></em></span></dt><dd><p>
      Le nom de l'extension dont le trigger dépend (ou dont le trigger ne
      dépend plus si le mot-clé <code class="literal">NO</code> est ajouté). Un trigger
      dépendant d'une extension est automatiquement supprimé quand l'extension
      est supprimée.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.41.7"><h2>Notes</h2><p>
   La possibilité d'activer ou de désactiver temporairement un trigger est
   offerte par <a class="link" href="sql-altertable.html" title="ALTER TABLE"><code class="command">ALTER
   TABLE</code></a>, et non par <code class="command">ALTER TRIGGER</code> qui ne
   permet pas d'agir sur tous les triggers d'une table en une seule opération.
  </p></div><div class="refsect1" id="id-1.9.3.41.8"><h2>Exemples</h2><p>
   Renommer un trigger :
   </p><pre class="programlisting">ALTER TRIGGER emp_stamp ON emp RENAME TO emp_track_chgs;
   </pre><p>
  </p><p>
   Pour marquer un trigger comme dépendant d'une extension :
   </p><pre class="programlisting">
ALTER TRIGGER emp_stamp ON emp DEPENDS ON EXTENSION emplib;
   </pre></div><div class="refsect1" id="id-1.9.3.41.9"><h2>Compatibilité</h2><p>
   <code class="command">ALTER TRIGGER</code> est une extension
   <span class="productname">PostgreSQL</span> au standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.41.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-altertable.html" title="ALTER TABLE"><span class="refentrytitle">ALTER TABLE</span></a></span></div></div></div></body></html>