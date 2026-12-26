<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER STATISTICS</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-alterserver.html" title="ALTER SERVER" /><link rel="next" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER STATISTICS</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-alterserver.html" title="ALTER SERVER">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altersubscription.html" title="ALTER SUBSCRIPTION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER SERVER </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER SUBSCRIPTION</td></tr></table></div><div class="refentry" id="SQL-ALTERSTATISTICS"><div class="titlepage"></div><a id="id-1.9.3.32.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER STATISTICS</span></h2><p>ALTER STATISTICS — 
   Modifier la définition d'un objet statistique étendu
  </p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
ALTER STATISTICS <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER STATISTICS <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER STATISTICS <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
ALTER STATISTICS <em class="replaceable"><code>name</code></em> SET STATISTICS <em class="replaceable"><code>nouvelle_cible</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.32.5"><h2>Description</h2><p>
   <code class="command">ALTER STATISTICS</code> change les paramètres d'un objet
   statistiques étendu existant. Tous les paramètres qui n'ont pas été
   spécifiquement positionnés dans la commande <code class="command">ALTER
   STATISTICS</code> conservent leurs précédentes valeurs.
  </p><p>
   Vous devez être propriétaire de l'objet statistique pour pouvoir utiliser
   <code class="command">ALTER STATISTICS</code>. Pour changer le schéma d'un objet
   statistiques, vous devez également avoir le droit <code class="literal">CREATE</code>
   sur le nouveau schéma. Pour modifier le propriétaire, vous devez être capable
   d'utiliser <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire, et
   ce rôle
   doit avoir le droit <code class="literal">CREATE</code> sur le schéma d'un objet
   statistique. (Ces restrictions assurent que la modification du propriétaire
   ne fasse rien que vous ne pourriez faire en supprimant et recréant l'objet
   statistiques. Néanmoins, un superutilisateur peut de toute façon modifier
   le propriétaire de n'importe quel objet statistique.)
  </p></div><div class="refsect1" id="id-1.9.3.32.6"><h2>Paramètres</h2><p>
   </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
       Le nom (éventuellement qualifié du nom du schéma) de l'objet statistique
       devant être modifié.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_proprietaire</code></em></span></dt><dd><p>
       Le nom d'utilisateur du nouveau propriétaire de l'objet statistique.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
       Le nouveau nom de l'objet statistique.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schema</code></em></span></dt><dd><p>
       Le nouveau schéma de l'objet statistique.
      </p></dd><dt><span class="term"><em class="replaceable"><code>nouvelle_cible</code></em></span></dt><dd><p>
       La cible de la récupération de statistiques pour cet objet lors des
       prochaines opérations <a class="link" href="sql-analyze.html" title="ANALYZE"><code class="command">ANALYZE</code></a>.  La cible est
       contenue dans l'intervalle 0 à 10000 ; sinon, configurez la à -1
       pour revenir à l'utilisation du maximum de la cible statistique des
       colonnes référencées, si elles sont configurées, ou de la cible
       statistique par défaut du système (<a class="xref" href="runtime-config-query.html#GUC-DEFAULT-STATISTICS-TARGET">default_statistics_target</a>). Pour plus d'informations sur
       l'utilisation des statistiques par l'optimiseur de
       <span class="productname">PostgreSQL</span>, référez-vous à <a class="xref" href="planner-stats.html" title="14.2. Statistiques utilisées par le planificateur">Section 14.2</a>.
      </p></dd></dl></div><p>
  </p></div><div class="refsect1" id="id-1.9.3.32.7"><h2>Compatibilité</h2><p>
   Il n'y a pas de commande <code class="command">ALTER STATISTICS</code> dans le standard
   SQL.
  </p></div><div class="refsect1" id="id-1.9.3.32.8"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createstatistics.html" title="CREATE STATISTICS"><span class="refentrytitle">CREATE STATISTICS</span></a>, <a class="xref" href="sql-dropstatistics.html" title="DROP STATISTICS"><span class="refentrytitle">DROP STATISTICS</span></a></span></div></div></div></body></html>