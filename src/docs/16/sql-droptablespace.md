<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DROP TABLESPACE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-droptable.html" title="DROP TABLE" /><link rel="next" href="sql-droptsconfig.html" title="DROP TEXT SEARCH CONFIGURATION" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP TABLESPACE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droptable.html" title="DROP TABLE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droptsconfig.html" title="DROP TEXT SEARCH CONFIGURATION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP TABLE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP TEXT SEARCH CONFIGURATION</td></tr></table></div><div class="refentry" id="SQL-DROPTABLESPACE"><div class="titlepage"></div><a id="id-1.9.3.135.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DROP TABLESPACE</span></h2><p>DROP TABLESPACE — Supprimer un tablespace</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">DROP TABLESPACE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.135.5"><h2>Description</h2><p>
   <code class="command">DROP TABLESPACE</code> supprime un tablespace du système.
  </p><p>
   Un tablespace ne peut être supprimé que par son propriétaire ou par
   un superutilisateur. Le tablespace doit être vide de tout objet de
   base de données avant sa suppression.
   Même si le tablespace ne contient plus d'objets de la base de données
   courante, il est possible que des objets d'autres bases de données
   l'utilisent. De plus, si le tablespace se trouve parmi les tablespaces du
   paramètre <a class="xref" href="runtime-config-client.html#GUC-TEMP-TABLESPACES">temp_tablespaces</a> d'une session active, la
   commande <code class="command">DROP</code> pourrait échouer à cause de fichiers
   temporaires stockés dans le tablespace.
  </p></div><div class="refsect1" id="id-1.9.3.135.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du tablespace.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.135.7"><h2>Notes</h2><p>
   <code class="command">DROP TABLESPACE</code> ne peut pas être exécuté à l'intérieur
   d'un bloc de transactions.
  </p></div><div class="refsect1" id="id-1.9.3.135.8"><h2>Exemples</h2><p>
   Supprimer le tablespace <code class="literal">mes_affaires</code> :
   </p><pre class="programlisting">DROP TABLESPACE mes_affaires;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.135.9"><h2>Compatibilité</h2><p>
   <code class="command">DROP TABLESPACE</code> est une extension <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.135.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createtablespace.html" title="CREATE TABLESPACE"><span class="refentrytitle">CREATE TABLESPACE</span></a>, <a class="xref" href="sql-altertablespace.html" title="ALTER TABLESPACE"><span class="refentrytitle">ALTER TABLESPACE</span></a></span></div></div></div></body></html>