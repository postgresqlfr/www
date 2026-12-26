<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>ALTER TEXT SEARCH CONFIGURATION</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-altertablespace.html" title="ALTER TABLESPACE" /><link rel="next" href="sql-altertsdictionary.html" title="ALTER TEXT SEARCH DICTIONARY" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">ALTER TEXT SEARCH CONFIGURATION</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-altertablespace.html" title="ALTER TABLESPACE">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-altertsdictionary.html" title="ALTER TEXT SEARCH DICTIONARY">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">ALTER TABLESPACE </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> ALTER TEXT SEARCH DICTIONARY</td></tr></table></div><div class="refentry" id="SQL-ALTERTSCONFIG"><div class="titlepage"></div><a id="id-1.9.3.37.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">ALTER TEXT SEARCH CONFIGURATION</span></h2><p>ALTER TEXT SEARCH CONFIGURATION — modifier la définition d'une configuration de recherche plein texte</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em>
    ADD MAPPING FOR <em class="replaceable"><code>type_jeton</code></em> [, ... ] WITH <em class="replaceable"><code>nom_dictionnaire</code></em> [, ... ]
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em>
    ALTER MAPPING FOR <em class="replaceable"><code>type_jeton</code></em> [, ... ] WITH <em class="replaceable"><code>nom_dictionnaire</code></em> [, ... ]
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em>
    ALTER MAPPING REPLACE <em class="replaceable"><code>vieux_dictionnaire</code></em> WITH <em class="replaceable"><code>nouveau_dictionnaire</code></em>
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em>
    ALTER MAPPING FOR <em class="replaceable"><code>type_jeton</code></em> [, ... ] REPLACE <em class="replaceable"><code>vieux_dictionnaire</code></em> WITH <em class="replaceable"><code>nouveau_dictionnaire</code></em>
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em>
    DROP MAPPING [ IF EXISTS ] FOR <em class="replaceable"><code>type_jeton</code></em> [, ... ]
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em> RENAME TO <em class="replaceable"><code>nouveau_nom</code></em>
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em> OWNER TO { <em class="replaceable"><code>nouveau_propriétaire</code></em> | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER TEXT SEARCH CONFIGURATION <em class="replaceable"><code>nom</code></em> SET SCHEMA <em class="replaceable"><code>nouveau_schéma</code></em>
  </pre></div><div class="refsect1" id="id-1.9.3.37.5"><h2>Description</h2><p>
   <code class="command">ALTER TEXT SEARCH CONFIGURATION</code> modifie la définition
   d'une configuration de recherche plein texte. Vous pouvez modifier les
   correspondances à partir des types de jeton vers des dictionnaires, ou
   modifier le nom ou le propriétaire de la configuration.
  </p><p>
   Vous devez être le propriétaire de la configuration pour utiliser
   <code class="command">ALTER TEXT SEARCH CONFIGURATION</code>.
  </p></div><div class="refsect1" id="id-1.9.3.37.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la configuration de recherche plein texte (pouvant être qualifié
      du schéma).
     </p></dd><dt><span class="term"><em class="replaceable"><code>type_jeton</code></em></span></dt><dd><p>
      Le nom d'un type de jeton qui est émis par l'analyseur de configuration.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_dictionnaire</code></em></span></dt><dd><p>
      Le nom d'un dictionnaire de recherche plein texte à consulter pour le type
      de jeton spécifié. Si plusieurs dictionnaires sont listés, ils sont
      consultés dans l'ordre d'apparence.
     </p></dd><dt><span class="term"><em class="replaceable"><code>ancien_dictionnaire</code></em></span></dt><dd><p>
      Le nom d'un dictionnaire de recherche plein texte à remplacer dans la
      correspondance.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_dictionnaire</code></em></span></dt><dd><p>
      Le nom d'un dictionnaire de recherche plein texte à substituer à
      <em class="replaceable"><code>ancien_dictionnaire</code></em>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_nom</code></em></span></dt><dd><p>
      Le nouveau nom de la configuration de recherche plein texte.
     </p></dd><dt><span class="term"><em class="replaceable"><code>newowner</code></em></span></dt><dd><p>
      Le nouveau propriétaire de la configuration de recherche plein texte.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nouveau_schéma</code></em></span></dt><dd><p>
      Le nouveau schéma de la configuration de recherche plein texte.
     </p></dd></dl></div><p>
   La forme <code class="literal">ADD MAPPING FOR</code> installe une liste de
   dictionnaires à consulter pour les types de jeton indiqués ; il y a une
   erreur s'il y a déjà une correspondance pour un des types de jeton. La forme
   <code class="literal">ALTER MAPPING FOR</code> fait de même mais en commençant par
   supprimer toute correspondance existante avec ces types de jeton. Les formes
   <code class="literal">ALTER MAPPING REPLACE</code> substituent <em class="replaceable"><code>nouveau_dictionnaire</code></em> par <em class="replaceable"><code>ancien_dictionnaire</code></em> partout où ce dernier
   apparaît. Ceci se fait pour les seuls types de jeton indiqués quand
   <code class="literal">FOR</code> apparaît ou pour toutes les correspondances de la
   configuration dans le cas contraire. La forme <code class="literal">DROP
   MAPPING</code> supprime tous les dictionnaires pour les types de jeton
   spécifiés, faisant en sorte que les jetons de ces types soient ignorés par la
   configuration de recherche plein texte. Il y a une erreur s'il n'y a pas de
   correspondance pour les types de jeton sauf si <code class="literal">IF EXISTS</code> a
   été ajouté.
  </p></div><div class="refsect1" id="id-1.9.3.37.7"><h2>Exemples</h2><p>
   L'exemple suivant remplace le dictionnaire <code class="literal">english</code> avec le
   dictionnaire <code class="literal">swedish</code> partout où <code class="literal">english</code>
   est utilisé dans <code class="literal">ma_config</code>.
  </p><pre class="programlisting">
ALTER TEXT SEARCH CONFIGURATION ma_config
  ALTER MAPPING REPLACE english WITH swedish;
  </pre></div><div class="refsect1" id="id-1.9.3.37.8"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instructions <code class="command">ALTER TEXT SEARCH
   CONFIGURATION</code> dans le standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.37.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-createtsconfig.html" title="CREATE TEXT SEARCH CONFIGURATION"><span class="refentrytitle">CREATE TEXT SEARCH CONFIGURATION</span></a>, <a class="xref" href="sql-droptsconfig.html" title="DROP TEXT SEARCH CONFIGURATION"><span class="refentrytitle">DROP TEXT SEARCH CONFIGURATION</span></a></span></div></div></div></body></html>