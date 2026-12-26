<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DROP POLICY</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-drop-owned.html" title="DROP OWNED" /><link rel="next" href="sql-dropprocedure.html" title="DROP PROCEDURE" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP POLICY</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-drop-owned.html" title="DROP OWNED">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-dropprocedure.html" title="DROP PROCEDURE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP OWNED </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP PROCEDURE</td></tr></table></div><div class="refentry" id="SQL-DROPPOLICY"><div class="titlepage"></div><a id="id-1.9.3.123.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DROP POLICY</span></h2><p>DROP POLICY — supprimer une politique de sécurité définie pour une
   table</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
DROP POLICY [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> ON <em class="replaceable"><code>nom_table</code></em> [ CASCADE | RESTRICT ]
  </pre></div><div class="refsect1" id="id-1.9.3.123.5"><h2>Description</h2><p>
   <code class="command">DROP POLICY</code> supprime la politique de sécurité de la table
   spécifiée.
   Notez bien, si la dernière politique est supprimée pour une table et
   que le niveau de sécurité est toujours activé, alors la politique par défaut
   (tout empêcher) est appliquée : plus aucune ligne n'est accessible ou
   modifiable.
   La commande <code class="literal">ALTER TABLE ... DISABLE ROW LEVEL SECURITY
   </code> peut être utilisée pour désactiver la politique
   de sécurité pour une table, indépendamment du fait que des
   politiques existent ou pas pour cette table.
  </p></div><div class="refsect1" id="id-1.9.3.123.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Permet de ne pas générer d'erreur si la politique n'existe pas alors
      que l'on tente de la supprimer. Une notification est simplement
      renvoyée dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Nom de la politique à supprimer.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_table</code></em></span></dt><dd><p>
      Nom de la table (éventuellement qualifiée par le schéma) de la
      table pour laquelle la politique est définie.
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code><br /></span><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Ces mots clés n'ont pas d'effet car il n'y a pas de dépendances sur les
      politiques de sécurité.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.123.7"><h2>Exemples</h2><p>
   Suppression d'une politique nommée <code class="literal">p1</code> d'une table
   nommée <code class="literal">ma_table</code> :

   </p><pre class="programlisting">
DROP POLICY p1 ON ma_table;
   </pre><p>
  </p></div><div class="refsect1" id="id-1.9.3.123.8"><h2>Compatibilité</h2><p>
   <code class="command">DROP POLICY</code> est une extension <span class="productname">
    PostgreSQL</span>.
  </p></div><div class="refsect1" id="id-1.9.3.123.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createpolicy.html" title="CREATE POLICY"><span class="refentrytitle">CREATE POLICY</span></a>, <a class="xref" href="sql-alterpolicy.html" title="ALTER POLICY"><span class="refentrytitle">ALTER POLICY</span></a></span></div></div></div></body></html>