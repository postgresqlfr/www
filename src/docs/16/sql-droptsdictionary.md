<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>DROP TEXT SEARCH DICTIONARY</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-droptsconfig.html" title="DROP TEXT SEARCH CONFIGURATION" /><link rel="next" href="sql-droptsparser.html" title="DROP TEXT SEARCH PARSER" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">DROP TEXT SEARCH DICTIONARY</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-droptsconfig.html" title="DROP TEXT SEARCH CONFIGURATION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-droptsparser.html" title="DROP TEXT SEARCH PARSER">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">DROP TEXT SEARCH CONFIGURATION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> DROP TEXT SEARCH PARSER</td></tr></table></div><div class="refentry" id="SQL-DROPTSDICTIONARY"><div class="titlepage"></div><a id="id-1.9.3.137.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">DROP TEXT SEARCH DICTIONARY</span></h2><p>DROP TEXT SEARCH DICTIONARY — Supprimer un dictionnaire de recherche plein texte</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
DROP TEXT SEARCH DICTIONARY [ IF EXISTS ] <em class="replaceable"><code>nom</code></em> [ CASCADE | RESTRICT ]
  </pre></div><div class="refsect1" id="id-1.9.3.137.5"><h2>Description</h2><p>
   <code class="command">DROP TEXT SEARCH DICTIONARY</code> supprime un dictionnaire
   existant de la recherche plein texte. Pour exécuter cette commande, vous
   devez être le propriétaire du dictionnaire.
  </p></div><div class="refsect1" id="id-1.9.3.137.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF EXISTS</code></span></dt><dd><p>
      Ne renvoie pas une erreur si le dictionnaire de recherche plein texte
      n'existe pas. Un message de niveau « NOTICE » est enregistré dans ce cas.
     </p></dd><dt><span class="term"><em class="replaceable"><code>name</code></em></span></dt><dd><p>
      Le nom du dictionnaire de recherche plein texte (quelque fois qualifié
      du schéma).
     </p></dd><dt><span class="term"><code class="literal">CASCADE</code></span></dt><dd><p>
      Supprime automatiquement les objets dépendant de ce dictionnaire de
      recherche plein texte, ainsi que tous les objets dépendants de ces
      objets (voir <a class="xref" href="ddl-depend.html" title="5.14. Gestion des dépendances">Section 5.14</a>).
     </p></dd><dt><span class="term"><code class="literal">RESTRICT</code></span></dt><dd><p>
      Refuse la suppression du dictionnaire de recherche plein texte si des
      objets en dépendent. C'est la valeur par défaut.
     </p></dd></dl></div></div><div class="refsect1" id="id-1.9.3.137.7"><h2>Exemples</h2><p>
   Supprimer le dictionnaire de recherche plein texte
   <code class="literal">english</code> :

   </p><pre class="programlisting">
DROP TEXT SEARCH DICTIONARY english;
   </pre><p>

   Cette commande échouera s'il existe des configurations qui utilisent ce
   dictionnaire.
   Ajoutez <code class="literal">CASCADE</code> pour supprimer ces configurations avec le
   dictionnaire de recherche plein texte.
  </p></div><div class="refsect1" id="id-1.9.3.137.8"><h2>Compatibilité</h2><p>
   Il n'existe pas d'instruction <code class="command">DROP TEXT SEARCH DICTIONARY</code>
   dans le standard SQL.
  </p></div><div class="refsect1" id="id-1.9.3.137.9"><h2>Voir aussi</h2><span class="simplelist"><a class="xref" href="sql-altertsdictionary.html" title="ALTER TEXT SEARCH DICTIONARY"><span class="refentrytitle">ALTER TEXT SEARCH DICTIONARY</span></a>, <a class="xref" href="sql-createtsdictionary.html" title="CREATE TEXT SEARCH DICTIONARY"><span class="refentrytitle">CREATE TEXT SEARCH DICTIONARY</span></a></span></div></div></div></body></html>