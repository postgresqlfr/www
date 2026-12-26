<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>REASSIGN OWNED</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-prepare-transaction.html" title="PREPARE TRANSACTION" /><link rel="next" href="sql-refreshmaterializedview.html" title="REFRESH MATERIALIZED VIEW" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">REASSIGN OWNED</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-prepare-transaction.html" title="PREPARE TRANSACTION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-refreshmaterializedview.html" title="REFRESH MATERIALIZED VIEW">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">PREPARE TRANSACTION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> REFRESH MATERIALIZED VIEW</td></tr></table></div><div class="refentry" id="SQL-REASSIGN-OWNED"><div class="titlepage"></div><a id="id-1.9.3.161.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">REASSIGN OWNED</span></h2><p>REASSIGN OWNED — Modifier le propriétaire de tous les objets de la base appartenant
   à un rôle spécifique</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
REASSIGN OWNED BY { <em class="replaceable"><code>ancien_rôle</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER } [, ...]
               TO { <em class="replaceable"><code>nouveau_rôle</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
  </pre></div><div class="refsect1" id="id-1.9.3.161.5"><h2>Description</h2><p>
   <code class="command">REASSIGN OWNED</code> demande au système de changer le
   propriétaire certains objets de la base. Les objets appartenant à l'un des
   <em class="replaceable"><code>old_role</code></em> auront ensuite comme
   propriétaire <em class="replaceable"><code>new_role</code></em>.
  </p></div><div class="refsect1" id="id-1.9.3.161.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>ancien_rôle</code></em></span></dt><dd><p>
      Le nom d'un rôle. Tous les objets de la base à l'intérieur de la base
      de connexion et tous les objets partagés (bases de données, tablespaces),
      dont le rôle est propriétaire, seront la propriété de <em class="replaceable"><code>nouveau_rôle</code></em>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_rôle</code></em></span></dt><dd><p>
      Le nom du rôle qui sera le nouveau propriétaire des objets affectés.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.161.7"><h2>Notes</h2><p>
   <code class="command">REASSIGN OWNED</code> est souvent utilisé pour préparer à la
   suppression de un ou plusieurs rôles. Comme <code class="command">REASSIGN
    OWNED</code> n'affecte pas les objets des autres bases, il est généralement
   nécessaire d'exécuter cette commande
   pour chaque base contenant des objets dont le rôle à supprimer est
   propriétaire.
  </p><p>
   <code class="command">REASSIGN OWNED</code> nécessite des droits sur le rôle source
   et sur le rôle cible.
  </p><p>
   La commande <a class="link" href="sql-drop-owned.html" title="DROP OWNED"><code class="command">DROP OWNED</code></a>
   est une alternative qui
   supprime tous les objets de la base possédés par un ou plusieurs rôles.
  </p><p>
   La commande <code class="command">REASSIGN OWNED</code> ne modifie pas les droits
   donnés aux <em class="replaceable"><code>ancien_rôle</code></em> pour
   les objets dont il n'est pas propriétaire. De même, elle ne modifie pas
   les droits par défaut ajoutés avec <code class="command">ALTER DEFAULT
    PRIVILEGES</code>. Utilisez <code class="command">DROP OWNED</code> pour supprimer
   ces droits.
  </p><p>
   Voir <a class="xref" href="role-removal.html" title="22.4. Supprimer des rôles">Section 22.4</a> pour plus de détails.
  </p></div><div class="refsect1" id="id-1.9.3.161.8"><h2>Compatibilité</h2><p>
   L'instruction <code class="command">REASSIGN OWNED</code> est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.161.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-drop-owned.html" title="DROP OWNED"><span class="refentrytitle">DROP OWNED</span></a>, <a class="xref" href="sql-droprole.html" title="DROP ROLE"><span class="refentrytitle">DROP ROLE</span></a>, <a class="xref" href="sql-alterdatabase.html" title="ALTER DATABASE"><span class="refentrytitle">ALTER DATABASE</span></a></span></div></div></div></body></html>