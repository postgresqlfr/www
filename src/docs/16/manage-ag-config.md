<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>23.4. Configuration d'une base de données</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="manage-ag-templatedbs.html" title="23.3. Bases de données modèles" /><link rel="next" href="manage-ag-dropdb.html" title="23.5. Détruire une base de données" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="managing-databases.html">Administration des bases de données</a></span> » <span class="breadcrumb-node">Configuration d'une base de données</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="manage-ag-templatedbs.html" title="23.3. Bases de données modèles">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="managing-databases.html" title="Chapitre 23. Administration des bases de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="manage-ag-dropdb.html" title="23.5. Détruire une base de données">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">23.3. Bases de données modèles </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 23.5. Détruire une base de données</td></tr></table></div><div class="sect1" id="MANAGE-AG-CONFIG"><div class="titlepage"><div><div><h2 class="title" style="clear: both">23.4. Configuration d'une base de données <a href="#MANAGE-AG-CONFIG" class="id_link">#</a></h2></div></div></div><p>
   Comme il est dit dans le <a class="xref" href="runtime-config.html" title="Chapitre 20. Configuration du serveur">Chapitre 20</a>, le serveur
   <span class="productname">PostgreSQL</span> offre un grand nombre de variables de
   configuration à chaud. Vous pouvez spécifier des valeurs par défaut,
   valables pour une base de données particulière, pour nombre de ces
   variables.
  </p><p>
   Par exemple, si pour une raison quelconque vous voulez désactiver
   l'optimiseur <acronym class="acronym">GEQO</acronym> pour une base de données particulière,
   vous n'avez pas besoin de le désactiver pour toutes les bases de données ou
   de faire en sorte que tout client se connectant exécute la commande
   <code class="literal">SET geqo TO off;</code>. Pour appliquer ce réglage par défaut à
   la base de données en question, vous pouvez exécuter la commande :
   </p><pre class="programlisting">ALTER DATABASE ma_base SET geqo TO off;</pre><p>
   Cela sauvegarde le réglage (mais ne l'applique pas immédiatement). Lors des
   connexions ultérieures à cette base de données, tout se passe comme si la
   commande <code class="literal">SET geqo TO off</code> est exécutée juste avant de
   commencer la session. Notez que les utilisateurs peuvent cependant modifier
   ce réglage pendant la session ; il s'agit seulement d'un réglage par
   défaut. Pour annuler un tel réglage par défaut, utilisez <code class="literal">ALTER
   DATABASE <em class="replaceable"><code>nom_base</code></em> RESET
   <em class="replaceable"><code>nomvariable</code></em></code>.
  </p></div></div></body></html>