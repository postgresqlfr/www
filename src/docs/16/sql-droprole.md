<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DROP ROLE</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-droppublication.html" title="DROP PUBLICATION" /><link rel="next" href="sql-droproutine.html" title="DROP ROUTINE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP ROLE</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droppublication.html" title="DROP PUBLICATION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droproutine.html" title="DROP ROUTINE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP PUBLICATION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP ROUTINE</td></tr></table></div><div class="refentry" id="SQL-DROPROLE"><div class="titlepage"></div><a id="id-1.9.3.126.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DROP ROLE</span></h2><p>DROP ROLE — Supprimer un rôle de base de données</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">DROP ROLE [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...]
  </pre></div><div class="refsect1" id="id-1.9.3.126.5"><h2>Description</h2><p>
   <code class="command">DROP ROLE</code> supprime le(s) rôle(s) spécifié(s).
   Seul un superutilisateur peut supprimer un rôle de superutilisateur.
   Un utilisateur doit posséder l'attribut <code class="literal">CREATEROLE</code>
   pour supprimer un rôle et avoir reçu l'option <code class="literal">ADMIN
   OPTION</code> sur ce rôle.
  </p><p>
   Un rôle ne peut pas être supprimé s'il est toujours référencé dans une base
   de données du groupe. Dans ce cas, toute tentative aboutit à l'affichage
   d'une erreur. Avant de supprimer un rôle, il est nécessaire de supprimer
   au préalable tous les objets qu'il possède (ou de modifier leur appartenance)
   et de supprimer tous les droits définis par ce rôle sur d'autres objets.
   Les commandes <a class="link" href="sql-reassign-owned.html" title="REASSIGN OWNED"><code class="command">REASSIGN
   OWNED</code></a> et <a class="link" href="sql-drop-owned.html" title="DROP OWNED"><code class="command">DROP
   OWNED</code></a> peuvent être utiles pour cela. Voir <a class="xref" href="role-removal.html" title="22.4. Supprimer des rôles">Section 22.4</a> pour plus de discussions sur ce sujet.
  </p><p>
   Néanmoins, il n'est pas nécessaire de supprimer toutes les appartenances de
   rôle impliquant ce rôle ; <code class="command">DROP ROLE</code> supprime automatiquement
   toute appartenance du rôle cible dans les autres rôles et des autres rôles dans
   le rôle cible. Les autres rôles ne sont pas supprimés ou affectés.
  </p></div><div class="refsect1" id="id-1.9.3.126.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne pas renvoyer une erreur si l'agrégat n'existe pas. Un message
      d'avertissement est affiché dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom du rôle à supprimer.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.126.7"><h2>Notes</h2><p>
   <span class="productname">PostgreSQL</span> inclut un programme
   <a class="xref" href="app-dropuser.html" title="dropuser"><span class="refentrytitle"><span class="application">dropuser</span></span></a> qui a la même
   fonctionnalité que cette commande (en fait, il appelle cette commande)
   mais qui est lancé à partir du shell.
  </p></div><div class="refsect1" id="id-1.9.3.126.8"><h2>Exemples</h2><p>
   Supprimer un rôle :
   </p><pre class="programlisting">DROP ROLE jonathan;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.126.9"><h2>Compatibilité</h2><p>
   Le standard SQL définit <code class="command">DROP ROLE</code> mais il ne permet la
   suppression que d'un seul rôle à la fois et il spécifie d'autres droits
   obligatoires que ceux utilisés par <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.126.10"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createrole.html" title="CREATE ROLE"><span class="refentrytitle">CREATE ROLE</span></a>, <a class="xref" href="sql-alterrole.html" title="ALTER ROLE"><span class="refentrytitle">ALTER ROLE</span></a>, <a class="xref" href="sql-set-role.html" title="SET ROLE"><span class="refentrytitle">SET ROLE</span></a></span></div></div></div></body></html>