<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DROP SERVER</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-dropsequence.html" title="DROP SEQUENCE" /><link rel="next" href="sql-dropstatistics.html" title="DROP STATISTICS" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP SERVER</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-dropsequence.html" title="DROP SEQUENCE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropstatistics.html" title="DROP STATISTICS">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP SEQUENCE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP STATISTICS</td></tr></table></div><div class="refentry" id="SQL-DROPSERVER"><div class="titlepage"></div><a id="id-1.9.3.131.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DROP SERVER</span></h2><p>DROP SERVER — Supprimer un descripteur de serveur distant</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
DROP SERVER [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [, ...] [ CASCADE | RESTRICT ]
  </pre></div><div class="refsect1" id="id-1.9.3.131.5"><h2>Description</h2><p>
   <code class="command">DROP SERVER</code> supprime un descripteur de serveur distant
   existant. Pour exécuter cette commande, l'utilisateur courant doit être le
   propriétaire du serveur.
  </p></div><div class="refsect1" id="id-1.9.3.131.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne génère pas d'erreur si le serveur n'existe pas. Un avertissement est
      émis dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Nom d'un serveur existant.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets dépendant du serveur (tels que les
      correspondances d'utilisateur), ainsi que tous les objets dépendants de
      ces objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse de supprimer le serveur si des objets en dépendent. C'est le cas
      par défaut.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.131.7"><h2>Exemples</h2><p>
   Supprimer un serveur <code class="literal">truc</code> s'il existe :
   </p><pre class="programlisting">
DROP SERVER IF EXISTS truc;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.131.8"><h2>Compatibilité</h2><p>
   <code class="command">DROP SERVER</code> est conforme à la norme ISO/IEC 9075-9
   (SQL/MED). La clause <code class="literal">IF EXISTS</code> est une extension
   <span class="productname">PostgreSQL</span> .
  </p></div><div class="refsect1" id="id-1.9.3.131.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createserver.html" title="CREATE SERVER"><span class="refentrytitle">CREATE SERVER</span></a>, <a class="xref" href="sql-alterserver.html" title="ALTER SERVER"><span class="refentrytitle">ALTER SERVER</span></a></span></div></div></div></body></html>